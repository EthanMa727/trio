# Trio

A Claude Code skill for one person's three-member AI team.
- **Claude leads.** It plans, writes code, verifies and decides.
- **Codex and Gemini** take the duties set for each project. They work through their own command-line clients (`codex`, `agy`) and use only the owner's existing subscriptions.

It offers three commands. They run on the Mac; Windows is being tested (`docs/windows.md`).
- **`/trio`** shows or sets the team for the current Git project. Each member has duties, a model and an effort.
- **`/trio review [commit]`** reviews one commit, by default the latest. A merge commit is refused: name one of the commits it brought in. The steps:
  1. Claude writes its own pass first.
  2. Codex and Gemini review the same material, each in its own temporary copy, with their clients' read-only modes.
  3. Claude verifies their claims.
  4. One report says who found what, what was verified, and which reviews were missing and why.
- **`/trio ask <question>`** puts one question to Codex and Gemini, with only the files Ethan names. They answer separately, Claude writes its own answer first, and the report sets out where they agree and differ.

## Install

```bash
./install.sh            # copies skill/ to ~/.claude/skills/trio/
./install.sh --remove   # removes it
```

It needs Git, Python 3.9 or later, and the `codex` and `agy` clients, each logged in with a subscription. It adds no hooks, settings or global rules. On Windows, run it in Git Bash.

## What is sent

`skill/trio.py prepare` builds the material from Git objects only, never from the working tree:
- one diff section per changed file;
- the full text of each changed file after the change.

Before anything is sent:
- **Excluded files** are held back: the defaults, such as `.env*`, `id_*`, keys and `*secret*`, and the profile's `never send`. This covers the renames and exact copies that Git finds, out of an excluded path.
- **Not sent at all:**
  - links and submodules;
  - binary files and text that is not UTF-8;
  - unsafe names.
- **Credential scan.** A small, pattern-based scan of everything a member receives stops the run before anything is written.
- **Scope.** `prepare` prints the project folder, the commit, the files sent and held back, the recipients and any exception. Claude tells Ethan before every run: in one line if his request named that scope, otherwise in full, with a question, and it waits.

The clients are called without any bypass flag and cannot write. Each reads its own copy of the material and the system's own files, not the home folder: Codex by a permission profile, agy by an agent with a reading tool and rules that refuse the rest. Their environment is an allow-list without API keys. In a task with project files neither has the web; a research question (`ask --web`) opens it and takes no project file.

## Layout

| Path | What |
|---|---|
| `skill/SKILL.md` | The flows Claude follows |
| `skill/trio.py` | The helper: `project`, `alias`, `prepare`, `ask`, `run`, `status`, `answer` |
| `skill/brief.md`, `skill/ask.md`, `skill/research.md` | The briefs each member receives, for a review, a question and research on the web |
| `tests/test_trio.py` | The offline checks, with fake clients |
| `tools/smoke.py` | Smoke-tests the real clients the way Trio calls them, on synthetic material |
| `docs/windows.md` | The Windows steps |
| `docs/plan.md` | The plan, the verified client calls and the decisions |

Run the checks with `python3 -I -B -m unittest discover -s tests -q`.
