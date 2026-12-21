#!/usr/bin/env python3
"""Trio helper: the mechanical half of /trio. Claude does the judgement.

Commands: project, alias NAME, prepare [COMMIT], ask QUESTION, run RUN, status RUN, answer RUN SEAT.
State lives in ~/.trio, or in TRIO_HOME. Python 3.9+, standard library only.
"""
import argparse, fnmatch, glob, hashlib, json, os, re, secrets, shutil, signal, subprocess, sys, tempfile, threading, time

HOME = os.path.abspath(os.path.expanduser(os.environ.get("TRIO_HOME") or "~/.trio"))
SEATS = {"codex": "Codex", "gemini": "Gemini"}
DUTIES = {"codex": "Correctness, regressions, security and error handling.",
          "gemini": "User-visible behaviour, edge cases, and missing or weak tests."}
TOOLS = {"codex": "You may run read-only commands, such as Python, to check a claim: give each command and its exit code.",
         "gemini": "Do not run any command, not even ls or cat; use your file-reading tool. Here a command is refused and ends your turn."}
NEVER = [".env", ".env.*", "*.pem", "*.key", "*.p12", "*.pfx", "id_rsa*", "id_ed25519*", "id_ecdsa*", "*secret*",
         "*credential*", ".netrc", ".npmrc", ".pypirc", ".git-credentials"]
CRED = [("private key", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), ("AWS key", r"\bAKIA[0-9A-Z]{16}\b"),
        ("GitHub token", r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,})"), ("API key", r"\bsk-[\w-]{20,}"),
        ("Slack token", r"\bxox[abprs]-[\w-]{10,}"), ("Google key", r"\bAIza[\w-]{35}"),
        ("assigned secret", r"(?i)\b(?:password|passwd|secret|api[_-]?key|token)\b\s*[:=]\s*['\"][^'\"\s]{8,}['\"]")]
ENV = {"HOME", "PATH", "USER", "LOGNAME", "SHELL", "TMPDIR", "LANG", "LC_ALL", "LC_CTYPE", "CODEX_HOME", "SYSTEMROOT",
       "WINDIR", "COMSPEC", "PATHEXT", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "TEMP", "TMP", "HOMEDRIVE", "HOMEPATH",
       "PROGRAMDATA", "PROGRAMFILES"}
ASK = "Read the file brief.md in the current folder and follow it exactly."
ASK_AGY = ("Use only your file-reading tool. Read brief.md in the current folder, then %s, and answer exactly as "
           "brief.md says. Commands are unavailable here: any attempt to run one, even ls or cat, is refused and ends "
           "your turn.")
READS = {"review": "change.diff and the files under files/", "ask": "the files under files/, if there are any"}
KEEP_DAYS = 14


class Stop(Exception):
    """A reason to stop, which Claude reports to Ethan."""


def git(args, cwd, data=None, raw=False):
    r = subprocess.run(["git", "--literal-pathspecs", "-c", "core.quotepath=off", *args], cwd=cwd, input=data,
                       capture_output=True)
    if r.returncode:
        raise Stop("git %s failed: %s" % (args[0], r.stderr.decode("utf-8", "replace").strip()[:200]))
    return r.stdout if raw else r.stdout.decode("utf-8", "replace")


