"""Offline checks for skill/trio.py with fake clients: no real client, no real ~/.trio, no network."""
import glob, importlib.util, json, os, re, shutil, subprocess, sys, tempfile, time, unittest

TRIO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "skill", "trio.py")

# A fake client. The helper's allow-list passes HOME, so the fake writes what it received there.
FAKE = r'''#!{python}
import json, os, re, subprocess, sys, time
SEAT, MODE = {seat!r}, {mode!r}
diff = open("change.diff", encoding="utf-8").read() if os.path.exists("change.diff") else ""
files = {{os.path.relpath(os.path.join(d, n)): open(os.path.join(d, n), encoding="utf-8").read()
         for d, _, ns in os.walk("files") for n in ns}}
toks = re.findall(r"(?m)^#trio-file (.+) ([0-9A-F]{{8}})$", diff) or [
    (p, m.group(1)) for p, t in sorted(files.items()) for m in [re.search(r"trio-file-token: ([0-9A-F]{{8}})\n$", t)] if m]
cap = dict(argv=sys.argv, brief=open("brief.md", encoding="utf-8").read(), diff=diff, files=files,
           env=sorted(os.environ), stdin=sys.stdin.read() if SEAT == "codex" else "")
if MODE == "hang":
    cap["child"] = subprocess.Popen(["sleep", "60"]).pid
json.dump(cap, open(os.path.join(os.environ["HOME"], "capture-%s.json" % SEAT), "w"))
if MODE == "hang":
    time.sleep(60)
cov = "\n".join("%s %s" % t for t in (toks[:1] if MODE == "partial" else toks))
text = {{"good": "ASSIGNMENT: as asked.\nCOVERAGE:\n%s\nFINDINGS:\n1. [low] a.py:1 (after the change): x.\n" % cov,
        "partial": "ASSIGNMENT: as asked.\nCOVERAGE:\n%s\nFINDINGS:\n1. [low] a.py:1 (after the change): x.\n" % cov,
        "nofind": "ASSIGNMENT: as asked.\nCOVERAGE:\n%s\nNO FINDINGS: checked every line.\n" % cov,
        "notokens": "ASSIGNMENT: as asked.\nCOVERAGE: all files\nNO FINDINGS: looks fine.\n"}}.get(MODE, "")
if not diff:
    text = {{"good": "ASSIGNMENT: as asked.\nCOVERAGE:\n%s\nANSWER: yes, because x.\n" % (cov or "none"),
            "notokens": "ASSIGNMENT: as asked.\nCOVERAGE: none\nANSWER: looks fine.\n"}}.get(MODE, "")
model = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--model=")), None)
if SEAT == "codex":
    sys.stderr.write("workdir: %s\nmodel: %s\n" % (os.getcwd(), model or "gpt-fake"))
    if MODE == "quota":
        sys.stderr.write("ERROR: You've hit your usage limit. Try again at 6:15 PM.\n")
        sys.exit(1)
    sys.stdout.write(text)
    sys.exit(0)
print(json.dumps({{"init": {{"model": model, "permission_mode": "request-review"}}}}))
res = {{"status": "SUCCESS", "response": text}}
if MODE == "deny0":
    res["denied_actions"] = ["command"]
    sys.stderr.write("no output produced: a tool required the command permission\n")
print(json.dumps({{"result": res}}))
'''


