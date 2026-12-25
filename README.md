# Trio

A Claude Code skill for one person's three-member AI team.
- **Claude leads.** It plans, writes code, verifies and decides.
- **Codex and Gemini** take the duties set for each project. They work through their own command-line clients (`codex`, `agy`) and use only the owner's existing subscriptions.

It offers four commands. They run on the Mac. What Trio is to become, and the next steps, are in `docs/plan.md`.
- **`/trio run <goal>`** works through a whole task. Ethan approves one page: the goal, what counts as done, the steps, the folders that may be sent, what may be used, and the number of calls. Claude then builds, has each step reviewed, checks and repairs, and stops only for the reasons listed in `skill/SKILL.md`. It ends with a report on a branch of its own; nothing is merged or pushed.
- **`/trio`** shows or sets the team for the current Git project. Each member has duties, a model and an effort.
- **`/trio review [commit]`** reviews one commit, by default the latest. A merge commit is refused: name one of the commits it brought in. The steps:
  1. Claude writes its own pass first.
  2. Codex and Gemini review the same material, each in its own temporary copy, with their clients' read-only modes.
  3. Claude verifies their claims.
  4. One report says who found what, what was verified, and which reviews were missing and why.
- **`/trio ask <question>`** puts one question to Codex and Gemini, with only the files Ethan names. They answer separately, Claude writes its own answer first, and the report sets out where they agree and differ. With `--web` it is research, from any folder and without any project file: all three search, each alone; then each reads the other answers without names and says what is wrong, better or changed; where they differ the page decides, and Ethan gets one report. Codex also opens pages and splits the work among sub-agents; Gemini only searches.
- A skill, or for research an MCP server, can be added by name to a call (`skill/SKILL.md`).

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
- **Credential scan.** A small, pattern-based scan of everything a member receives stops the call before anything is written. In a `/trio run`, a hit in a file holds back that file instead. It knows the usual key formats, and a quoted value right behind a name such as `password`, or `DB_PASSWORD` if the value has a digit. It misses other forms, such as a quoted key, as in JSON, a value without quotes, a default inside a call or a password inside a URL.
- **Scope.** `prepare` prints the project folder, the commit, the files sent and held back, the recipients and any exception. Claude tells Ethan before every run: in one line if his request named that scope, otherwise in full, with a question, and it waits.

The clients are called without any bypass flag and cannot write. Each reads its own copy of the material and the system's own files, not the home folder: Codex by a permission profile, agy by an agent with a reading tool and rules that refuse the rest. Their environment is an allow-list without API keys. In a task with project files neither has the web; a research question (`ask --web`) opens it and takes no project file.

## Layout

| Path | What |
|---|---|
| `skill/SKILL.md`, `skill/run.md` | The flows Claude follows; the second is for `/trio run` |
| `skill/trio.py` | The helper: `project`, `alias`, `prepare`, `ask`, `run`, `status`, `answer` |
| `skill/brief.md`, `skill/ask.md`, `skill/research.md`, `skill/second.md` | The briefs each member receives, for a review, a question, research on the web and the second look at it |
| `tests/test_trio.py` | The offline checks, with fake clients |
| `tools/smoke.py` | Smoke-tests the real clients the way Trio calls them, on synthetic material |
| `docs/plan.md` | The only plan: vision, working rules, steps |
| `docs/reference.md` | How this version works, with the verified client calls |
| `docs/archive/` | History; nothing in it is in force |

Run the checks with `python3 -I -B -m unittest discover -s tests -q`.

The rules of the full flow (approve once, three rounds, two repairs, CLOSED or NOT CLOSED, what "done" means) follow ideas from [skyhook-skills](https://github.com/skyhook-io/skyhook-skills), [superpowers](https://github.com/obra/superpowers), [adversarial-fix-loop-skill](https://github.com/cambium-earth/adversarial-fix-loop-skill) and [model-crosscheck](https://github.com/SameerKhan/model-crosscheck), all under the MIT licence. No text or code was copied.