def load(path, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def write(path, text):
    os.makedirs(os.path.dirname(path), mode=0o700, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text if isinstance(text, str) else json.dumps(text, indent=1, ensure_ascii=False))


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except FileNotFoundError:
        return ""


def clean(line):
    return re.sub(r"\x1b\[[0-9;?]*[A-Za-z]|[\x00-\x08\x0b-\x1f\x7f]", "", line).strip()


def project():
    top = git(["rev-parse", "--show-toplevel"], os.getcwd()).strip()
    alias = load(os.path.join(HOME, "aliases.json"), {}).get(top)
    if alias:
        return alias, "alias", top
    return min(git(["rev-list", "--max-parents=0", "HEAD"], top).split())[:12], "root commit", top


def team(pid, sets=()):
    """The effective team: defaults, then the profile, then one-run settings."""
    path = os.path.join(HOME, "projects", pid, "team.md")
    t = {s: {"model": "", "effort": "", "review": "yes", "duties": DUTIES[s]} for s in SEATS}
    never, prose, section = [], {}, ""
    for line in (open(path, encoding="utf-8") if os.path.exists(path) else []):
        head = re.match(r"##\s+(\w+)", line)
        if head:
            section = head.group(1).lower() if head.group(1).lower() in SEATS else "other"
        elif section in SEATS:
            prose.setdefault(section, []).append(line.rstrip())
        elif not section and re.match(r"\s*never send\s*:", line, re.I):
            never += [p.strip() for p in line.split(":", 1)[1].split(",") if p.strip()]
        elif not section:
            m = re.match(r"\s*(codex|gemini)\.(model|effort|review)\s*:\s*(.*?)\s*$", line, re.I)
            if m:
                t[m.group(1).lower()][m.group(2).lower()] = m.group(3)
    for s, lines in prose.items():
        if "\n".join(lines).strip():
            t[s]["duties"] = "\n".join(lines).strip()
    for item in sets:
        key, _, value = item.partition("=")
        s, _, field = key.strip().lower().partition(".")
        if s not in SEATS or field not in ("model", "effort", "review", "duties"):
            raise Stop("unknown setting %r: use codex.model, gemini.effort, codex.review, gemini.duties and so on" % key)
        t[s][field] = value.strip()
    for s, c in t.items():
        c["review"] = "no" if c["review"].lower() in ("no", "n", "false", "0") else "yes"
        if not re.fullmatch(r"(?:[A-Za-z0-9][\w.:/-]{0,63})?", c["model"]) or not re.fullmatch(r"[a-z]*", c["effort"]):
            raise Stop("%s: model or effort %r is not a plain name" % (s, c["model"] + " " + c["effort"]))
    return t, never, path


def excluded(path, pats):
    low = path.lower()
    parts = low.split("/")
    for p in (x.strip().lower() for x in pats):
        if p.endswith("/"):
            d = p.rstrip("/")
            if d and (low.startswith(d + "/") or ("/" not in d and d in parts[:-1])):
                return True
        elif "/" in p:
            if fnmatch.fnmatchcase(low, p) or low.startswith(p + "/"):
                return True
        elif p and any(fnmatch.fnmatchcase(part, p) for part in parts):
            return True
    return False


def unsafe(path, nt=os.name == "nt"):
    """A path that cannot be written safely: empty, '.' or '..' parts, or a name Windows refuses."""
    parts = path.split("/")
    return any(x in ("", ".", "..") for x in parts) or nt and any(re.search(r'[<>:"|?*\\\x00-\x1f]|[. ]$', x) or
                                                                 re.fullmatch(r"(?i)(con|prn|aux|nul|com\d|lpt\d)(\..*)?", x)
                                                                 for x in parts)


def removed(diff):
    """(line in the old file, text) for each removed line of one file's diff."""
    out, n, hunk = [], 0, False
    for line in diff.splitlines():
        m = re.match(r"@@ -(\d+)", line)
        if m:
            n, hunk = int(m.group(1)), True
        elif hunk and line.startswith("-"):
            out.append((n, line[1:]))
            n += 1
        elif hunk and line.startswith(" "):
            n += 1
    return out


def scan(path, new_lines, old_lines):
    return ["%s:%d%s (%s)" % (path, n, where, name)
            for where, lines in (("", new_lines), (" before the change", old_lines))
            for n, line in lines for name, rx in CRED if re.search(rx, line)]


def fingerprint(root, skip=()):
    h = hashlib.sha256()
    for dirpath, dirs, names in os.walk(root):
        dirs.sort()
        for name in sorted(names):
            rel = os.path.relpath(os.path.join(dirpath, name), root).replace(os.sep, "/")
            if rel not in skip:
                with open(os.path.join(dirpath, name), "rb") as f:
                    h.update(rel.encode() + b"\0" + f.read() + b"\0")
    return h.hexdigest()[:16]


def expire():
    cutoff = time.time() - KEEP_DAYS * 86400
    for d in glob.glob(os.path.join(HOME, "runs", "*", "*")):
        if os.path.getmtime(d) < cutoff:
            shutil.rmtree(d, ignore_errors=True)


def cmd_project(a):
    pid, source, top = project()
    t, never, path = team(pid)
    print("project %s (%s) · checkout %s" % (pid, source, top))
    print("profile %s%s" % (path, "" if os.path.exists(path) else " (none yet: defaults apply)"))
    for s, c in t.items():
        print("%s: review %s · model %s · effort %s · duties: %s" % (SEATS[s], c["review"], c["model"] or "default",
              c["effort"] or "default", " ".join(c["duties"].split())[:200]))
    print("never send (besides the defaults): %s" % (", ".join(never) or "nothing"))


def cmd_alias(a):
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{1,39}", a.name) or re.fullmatch(r"[0-9a-f]{12,}", a.name):
        raise Stop("an alias is 2 to 40 lower-case letters, digits, '.', '_' or '-', and not a hash")
    top = git(["rev-parse", "--show-toplevel"], os.getcwd()).strip()
    aliases = load(os.path.join(HOME, "aliases.json"), {})
    aliases[top] = a.name
    write(os.path.join(HOME, "aliases.json"), aliases)
    print("project %s now means %s; its profile is %s" % (a.name, top, os.path.join(HOME, "projects", a.name, "team.md")))


def cmd_prepare(a):
    expire()
    pid, source, top = project()
    t, never, _ = team(pid, a.set or ())
    pats, only = NEVER + never, [o.strip("/") for o in a.only or []]
    commit = git(["rev-parse", "--verify", "--end-of-options", (a.commit or "HEAD") + "^{commit}"], top).strip()
    parents = git(["rev-list", "--parents", "-n", "1", commit], top).split()[1:]
    if len(parents) > 1:
        raise Stop("%s is a merge commit; Trio reviews commits with one parent" % commit[:12])
    base = parents[0] if parents else git(["hash-object", "-t", "tree", "--stdin"], top, data=b"").strip()
    subject = git(["log", "-1", "--format=%s", commit], top).strip()
    exblobs = {item.split()[2] for item in git(["ls-tree", "-r", "-z", base], top).split("\0")
               if item and excluded(item.split("\t", 1)[1], pats)} if parents else set()
    fields, entries, i = git(["diff", "--raw", "-z", "-M", "-C", "--no-abbrev", base, commit], top).split("\0"), [], 0
    while i + 1 < len(fields):
        om, nm, _, nsha, st = fields[i].lstrip(":").split()
        n = 3 if st[0] in "RC" else 2
        entries.append((st[0], om, nm, nsha, fields[i + 1], fields[i + n - 1]))
        i += n
    send, withheld, skipped = [], [], []
    for st, om, nm, nsha, old, new in entries:
        if only and not any(p == o or p.startswith(o + "/") for p in (old, new) for o in only):
            continue
        if {om, nm} & {"120000", "160000"}:
            skipped.append([new, "symbolic link or submodule"])
        elif st == "D" and excluded(old, pats):
            if not only:
                raise Stop("%s left an excluded path and Git found no new name for it, so its content may have "
                           "moved. Name the files to review with --only, or add the new path to never send." % old)
            withheld.append([old, "excluded"])
        elif st == "D":
            send.append((old, None))
        else:
            if st == "R" and not excluded(old, pats):
                send.append((old, None))
            why = ("excluded" if excluded(new, pats) else "moved or copied from an excluded path"
                   if st in "RC" and excluded(old, pats) else "same content as an excluded file" if nsha in exblobs else "")
            (withheld.append([new, why]) if why else send.append((new, nsha)))
    tokens, sections, files, hits = {}, [], {}, scan("commit subject", [(1, subject)], [])
    for path, sha in send:
        if unsafe(path):
            skipped.append([path, "unsafe path"])
            continue
        diff = git(["diff", "--no-color", "--no-ext-diff", "--no-textconv", "--no-renames", "-U8", base, commit,
                    "--", path], top)
        text = git(["cat-file", "blob", sha], top, raw=True) if sha else b""
        if re.search(r"(?m)^Binary files ", diff) or b"\0" in text[:8000]:
            skipped.append([path, "binary"])
            continue
        tokens[path] = secrets.token_hex(4).upper()
        sections.append("#trio-file %s %s\n%s" % (path, tokens[path], diff))
        if sha:
            files[path] = text.decode("utf-8", "replace")
        if path not in a.skip_scan:
            hits += scan(path, enumerate(files.get(path, "").splitlines(), 1), removed(diff))
    if hits:
        raise Stop("possible credential, so nothing was sent: %s. Add the file to never send, or rerun with "
                   "--skip-scan PATH if Ethan says it is safe." % "; ".join(hits[:10]))
    if not sections:
        print("nothing to review in %s: every changed file was withheld or skipped.\n%s" % (commit[:12], "".join(
            "- `%s`: not sent (%s).\n" % (p, why) for p, why in withheld + skipped)))
        return 0
    material = dict({"change.diff": "\n".join(sections)}, **{"files/" + p: text for p, text in files.items()})
    make_run("review", pid, source, top, t, material, tokens, withheld, skipped, a.max_chars,
             {"commit": commit, "base": base, "subject": subject},
             "commit %s \"%s\" against %s" % (commit[:12], subject, base[:12]))


def cmd_ask(a):
    expire()
    pid, source, top = project()
    t, never, _ = team(pid, a.set or ())
    commit = git(["rev-parse", "--verify", "--end-of-options", (a.at or "HEAD") + "^{commit}"], top).strip()
    material, tokens, withheld, skipped = {}, {}, [], []
    hits = scan("question", enumerate(a.question.splitlines(), 1), [])
    for path in dict.fromkeys(f.strip("/") for f in a.file or []):
        entry = git(["ls-tree", "-z", commit, "--", path], top).rstrip("\0").split(None, 3)
        if excluded(path, NEVER + never):
            withheld.append([path, "excluded"])
        elif unsafe(path) or len(entry) < 4 or entry[1] != "blob" or entry[0] == "120000":
            skipped.append([path, "not a file at %s" % commit[:12]])
        else:
            raw = git(["cat-file", "blob", entry[2]], top, raw=True)
            if b"\0" in raw[:8000]:
                skipped.append([path, "binary"])
                continue
            text, tokens[path] = raw.decode("utf-8", "replace"), secrets.token_hex(4).upper()
            if path not in a.skip_scan:
                hits += scan(path, enumerate(text.splitlines(), 1), [])
            material["files/" + path] = text + ("\n" if text and not text.endswith("\n") else "") + \
                "trio-file-token: %s\n" % tokens[path]
    if hits:
        raise Stop("possible credential, so nothing was sent: %s. Leave the file out, or rerun with --skip-scan PATH "
                   "if Ethan says it is safe." % "; ".join(hits[:10]))
    make_run("ask", pid, source, top, t, material, tokens, withheld, skipped, a.max_chars,
             {"commit": commit, "question": a.question.strip()},
             "question at %s: %s" % (commit[:12], " ".join(a.question.split())[:120]))


def make_run(kind, pid, source, top, t, material, tokens, withheld, skipped, limit, fields, head):
    """Write the run folder (material, briefs, run.json) and print the scope for Ethan."""
    notes = "".join("- `%s`: not sent (%s).\n" % (p, why) for p, why in withheld + skipped)
    size = sum(map(len, material.values()))
    if size > limit:
        raise Stop("the material has %d characters, over the limit of %d: send fewer files" % (size, limit))
    rid = "%s-%s-%s" % (time.strftime("%Y%m%d-%H%M%S"), fields["commit"][:7], secrets.token_hex(2))
    d = os.path.join(HOME, "runs", pid, rid)
    os.makedirs(os.path.join(d, "material"), mode=0o700)
    for rel, text in material.items():
        write(os.path.join(d, "material", *rel.split("/")), text)
    fp = fingerprint(os.path.join(d, "material"))
    template = read(os.path.join(os.path.dirname(os.path.abspath(__file__)), "brief.md" if kind == "review" else "ask.md"))
    for s in SEATS:
        write(os.path.join(d, "briefs", s + ".md"), template.format(
            seat=SEATS[s], duties=t[s]["duties"], tools=TOOLS[s], project=pid, notes=notes or "- none\n",
            files="\n".join("- `%s`" % p for p in tokens) or "- none", **fields))
    write(os.path.join(d, "run.json"), dict(fields, id=rid, kind=kind, project=pid, source=source, checkout=top,
          tokens=tokens, withheld=withheld, skipped=skipped, fingerprint=fp, team=t,
          created=time.strftime("%Y-%m-%dT%H:%M:%S%z")))
    print("run %s · project %s (%s)\n%s" % (rid, pid, source, head))
    print("send %d file(s), %d characters, fingerprint %s: %s" % (len(tokens), size, fp, ", ".join(tokens) or "none"))
    print(notes, end="")
    for s, c in t.items():
        print("%s: %s · model %s · effort %s" % (SEATS[s], ("reviews" if kind == "review" else "answers")
              if c["review"] == "yes" else "not asked", c["model"] or "default", c["effort"] or "default"))
    if tokens and not os.path.exists(os.path.join(HOME, "projects", pid, "sent.txt")):
        print("note: first send for this project: show Ethan this scope and ask before running")
    print("next: trio.py run %s" % rid)


def rundir(rid):
    found = glob.glob(os.path.join(HOME, "runs", "*", glob.escape(rid)))
    if not found:
        raise Stop("no run %r" % rid)
    return found[0]


def command(s, c, folder, limit, kind="review"):
    exe = os.environ.get("TRIO_CODEX" if s == "codex" else "TRIO_AGY") or shutil.which("codex" if s == "codex" else "agy")
    if not exe or not os.path.exists(exe):
        raise Stop("the %s client was not found" % ("codex" if s == "codex" else "agy"))
    m, e = (["--model=" + c["model"]] if c["model"] else []), c["effort"]
    if s == "codex":
        return [exe, "exec", "--ephemeral", "--ignore-user-config", "--skip-git-repo-check", "--sandbox", "read-only"] + m + \
            (["-c", 'model_reasoning_effort="%s"' % e] if e else []) + \
            ["-c", 'approval_policy="never"', "-c", "mcp_servers={}", "--color", "never", "--cd", folder, "-"]
    return [exe, "--sandbox", "--mode", "plan", "--no-server"] + m + (["--effort=" + e] if e else []) + \
        ["--print-timeout", "%ds" % max(limit - 10, 30), "--output-format", "stream-json", "-p", ASK_AGY % READS[kind]]


def kill(p, sig):
    if os.name == "nt":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
    else:
        try:
            os.killpg(p.pid, sig)
        except (ProcessLookupError, PermissionError):
            pass


def leftovers(p):
    if os.name == "nt":
        return "not checked on Windows"
    for attempt in (1, 2):
        try:
            os.killpg(p.pid, 0)
        except ProcessLookupError:
            return "none left" if attempt == 1 else "stopped leftover processes"
        except PermissionError:
            break
        kill(p, signal.SIGKILL)
        time.sleep(0.3)
    return "processes left: cleanup not confirmed"


def launch(argv, cwd, out, err, limit, s):
    env = {k: v for k, v in os.environ.items() if k.upper() in ENV}
    group = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
    p = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.PIPE if s == "codex" else subprocess.DEVNULL,
                         stdout=out, stderr=err, **group)
    if s == "codex":
        try:
            p.stdin.write((ASK + "\n").encode())
            p.stdin.close()
        except BrokenPipeError:
            pass
    try:
        return {"exit": p.wait(timeout=limit), "timed_out": False, "cleanup": leftovers(p)}
    except subprocess.TimeoutExpired:
        kill(p, getattr(signal, "SIGTERM", None))
        try:
            code = p.wait(timeout=5)
        except subprocess.TimeoutExpired:
            kill(p, getattr(signal, "SIGKILL", None))
            code = p.wait()
        return {"exit": code, "timed_out": True, "cleanup": leftovers(p)}