def slurp(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


class Box:
    """One temporary world: TRIO_HOME, HOME, TMPDIR, fake clients and repositories."""

    def __init__(self, test, codex="good", gemini="good"):
        self.root = tempfile.mkdtemp(prefix="trio-test-")
        test.addCleanup(shutil.rmtree, self.root, True)
        self.home, self.trio_home = os.path.join(self.root, "home"), os.path.join(self.root, "trio")
        os.makedirs(self.home)
        os.makedirs(os.path.join(self.root, "tmp"))
        self.fakes(codex, gemini)

    def fakes(self, codex, gemini):
        for seat, mode in (("codex", codex), ("gemini", gemini)):
            path = os.path.join(self.root, "fake-" + seat)
            write(path, FAKE.format(python=sys.executable, seat=seat, mode=mode))
            os.chmod(path, 0o755)

    def env(self):
        return {"PATH": os.environ["PATH"], "HOME": self.home, "TMPDIR": os.path.join(self.root, "tmp"),
                "TRIO_HOME": self.trio_home, "TRIO_CODEX": os.path.join(self.root, "fake-codex"),
                "TRIO_AGY": os.path.join(self.root, "fake-gemini"), "OPENAI_API_KEY": "not-a-real-key",
                "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull, "LANG": "en_US.UTF-8",
                "GIT_AUTHOR_NAME": "T", "GIT_AUTHOR_EMAIL": "t@example.invalid",
                "GIT_COMMITTER_NAME": "T", "GIT_COMMITTER_EMAIL": "t@example.invalid"}

    def trio(self, cwd, *args):
        return subprocess.run([sys.executable, "-I", TRIO, *args], cwd=cwd, env=self.env(), capture_output=True,
                              text=True)

    def git(self, cwd, *args):
        return subprocess.run(["git", *args], cwd=cwd, env=self.env(), check=True, capture_output=True,
                              text=True).stdout.strip()

    def repo(self, name, files=None):
        path = os.path.join(self.root, name)
        os.makedirs(path)
        self.git(path, "init", "-q", "-b", "main")
        self.commit(path, files or {"a.py": "x = 1\n"}, "base")
        return path

    def commit(self, repo, files, msg="change", remove=()):
        for p, text in files.items():
            write(os.path.join(repo, p), text)
        for p in remove:
            os.remove(os.path.join(repo, p))
        self.git(repo, "add", "-A")
        self.git(repo, "commit", "-q", "-m", msg)

    def pid(self, repo):
        return re.search(r"^project (\S+)", self.trio(repo, "project").stdout, re.M).group(1)

    def review(self, repo, *args, timeout="30"):
        p = self.trio(repo, "prepare", *args)
        assert p.returncode == 0, p.stderr
        rid = re.search(r"^run (\S+)", p.stdout, re.M).group(1)
        assert self.trio(repo, "run", rid, "--timeout", timeout).returncode == 0
        return rid, p.stdout, self.trio(repo, "status", rid).stdout

    def capture(self, seat):
        with open(os.path.join(self.home, "capture-%s.json" % seat), encoding="utf-8") as f:
            return json.load(f)

    def run_dir(self, rid):
        return glob.glob(os.path.join(self.trio_home, "runs", "*", rid))[0]


class Checks(unittest.TestCase):
    def test_1_projects_duties_fork_and_one_run_override(self):
        b = Box(self)
        alpha, beta, gamma = (b.repo(n, {n + ".py": "v = 1\n"}) for n in ("alpha", "beta", "gamma"))
        for r in (alpha, beta, gamma):
            b.commit(r, {os.path.basename(r) + ".py": "v = 2\n"})
        fork = os.path.join(b.root, "fork")
        b.git(b.root, "clone", "-q", alpha, fork)
        self.assertEqual(b.pid(alpha), b.pid(fork))
        write(os.path.join(b.trio_home, "projects", b.pid(alpha), "team.md"),
              "codex.model: m-alpha\n\n## Codex\nDUTY-ONE\n\n## Gemini\nDUTY-TWO\n")
        write(os.path.join(b.trio_home, "projects", b.pid(beta), "team.md"), "## Codex\nDUTY-TWO\n\n## Gemini\nDUTY-ONE\n")
        rid, out, st = b.review(alpha)
        self.assertIn("first send for this project", out)
        self.assertIn("external reviews 2/2", st)
        self.assertIn("DUTY-ONE", b.capture("codex")["brief"])
        self.assertIn("DUTY-TWO", b.capture("gemini")["brief"])
        self.assertNotIn("DUTY-TWO", b.capture("codex")["brief"])
        self.assertIn("--model=m-alpha", b.capture("codex")["argv"])
        prints = {json.loads(slurp(os.path.join(b.run_dir(rid), "attempts", s + ".json")))["fingerprint"]
                  for s in ("codex", "gemini")}
        self.assertEqual(prints, {json.loads(slurp(os.path.join(b.run_dir(rid), "run.json")))["fingerprint"]})
        self.assertEqual(b.capture("codex")["diff"], b.capture("gemini")["diff"])
        for name in ("OPENAI_API_KEY", "TRIO_HOME", "TRIO_CODEX", "GIT_CONFIG_GLOBAL"):
            self.assertNotIn(name, b.capture("codex")["env"] + b.capture("gemini")["env"])
        _, out2, _ = b.review(alpha)
        self.assertNotIn("first send", out2)
        b.review(beta)
        self.assertIn("DUTY-TWO", b.capture("codex")["brief"])
        self.assertIn("DUTY-ONE", b.capture("gemini")["brief"])
        b.review(gamma)
        self.assertIn("Correctness, regressions", b.capture("codex")["brief"])
        self.assertEqual(b.trio(fork, "alias", "alpha-fork").returncode, 0)
        self.assertEqual(b.pid(fork), "alpha-fork")
        b.review(fork)
        self.assertNotIn("DUTY-ONE", b.capture("codex")["brief"])
        b.review(alpha, "--set", "codex.model=m-once", "--set", "gemini.duties=ONE-OFF")
        self.assertIn("--model=m-once", b.capture("codex")["argv"])
        self.assertIn("ONE-OFF", b.capture("gemini")["brief"])
        b.review(alpha)
        self.assertIn("--model=m-alpha", b.capture("codex")["argv"])
        self.assertIn("DUTY-TWO", b.capture("gemini")["brief"])
        self.assertEqual(b.trio(alpha, "prepare", "--set", "codex.model=--danger").returncode, 3)

    def test_2_usage_limit_keeps_its_reason(self):
        b = Box(self, codex="quota")
        _, _, st = b.review(b.repo("q"))
        self.assertIn("Codex failed (ERROR: You've hit your usage limit. Try again at 6:15 PM.)", st)
        self.assertIn("Gemini complete · external reviews 1/2", st)

    def test_3_exit_zero_denial_is_no_review(self):
        b = Box(self, gemini="deny0")
        rid, _, st = b.review(b.repo("d"))
        self.assertIn('Gemini no review (denied: ["command"])', st)
        self.assertEqual(json.loads(slurp(os.path.join(b.run_dir(rid), "attempts", "gemini.json")))["exit"], 0)
        self.assertIn("external reviews 1/2", st)

    def test_4_coverage_decides_what_counts(self):
        b = Box(self, codex="empty", gemini="notokens")
        r = b.repo("c", {"a.py": "x = 1\n", "b.py": "y = 1\n"})
        b.commit(r, {"a.py": "x = 2\n", "b.py": "y = 2\n"})
        rid, _, st = b.review(r)
        self.assertIn("Codex no review (empty answer) · Gemini no review (read none of the files)", st)
        self.assertIn("external reviews 0/2", st)
        self.assertEqual(b.trio(r, "answer", rid, "codex").returncode, 3)
        write(os.path.join(b.run_dir(rid), "claude-pass.md"), "my own pass\n")
        self.assertIn("COVERAGE: all files", b.trio(r, "answer", rid, "gemini").stdout)
        b.fakes("nofind", "partial")
        _, _, st = b.review(r)
        self.assertIn("Codex complete (no findings) · Gemini partial (covered 1 of 2 files)", st)
        self.assertIn("external reviews 1/2", st)

    def test_5_timeout_stops_the_whole_group(self):
        b = Box(self, codex="hang")
        start = time.time()
        _, _, st = b.review(b.repo("t"), timeout="1")
        self.assertLess(time.time() - start, 9)
        self.assertRegex(st, r"Codex timed out \(after 1 s; (none left|stopped leftover processes)\)")
        child = b.capture("codex")["child"]
        for _ in range(20):
            try:
                os.kill(child, 0)
                time.sleep(0.1)
            except ProcessLookupError:
                break
        self.assertRaises(ProcessLookupError, os.kill, child, 0)

    def test_6_excluded_content_never_leaves_including_renames(self):
        b = Box(self)
        r = b.repo("x", {"app/main.py": "x = 1\n", "private/db.yml": "MARK-MOVED\n", "private/keep.yml": "MARK-COPY\n",
                         ".env": "MARK-ENV-OLD\n", "private/gone.yml": "MARK-GONE\n"})
        write(os.path.join(b.trio_home, "projects", b.pid(r), "team.md"), "never send: private/\n")
        os.makedirs(os.path.join(r, "config"))
        b.git(r, "mv", "private/db.yml", "config/db.yml")
        b.commit(r, {"app/main.py": "x = 2\n", ".env": "MARK-ENV-NEW\n", "private/new.yml": "MARK-NEW\n",
                     "docs/copy.yml": "MARK-COPY\n"})
        rid, out, st = b.review(r)
        self.assertIn("external reviews 2/2", st)
        sent = [b.capture(s)["brief"] + b.capture(s)["diff"] + json.dumps(b.capture(s)["files"]) for s in ("codex", "gemini")]
        for path in glob.glob(os.path.join(b.run_dir(rid), "**", "*"), recursive=True):
            sent.append(slurp(path) if os.path.isfile(path) else "")
        for mark in ("MARK-MOVED", "MARK-COPY", "MARK-ENV", "MARK-NEW", "MARK-GONE"):
            self.assertFalse(any(mark in s for s in sent), mark)
        self.assertIn("#trio-file app/main.py ", b.capture("codex")["diff"])
        run = json.loads(slurp(os.path.join(b.run_dir(rid), "run.json")))
        self.assertEqual(sorted(map(tuple, run["withheld"])), [
            (".env", "excluded"), ("config/db.yml", "moved or copied from an excluded path"),
            ("docs/copy.yml", "same content as an excluded file"), ("private/new.yml", "excluded")])
        b.commit(r, {"src/other.yml": "nothing alike here at all\n" * 3}, remove=["private/gone.yml"])
        p = b.trio(r, "prepare")
        self.assertEqual(p.returncode, 3)
        self.assertIn("private/gone.yml left an excluded path", p.stderr)

    def test_7_credential_stops_before_sending(self):
        b = Box(self)
        r = b.repo("k")
        key = "sk-" + "Q" * 24
        b.commit(r, {"a.py": "x = 1\nAPI = '%s'\n" % key})
        p = b.trio(r, "prepare")
        self.assertEqual(p.returncode, 3)
        self.assertIn("a.py:2 (API key)", p.stderr)
        self.assertNotIn(key, p.stderr + p.stdout)
        self.assertFalse(glob.glob(os.path.join(b.trio_home, "runs", "*", "*")))
        b.commit(r, {"a.py": "x = 1\n"})
        p = b.trio(r, "prepare")
        self.assertIn("a.py:2 before the change (API key)", p.stderr)
        self.assertEqual(b.trio(r, "prepare", "--skip-scan", "a.py").returncode, 0)

    def test_8_edge_commits(self):
        b = Box(self)
        r = b.repo("e")
        p = b.trio(r, "prepare")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("send 1 file(s)", p.stdout)
        b.commit(r, {"big.py": "y = 1\n" * 500})
        self.assertIn("over the limit", b.trio(r, "prepare", "--max-chars", "1000").stderr)
        b.commit(r, {".env": "A=1\n"})
        self.assertIn("nothing to review", b.trio(r, "prepare").stdout)
        b.git(r, "checkout", "-q", "-b", "side", "HEAD~2")
        b.commit(r, {"s.py": "s = 1\n"})
        b.git(r, "checkout", "-q", "main")
        b.git(r, "merge", "-q", "--no-ff", "side", "-m", "merge")
        p = b.trio(r, "prepare")
        self.assertEqual(p.returncode, 3)
        self.assertIn("merge commit", p.stderr)
        spec = importlib.util.spec_from_file_location("trio_module", TRIO)
        trio = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(trio)
        for path in ("con.txt", "a/NUL", "a/b:c", "a/b.", "a\\b", "x/lpt1.log"):
            self.assertTrue(trio.unsafe(path, True), path)
        self.assertFalse(trio.unsafe("a/b.py", True) or trio.unsafe("conx.txt", True) or trio.unsafe("a/b:c", False))
        self.assertTrue(trio.unsafe("../x", False) and trio.unsafe("a//b", False))

    def test_9_ask_sends_only_named_files_and_counts_answers(self):
        b = Box(self)
        r = b.repo("q", {"app/core.py": "def f():\n    return 1", ".env": "MARK-ENV\n", "notes.md": "MARK-NOTES\n"})
        p = b.trio(r, "ask", "Which name is better?")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("send 0 file(s)", p.stdout)
        self.assertNotIn("first send", p.stdout)
        rid = re.search(r"^run (\S+)", p.stdout, re.M).group(1)
        b.trio(r, "run", rid)
        self.assertIn("Codex complete · Gemini complete · external answers 2/2", b.trio(r, "status", rid).stdout)
        self.assertIn("Which name is better?", b.capture("gemini")["brief"])
        self.assertEqual(b.capture("gemini")["files"], {})
        self.assertIn("the files under files/, if there are any", " ".join(b.capture("gemini")["argv"]))
        b.fakes("notokens", "good")
        p = b.trio(r, "ask", "Is f() safe?", "--file", "app/core.py", "--file", ".env", "--file", "missing.py",
                   "--set", "codex.model=m-ask")
        self.assertIn("first send for this project", p.stdout)
        rid = re.search(r"^run (\S+)", p.stdout, re.M).group(1)
        b.trio(r, "run", rid)
        st = b.trio(r, "status", rid).stdout
        self.assertIn("Codex no answer (read none of the files) · Gemini complete · external answers 1/2", st)
        sent = b.capture("gemini")
        self.assertEqual(list(sent["files"]), [os.path.join("files", "app", "core.py")])
        token = json.loads(slurp(os.path.join(b.run_dir(rid), "run.json")))["tokens"]["app/core.py"]
        self.assertEqual(list(sent["files"].values())[0], "def f():\n    return 1\ntrio-file-token: %s\n" % token)
        self.assertFalse(any("MARK-" in x for x in (sent["brief"], json.dumps(sent["files"]))))
        self.assertIn("--model=m-ask", b.capture("codex")["argv"])
        run = json.loads(slurp(os.path.join(b.run_dir(rid), "run.json")))
        self.assertEqual((run["kind"], run["withheld"], [x[0] for x in run["skipped"]]),
                         ("ask", [[".env", "excluded"]], ["missing.py"]))
        p = b.trio(r, "ask", "Use key %s?" % ("sk-" + "Q" * 24))
        self.assertEqual(p.returncode, 3)
        self.assertIn("question:1 (API key)", p.stderr)


if __name__ == "__main__":
    unittest.main()
