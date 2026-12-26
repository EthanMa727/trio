#!/usr/bin/env python3
"""What the two clients say of themselves: their version, what is left of each quota, and which models there are.

It calls no model and sends nothing of a project. "unknown" stands where a client says nothing. The lists of models and the
versions are kept in ~/.trio/models.json (or TRIO_HOME), so that a change is seen. Python 3.9+, standard library only.
"""
import calendar, contextlib, importlib.util, json, os, re, shutil, subprocess, sys, tempfile, threading, time

spec = importlib.util.spec_from_file_location("trio", os.path.join(os.path.dirname(os.path.abspath(__file__)), "trio.py"))
trio = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trio)
WAIT = float(sys.argv[1]) if sys.argv[1:] else 25  # seconds for each client
SPANS = {300: "five hours", 10080: "week"}


def start(seat, *args, **kw):
    exe = os.environ.get("TRIO_CODEX" if seat == "codex" else "TRIO_AGY") or shutil.which("codex" if seat == "codex" else "agy")
    return subprocess.Popen([os.path.realpath(exe), *args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, encoding="utf-8",
                            errors="replace", cwd=tempfile.gettempdir(), env={k: v for k, v in os.environ.items() if k.upper() in trio.ENV}, **kw)


def when(t):
    day = time.strftime("%a %d %b", time.localtime(t)).replace(" 0", " ")
    return time.strftime("%H:%M", time.localtime(t)) if day == time.strftime("%a %d %b").replace(" 0", " ") else day


def codex():
    """Its own app server, asked for the limits of the account and for the models. No conversation is started."""
    p = start("codex", "app-server", *[x for f in ("apps", "plugins", "hooks") for x in ("--disable", f)], "-c", "mcp_servers={}",
              stdin=subprocess.PIPE)
    timer, got = threading.Timer(WAIT, p.kill), {}
    timer.start()
    try:
        for m in ({"id": 0, "method": "initialize", "params": {"clientInfo": {"name": "trio", "title": "trio", "version": "1"}}},
                  {"method": "initialized"}, {"id": 1, "method": "account/rateLimits/read"}, {"id": 2, "method": "model/list", "params": {}}):
            p.stdin.write(json.dumps(m) + "\n")
        p.stdin.flush()
        for line in p.stdout:
            with contextlib.suppress(ValueError):
                m = json.loads(line)
                if "id" in m and "method" not in m:
                    got[m["id"]] = m.get("result") or {}
            if len(got) == 3:
                break
    finally:
        timer.cancel()
        p.kill()
        p.communicate()
    version = re.search(r"/(\d[\w.-]*)", str(got.get(0, {}).get("userAgent")))
    limits = got.get(1, {}).get("rateLimits") or {}
    left = ["%s: %d %% left, resets %s" % (SPANS.get(w["windowDurationMins"], "%d minutes" % w["windowDurationMins"]),
                                           100 - w["usedPercent"], when(w["resetsAt"]))
            for w in (limits.get("primary"), limits.get("secondary")) if w]
    if (limits.get("credits") or {}).get("hasCredits"):
        left.append("PAID CREDITS on this account: a call could use them once the quota is gone. Ask Ethan first")
    models = {m["id"]: "%s%s" % ("default, " * bool(m.get("isDefault")), "/".join(
        str(e.get("reasoningEffort")) for e in m.get("supportedReasoningEfforts") or [])) for m in got.get(2, {}).get("data") or []}
    return version and version[1], left, models


def agy():
    out, end = {}, time.time() + WAIT
    for word, p in [(x, start("gemini", x)) for x in ("--version", "usage", "models")]:  # all three at once
        try:
            text = p.communicate(timeout=max(end - time.time(), 0.1))[0]
        except subprocess.TimeoutExpired:
            p.kill()
            p.communicate()
        out[word] = text if p.returncode == 0 else ""
    left, models = [], {}
    for group, span, rest, reset in (x.split("\t") for x in out["usage"].splitlines() if x.count("\t") == 3):
        if group.startswith("Gemini"):  # the other group is for Claude and GPT models inside agy, which Trio does not use
            at = re.fullmatch(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)Z", reset)
            left.append("%s: %s left%s" % ("week" if "Week" in span else "five hours" if "Five" in span else span, rest.replace("%", " %"),
                        ", resets " + when(calendar.timegm(time.strptime(at[1], "%Y-%m-%dT%H:%M:%S"))) if at else ""))
    for name in (x.split("\t")[0] for x in out["models"].splitlines() if x.startswith("gemini-")):
        base, _, effort = name.rpartition("-")
        known = effort in ("low", "medium", "high", "xhigh", "max")
        models[base if known else name] = "/".join(x for x in (models.get(base), effort) if x) if known else ""
    version = re.search(r"\d[\w.-]*", out["--version"])
    return version and version[0], left, models


def main():
    path, out = os.path.join(trio.HOME, "models.json"), {}

    def ask(name, f):
        out[name] = (None, [], {})
        with contextlib.suppress(OSError, TypeError, KeyError, ValueError):  # not there, or it speaks otherwise than today
            out[name] = f()
    both = [threading.Thread(target=ask, args=x) for x in (("Codex", codex), ("Gemini", agy))]
    [t.start() for t in both]
    [t.join() for t in both]
    known = trio.load(path, {})
    for name in ("Codex", "Gemini"):
        version, left, models = out[name]
        print("%s %s · %s" % (name, version or "(version unknown)", " · ".join(left) or "quota unknown"))
        print("  models: " + (", ".join("%s (%s)" % x if x[1] else x[0] for x in models.items()) or "unknown"))
        was = known.get(name) or {}
        new, gone = [x for x in models if x not in was.get("models", models)], [x for x in was.get("models", []) if models and x not in models]
        if new or gone:
            print("  CHANGED since %s: %s. Read what independent tests say of it, then put ~/.trio/models.md right" % (
                was["seen"], "; ".join(k + ", ".join(v) for k, v in (("new ", new), ("gone ", gone)) if v)))
        if version and was.get("version", version) != version:
            print("  CHANGED since %s: version %s before. Before a real task: tools/smoke.py in Trio's repository" % (was["seen"], was["version"]))
        if models or version:
            known[name] = {"seen": time.strftime("%a %d %b %Y"), "version": version or was.get("version"), "models": list(models) or was.get("models", [])}
    trio.write(path, known)
    print("Claude · not to be read from here: the app's usage tool, or /usage in a terminal")


if __name__ == "__main__":
    main()