def attempt(d, r, s, limit):
    c, base = r["team"][s], os.path.join(d, "attempts", s)
    rec, start = {"seat": s, "model": c["model"], "effort": c["effort"], "limit": limit}, time.time()
    folder = tempfile.mkdtemp(prefix="trio-%s-" % s)
    try:
        shutil.copytree(os.path.join(d, "material"), folder, dirs_exist_ok=True)
        shutil.copyfile(os.path.join(d, "briefs", s + ".md"), os.path.join(folder, "brief.md"))
        rec["fingerprint"] = fingerprint(folder, skip=("brief.md",))
        rec["argv"] = command(s, c, folder, limit, r.get("kind", "review"))
        os.makedirs(os.path.dirname(base), mode=0o700, exist_ok=True)
        with open(base + ".out", "wb") as out, open(base + ".err", "wb") as err:
            rec.update(launch(rec["argv"], folder, out, err, limit, s))
    except (OSError, Stop) as e:
        rec.update(exit=None, timed_out=False, not_started=str(e)[:200])
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    rec["seconds"] = round(time.time() - start, 1)
    write(base + ".json", rec)
    print("%s: %s after %d s" % (SEATS[s], "not started" if rec.get("not_started") else "timed out"
          if rec["timed_out"] else "exit %s" % rec["exit"], rec["seconds"]), flush=True)


