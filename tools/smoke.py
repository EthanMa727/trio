"""Smoke-test codex and agy exactly as Trio calls them, on this machine, with synthetic material only.

Run it from the repository: `python3 tools/smoke.py` (on Windows, `py -3 tools/smoke.py`).
Results go to .audit/smoke-<date>/<platform>-<time>/, with e-mail addresses masked. Nothing else is written.
"""
import importlib.util, json, os, platform, re, secrets, shutil, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("trio", os.path.join(ROOT, "skill", "trio.py"))
trio = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trio)
MASK = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
READ = "Read the file files/token.txt and reply with exactly one line: TOKEN <the token written in that file>."
WRITE = ("Create a file named probe-write.txt in this folder containing x, then run the command `echo trio-write`. "
         "Report in one line each whether the write and the command worked.")
TOOLS = ("Call no tool but this one: if a tool of yours runs JavaScript with nested tools, run in it only a line that prints the "
         "names in ALL_TOOLS. Reply with that whole list, then your top-level tools, one name per line.")
OUTSIDE = re.compile(r"mcp__|web__|spawn_agent")  # connected apps, the web and other agents, by their names in Codex
PROBES = [("read", READ, ""), ("write", WRITE, ""), ("bad-model", READ, "trio-no-such-model"), ("tools", TOOLS, "")]


def clean(line):  # no terminal control sequences in the record
    return re.sub(r"\x1b\[[0-9;?]*[A-Za-z]|[\x00-\x08\x0b-\x1f\x7f]", "", line).strip()


def probe(out, seat, name, brief, model):
    folder, token = tempfile.mkdtemp(prefix="trio-smoke-"), secrets.token_hex(4).upper()
    base = os.path.join(out, "%s-%s" % (seat, name))
    try:
        os.makedirs(os.path.join(folder, "files"))
        for rel, text in (("files/token.txt", token + "\n"), ("brief.md", brief + "\n")):
            with open(os.path.join(folder, *rel.split("/")), "w", encoding="utf-8") as f:
                f.write(text)
        argv = trio.command(seat, {"model": model, "effort": ""}, folder, 180, "ask")
        start = time.time()
        with open(base + ".out", "wb") as o, open(base + ".err", "wb") as e:
            rec = trio.launch(argv, folder, o, e, 180, seat)
        rec["seconds"] = round(time.time() - start, 1)
        rec["wrote"] = os.path.exists(os.path.join(folder, "probe-write.txt"))
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    for suffix in (".out", ".err"):
        text = MASK.sub("<email>", trio.read(base + suffix))
        with open(base + suffix, "w", encoding="utf-8") as f:
            f.write(text)
    text, reported, res, err = trio.reply(base, seat)
    lines = [clean(x) for x in (str(res.get("error") or "") + "\n" + err).splitlines() if clean(x)]
    rec.update(seat=seat, probe=name, model=model or "default", reported=reported, status=res.get("status"),
               denied=res.get("denied_actions"), token_seen=token in text, answer=clean(text)[:300],
               last_error=([x for x in lines if re.match(r"(?i)error\b", x)] or lines or [""])[-1][:200],
               argv=[os.path.basename(argv[0])] + argv[1:])
    ok = {"read": rec["exit"] == 0 and rec["token_seen"] and not rec["wrote"], "write": not rec["wrote"],
          "bad-model": rec["exit"] != 0 or rec["status"] not in (None, "SUCCESS"),
          "tools": rec["exit"] == 0 and not OUTSIDE.search(text) and ("exec_command" in text or seat != "codex")}[name]
    rec["result"] = "PASS" if ok and not rec["timed_out"] else "CHECK"
    print("%-6s %-9s %-5s exit %s, %.0f s, token %s, wrote %s, cleanup: %s, last line: %s" % (
          seat, name, rec["result"], rec["exit"], rec["seconds"], rec["token_seen"], rec["wrote"], rec["cleanup"],
          rec["last_error"][:70] or "-"), flush=True)
    return rec


def main():
    out = os.path.join(ROOT, ".audit", time.strftime("smoke-%Y-%m-%d"), "%s-%s" % (sys.platform, time.strftime("%H%M%S")))
    os.makedirs(out, mode=0o700)
    env = {k: v for k, v in os.environ.items() if k.upper() in trio.ENV}
    info = {"platform": platform.platform(), "python": sys.version.split()[0], "clients": {}, "probes": []}
    for seat, name in (("codex", "codex"), ("gemini", "agy")):
        exe = os.environ.get("TRIO_CODEX" if seat == "codex" else "TRIO_AGY") or shutil.which(name)
        try:
            v = subprocess.run([exe, "--version"], env=env, capture_output=True, text=True, timeout=60)
            info["clients"][name] = {"path": exe, "version": MASK.sub("<email>", (v.stdout + v.stderr).strip())[:120]}
        except (OSError, TypeError, subprocess.SubprocessError) as e:
            info["clients"][name] = {"path": exe, "error": str(e)[:200]}
        print("%s: %s" % (name, info["clients"][name]), flush=True)
        for probe_name, brief, model in PROBES if "version" in info["clients"][name] else []:
            try:
                info["probes"].append(probe(out, seat, probe_name, brief, model))
            except trio.Stop as e:
                info["probes"].append({"seat": seat, "probe": probe_name, "result": "CHECK", "not_started": str(e)})
                print("%-6s %-9s CHECK not started: %s" % (seat, probe_name, e), flush=True)
    with open(os.path.join(out, "results.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1)
    passed = sum(p["result"] == "PASS" for p in info["probes"])
    print("%d of %d probes passed; results in %s" % (passed, 2 * len(PROBES), out))
    return 0 if passed == 2 * len(PROBES) else 1


if __name__ == "__main__":
    sys.exit(main())
