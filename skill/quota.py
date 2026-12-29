#!/usr/bin/env python3
"""What the two clients say of themselves: their version, what is left of each quota, and which models there are.

It calls no model and sends nothing of a project. "unknown" stands where a client says nothing. The models, each with its efforts
and whether it is the default, and the versions are kept in ~/.trio/models.json (or TRIO_HOME), so that a change is seen. Python 3.9+, standard library only.
"""
import calendar, contextlib, importlib.util, json, os, re, shutil, signal, subprocess, sys, tempfile, threading, time

sys.dont_write_bytecode = True  # nothing comes into the skill's folder
spec = importlib.util.spec_from_file_location("trio", os.path.join(os.path.dirname(os.path.abspath(__file__)), "trio.py"))
trio = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trio)
WAIT = float(sys.argv[1]) if sys.argv[1:] else 25  # seconds for each client
SPANS = {300: "five hours", 10080: "week"}
plain = lambda x: isinstance(x, str) and re.fullmatch(r"[A-Za-z0-9][\w.:/-]{0,63}", x)  # noqa: E731 · all that is printed or kept


def start(seat, *args, **kw):
    exe = os.environ.get("TRIO_CODEX" if seat == "codex" else "TRIO_AGY") or shutil.which("codex" if seat == "codex" else "agy")
    return subprocess.Popen([os.path.realpath(exe), *args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, encoding="utf-8",
                            errors="replace", cwd=tempfile.gettempdir(), start_new_session=True,
                            env={k: v for k, v in os.environ.items() if k.upper() in trio.ENV}, **kw)


def when(t):
    if not isinstance(t, (int, float)):
        return "at an unknown time"
    day, today = [time.strftime("%a %d %b", time.localtime(x)).replace(" 0", " ") for x in (t, None)]
    return time.strftime("%H:%M", time.localtime(t)) if day == today else day


def codex():
    """Its own app server, asked for the limits of the account and for the models. No conversation is started."""
    p = start("codex", "app-server", *[x for f in ("apps", "plugins", "hooks") for x in ("--disable", f)], "-c", "mcp_servers={}",
              stdin=subprocess.PIPE)
    timer, got = threading.Timer(WAIT, trio.kill, (p, signal.SIGKILL)), {}
    timer.daemon = True
    timer.start()
    try:
        for m in ({"id": 0, "method": "initialize", "params": {"clientInfo": {"name": "trio", "title": "trio", "version": "1"}}},
                  {"method": "initialized"}, {"id": 1, "method": "account/rateLimits/read"},
                  {"id": 2, "method": "model/list", "params": {"limit": 200}}):
            p.stdin.write(json.dumps(m) + "\n")
        p.stdin.flush()
        for line in p.stdout:
            with contextlib.suppress(ValueError):
                m = json.loads(line)
                if isinstance(m, dict) and "id" in m and "method" not in m:
                    got[m["id"]] = m["result"] if isinstance(m.get("result"), dict) else {}
            if len(got) == 3:
                break
    finally:
        timer.cancel()
        trio.kill(p, signal.SIGKILL)
    version = re.search(r"/(\d[\w.-]{0,30})", str(got.get(0, {}).get("userAgent")))
    limits, left, models, empty = got.get(1, {}).get("rateLimits") or {}, [], {}, []
    if (limits.get("credits") or {}).get("hasCredits"):
        left.append("PAID CREDITS on this account: a call could use them once the quota is gone. Ask Ethan first")
    for w in (limits.get("primary"), limits.get("secondary")):
        if w and isinstance(w.get("usedPercent"), (int, float)):
            span = w.get("windowDurationMins")
            left.append("%s: %d %% left, resets %s" % (SPANS.get(span, "%s minutes" % span if isinstance(span, int) else "some hours"),
                                                       min(max(100 - w["usedPercent"], 0), 100), when(w.get("resetsAt"))))
            empty += [w.get("resetsAt")] * (100 - w["usedPercent"] < 1)
    for m in got.get(2, {}).get("data") or []:
        if plain(m.get("id")):
            efforts = [e.get("reasoningEffort") for e in m.get("supportedReasoningEfforts") or []]
            models[m["id"]] = "default, " * bool(m.get("isDefault")) + "/".join(e for e in efforts if plain(e))
    return version and version[1], left, models, not got.get(2, {}).get("nextCursor"), empty


def agy():
    out, end = {}, time.time() + WAIT
    for word, p in [(x, start("gemini", x)) for x in ("--version", "usage", "models")]:  # all three at once
        out[word] = ""
        with contextlib.suppress(subprocess.TimeoutExpired):
            text = p.communicate(timeout=max(end - time.time(), 0.1))[0]
            out[word] = text if p.returncode == 0 else ""
        trio.kill(p, signal.SIGKILL)
    left, models, empty = [], {}, []
    for group, span, rest, reset in (x.split("\t") for x in out["usage"].splitlines() if x.count("\t") == 3):
        share, at = re.fullmatch(r"(\d{1,3})(?:\.\d+)?%", rest), re.fullmatch(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)Z", reset)
        if group.startswith("Gemini") and share:  # the other group is for Claude and GPT models inside agy, which Trio does not use
            left.append("%s: %s %% left, resets %s" % ("week" if "Week" in span else "five hours" if "Five" in span else "some hours", share[1],
                                                       when(at and calendar.timegm(time.strptime(at[1], "%Y-%m-%dT%H:%M:%S")))))
            empty += [at and calendar.timegm(time.strptime(at[1], "%Y-%m-%dT%H:%M:%S"))] * (share[1] == "0")
    for name in (x.split("\t")[0] for x in out["models"].splitlines() if x.startswith("gemini-")):
        base, _, effort = name.rpartition("-")
        known = effort in ("low", "medium", "high", "xhigh", "max")
        if plain(name):
            of = base if known else name  # which may stand there with an effort and without, in any order
            models[of] = "/".join(x for x in (models.get(of), effort * known) if x)
    version = re.search(r"\d[\w.-]{0,30}", out["--version"])
    return version and version[0], left, models, True, empty


def main():
    path, out = os.path.join(trio.HOME, "models.json"), {"Codex": (None, [], {}, False, []), "Gemini": (None, [], {}, False, [])}

    def ask(name, f):
        with contextlib.suppress(OSError, TypeError, KeyError, ValueError, AttributeError):  # not there, or it speaks in another form
            out[name] = f()
    both = [threading.Thread(target=ask, args=x, daemon=True) for x in (("Codex", codex), ("Gemini", agy))]
    for t in both:
        t.start()
    for t in both:
        t.join(WAIT + 3)  # something that a client left behind may keep a pipe open: this program ends all the same
    known = trio.load(path, {})
    for name in ("Codex", "Gemini"):
        version, left, models, whole, empty = out[name]
        was = known.get(name) or {"seen": "", "version": None, "models": {}}
        old = was["models"] if isinstance(was["models"], dict) else dict.fromkeys(was["models"])  # until 29 Dec 2026 only their names were kept
        print("%s %s · %s" % (name, version or "(version unknown)", " · ".join(left) or "quota unknown"))
        if empty:  # an unknown time counts as a day
            end, day = max(x if isinstance(x, (int, float)) else float("inf") for x in empty) + 60, time.time() + 86340
            print("  AT ITS LIMIT. If something waits for it, ask Ethan once (work.md, § 6). On a yes the profile gets this line%s:\nwithout: %s, %s" % (
                " (a day at most, then ask again)" * (end > day), name.lower(), time.strftime("%Y-%m-%dT%H:%M", time.localtime(min(end, day)))))
        print("  models: " + (", ".join("%s (%s)" % x if x[1] else x[0] for x in models.items()) or "unknown"))
        new, gone = [x for x in models if x not in old], [x for x in old if x not in models]
        other = ["%s is (%s), was (%s)" % (x, y or "no word on it", old[x] or "no word on it") for x, y in models.items()  # its efforts, or the default
                 if old.get(x) is not None and {*re.split(r"\W+", y)} != {*re.split(r"\W+", old[x])}]
        if old and models and whole and (new or gone or other):
            print("  CHANGED since %s: %s%s" % (was["seen"], "; ".join([k + ", ".join(v) for k, v in (("new ", new), ("gone ", gone)) if v] + other),
                  ". If you would use a new one: what do independent tests say? Then put ~/.trio/models.md right" * bool(new)))
        if version and was["version"] and was["version"] != version:
            print("  CHANGED since %s: version %s before. Before a real task: tools/smoke.py in the repository of Trio, ~/trio" % (was["seen"], was["version"]))
        if version or models and whole:
            known[name] = {"seen": time.strftime("%a %d %b %Y"), "version": version or was["version"],
                           "models": models if models and whole else was["models"]}
    trio.write(path, known)
    print("Claude · not to be read from here: the app's usage tool, or /usage in a terminal", flush=True)
    os._exit(0)  # without a wait for a thread that still hangs on such a pipe


if __name__ == "__main__":
    main()