def cmd_run(a):
    d = rundir(a.run)
    r = load(os.path.join(d, "run.json"))
    threads = [threading.Thread(target=attempt, args=(d, r, s, a.timeout)) for s in SEATS if r["team"][s]["review"] == "yes"]
    for th in threads:
        th.start()
    for th in threads:
        th.join()
    if r["tokens"]:  # project files went out: later sends need no first-send ask
        write(os.path.join(HOME, "projects", r["project"], "sent.txt"), r["id"] + "\n")
    print("run %s: every attempt has ended; next: trio.py status %s" % (r["id"], r["id"]))


def reply(base, s):
    """The member's answer text, its reported model, agy's result event, and stderr."""
    out, err = read(base + ".out"), read(base + ".err")
    if s == "codex":
        m = re.search(r"(?m)^model: (\S+)", err)
        return out, m.group(1) if m else "unknown", {}, err
    init, res = {}, {}
    for line in out.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if isinstance(e, dict):
            init, res = e.get("init", init), e.get("result", res)
    return res.get("response") or "", init.get("model") or "unknown", res, err


def judge(d, r, s):
    base = os.path.join(d, "attempts", s)
    rec = load(base + ".json")
    if rec is None:
        return "not run", "no attempt record", ""
    text, model, res, err = reply(base, s)
    kind = r.get("kind", "review")
    none = "no review" if kind == "review" else "no answer"
    info = "%s: model %s requested, %s reported · %s s · %s" % (SEATS[s], rec["model"] or "default", model,
                                                              rec["seconds"], rec.get("cleanup", "not started"))
    if rec.get("not_started"):
        return "failed", rec["not_started"], info
    if rec["timed_out"]:
        return "timed out", "after %d s; %s" % (rec["limit"], rec["cleanup"]), info
    if rec["exit"] != 0 or res.get("status", "SUCCESS") != "SUCCESS":
        lines = [clean(x) for x in (str(res.get("error") or "") + "\n" + err).splitlines() if clean(x)]
        errors = [x for x in lines if re.match(r"(?i)error\b", x)]
        return "failed", ((errors or lines or ["exit %s, no message" % rec["exit"]])[-1])[:160], info
    if res.get("denied_actions"):
        return none, "denied: %s" % clean(json.dumps(res["denied_actions"], ensure_ascii=False))[:80], info
    heads = set(re.findall(r"(?m)^\W*(ASSIGNMENT|COVERAGE|NO FINDINGS|FINDINGS|ANSWER)\b", text))
    seen = [p for p, tok in r["tokens"].items() if tok in text]
    if (not {"ASSIGNMENT", "COVERAGE"} <= heads or not heads & {"FINDINGS", "NO FINDINGS"}) if kind == "review" \
            else not {"ASSIGNMENT", "ANSWER"} <= heads:
        return none, "no answer outline" if text.strip() else "empty answer", info
    if r["tokens"] and not seen:
        return none, "read none of the files", info
    if len(seen) < len(r["tokens"]):
        return "partial", "covered %d of %d files" % (len(seen), len(r["tokens"])), info
    return "complete", "no findings" if kind == "review" and "FINDINGS" not in heads else "", info


