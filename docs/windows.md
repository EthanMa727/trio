# Trio on Windows (P2, step 1)

P2 starts with a Windows smoke test. Its goal is that the same review runs on native Windows, or that whatever does not run stays visible.

These steps are for Ethan, on his Windows machine. They send only synthetic material. Nothing from a real project is involved.

## Needed on Windows

| Tool | Check |
|---|---|
| Git for Windows, with Git Bash | `git --version` |
| Python 3.9 or later, with the `py` launcher | `py -3 --version` |
| Claude Code | `claude --version` |
| Codex CLI, logged in with ChatGPT | `codex login status` |
| agy (Antigravity CLI), logged in with Google | `agy usage` |

Log in with the subscriptions only. Never use an API key.

## Steps

Run these in Git Bash. Replace `/d/kit` with wherever the two bundles were copied. The bundles are made on the Mac in `~/trio/.audit/windows-kit/`.

1. Get the code:

   ```bash
   git clone -b p2/windows-ask /d/kit/trio.bundle ~/trio && git -C ~/trio remote remove origin
   git clone /d/kit/synth-repo.bundle ~/trio/.audit/synth-repo && git -C ~/trio/.audit/synth-repo remote remove origin
   ```

   Removing `origin` keeps Trio's rule of no remotes.

2. Smoke-test the two clients the way Trio calls them. This takes about two minutes:

   ```bash
   cd ~/trio && py -3 tools/smoke.py
   ```

   It should end with `8 of 8 probes passed`. Two matter most. The write probe: `wrote False` means the read-only mode holds on Windows. The tools probe: `PASS` for Codex means that it has no connected app, no web and no other agent.

3. Install the skill: `./install.sh`. It copies four files into `~/.claude/skills/trio/`.
4. Run one review through the skill:
   1. Open Claude Code in `~/trio/.audit/synth-repo`.
   2. Type `/trio review`.
   3. Claude shows the scope (the commit, the files and the recipients) and asks. Say yes: the material is synthetic.
5. Bring back:
   - the folder `~/trio/.audit/smoke-<date>/win32-…`;
   - the run folder whose path `/trio review` shows, under `~/.trio/runs/`.

   Copy both to the Mac, into `~/trio/.audit/windows-<date>/`.

## What may differ on Windows

| Area | What to look for |
|---|---|
| Codex's sandbox | Native Windows support is newer than on the Mac. A failed read probe, or `wrote True` in the write probe, stops P2 until it is understood |
| `python3` | It is often missing on Windows. `SKILL.md` tells Claude to use `py -3` instead |
| Client launchers | If `codex` or `agy` is an npm `.cmd` shim, Windows passes the arguments through `cmd.exe`, which can change quoted values such as `approval_policy="never"`. A probe that fails with an argument error points here |
| Leftover processes | `trio.py` stops a whole process tree with `taskkill /T /F`. It does not yet confirm that nothing is left, and says "not checked on Windows" |
| File names | Paths Windows cannot hold (`con`, `nul`, names with `:` or a trailing dot) are skipped and listed, not written |
| Line endings | `.gitattributes` keeps every file LF, so `install.sh` runs in Git Bash |