def cmd_status(a):
    d = rundir(a.run)
    r = load(os.path.join(d, "run.json"))
    head, lines, asked, done = ["Claude done" if os.path.exists(os.path.join(d, "claude-pass.md")) else
                                "Claude pass missing"], [], 0, 0
    for s in SEATS:
        if r["team"][s]["review"] != "yes":
            head.append("%s not asked" % SEATS[s])
            continue
        state, why, info = judge(d, r, s)
        asked, done = asked + 1, done + (state == "complete")
        head.append("%s %s%s" % (SEATS[s], state, " (%s)" % why if why else ""))
        lines.append(info)
    print(" · ".join(head + ["external %s %d/%d" % ("reviews" if r.get("kind", "review") == "review" else "answers",
                                                      done, asked)]))
    print("\n".join(lines))
    print("material %s" % os.path.join(d, "material"))


def cmd_answer(a):
    d = rundir(a.run)
    if not os.path.exists(os.path.join(d, "claude-pass.md")):
        raise Stop("save Claude's own pass as %s before reading any member's answer" % os.path.join(d, "claude-pass.md"))
    text = reply(os.path.join(d, "attempts", a.seat), a.seat)[0]
    print(text if text.strip() else "(empty answer)")


def main():
    ap = argparse.ArgumentParser(prog="trio.py", description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--set", action="append", help="one-run setting: codex.model=NAME, gemini.duties=TEXT and so on")
    common.add_argument("--skip-scan", action="append", default=[], metavar="PATH", help="skip the credential scan here")
    common.add_argument("--max-chars", type=int, default=250000)
    sub.add_parser("project")
    sub.add_parser("alias").add_argument("name")
    p = sub.add_parser("prepare", parents=[common])
    p.add_argument("commit", nargs="?")
    p.add_argument("--only", action="append", help="review only this path or folder (repeatable)")
    p = sub.add_parser("ask", parents=[common])
    p.add_argument("question")
    p.add_argument("--file", action="append", help="send this file as it is at --at (repeatable)")
    p.add_argument("--at", help="the commit to take the files from (default HEAD)")
    sub.add_parser("run").add_argument("run")
    sub.choices["run"].add_argument("--timeout", type=float, default=600)
    sub.add_parser("status").add_argument("run")
    p = sub.add_parser("answer")
    p.add_argument("run")
    p.add_argument("seat", choices=list(SEATS))
    a = ap.parse_args()
    try:
        return globals()["cmd_" + a.cmd](a) or 0
    except Stop as e:
        print("trio: %s" % e, file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
