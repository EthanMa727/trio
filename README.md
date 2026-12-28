# Trio

A Claude Code skill for one person's three-member AI team.
- **Claude leads.** It plans, writes code, verifies and decides.
- **Codex and Gemini** take the duties set for each project. They work through their own command-line clients (`codex`, `agy`) and use only the owner's existing subscriptions.

It runs on the Mac. What Trio is to become, and the next steps, are in `docs/plan.md`.
- **Plain words.** After one `/trio` in a session Ethan says what is needed, such as "fix this". Claude builds it in a copy of its own. Codex sees the whole change, Gemini its pages and texts, both with Ethan's words, and all three vote; where there is no page and no text, Codex and Claude do. A first vote holds 150,000 characters at most, so that the repairs fit into the second. If all say yes and the project's own checks pass, it is merged and pushed, and Ethan gets one report. Only two things stand against a change: something that was asked for and does not work, and a fault that is met in use and does real harm. Everything else goes on a list. There are two rounds at most; after the second Claude finishes it: what is rated high is repaired with a test, or has nothing to do with the request and is no worse than before, and whoever had a vote in it looks once at what has changed. The report says so at the top. Ethan is asked only about what is missing, a possible credential, the files that rule the AIs, and what cannot be finished so. "Take it back" undoes it.
- **A whole project.** Ethan gives a paragraph. All three write a plan, each alone, and judge the three plans without names; Claude takes the best and Ethan says yes once. The parts go to whoever is fit for them and has quota left, side by side where they can. In between nobody votes, and only what keeps others from going on stops anything. Each milestone gets the vote above, and at the end somebody who built none of it tries it out as a user would. Then Ethan gets one report.
- **`/trio`** alone shows or sets the team and the settings of the current Git project: each member's duties, model and effort, the folders that may be sent, the branch that changes go into, and the checks that must pass. Ethan approves them once.
- **`/trio review [commit]`** reviews one commit, by default the latest. A merge commit is refused: name one of the commits it brought in. The steps:
  1. Claude writes its own pass first.
  2. Codex reviews all of it and Gemini the pages and texts, each in its own temporary copy, with their clients' read-only modes.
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
- the full text of each changed file after the change. Of a file that was there before and has more than 90,000 characters, such as a lock file, only what changed.

Before anything is sent:
- **Excluded files** are held back: the defaults, such as `.env*`, `id_*`, keys and `*secret*`, and the profile's `never send`. This covers the renames and exact copies that Git finds, out of an excluded path.
- **Not sent at all:**
  - links and submodules;
  - binary files and text that is not UTF-8;
  - unsafe names.
- **Credential scan.** A small, pattern-based scan of everything a member receives stops the call before anything is written. Where the project's settings say what may be sent, a hit in a file holds back that file instead. It knows the usual key formats, and a quoted value right behind a name such as `password`, or `DB_PASSWORD` if the value has a digit. It misses other forms, such as a quoted key, as in JSON, a value without quotes, a default inside a call or a password inside a URL.
- **Scope.** `prepare` prints the project folder, the commit, the files sent and held back, the recipients and any exception. Inside the folders that Ethan approved in the project's settings, Claude goes on. Anywhere else it tells Ethan first: in one line if the request named that scope, otherwise in full, with a question, and it waits.

The clients are called without any bypass flag and cannot write. Each reads its own copy of the material and the system's own files, not the home folder: Codex by a permission profile, agy by an agent with a reading tool and rules that refuse the rest. Their environment is an allow-list without API keys. In a task with project files neither has the web; a research question (`ask --web`) opens it and takes no project file.

## Layout

| Path | What |
|---|---|
| `skill/SKILL.md`, `skill/work.md`, `skill/project.md` | The flows Claude follows; the second goes from a request to the merge, the third from a paragraph to a finished project |
| `skill/trio.py` | The helper: `project`, `alias`, `prepare`, `ask`, `run`, `status`, `answer`, `land`, `note` |
| `skill/quota.py` | Prints what the clients report: the quota that is left, and the models |
| `skill/brief.md`, `skill/vote.md`, `skill/ask.md`, `skill/research.md`, `skill/second.md` | The briefs each member receives, for a review, with what a vote adds to it, a question, research on the web and the second look at it |
| `tests/test_trio.py` | The offline checks, with fake clients |
| `tools/smoke.py` | Smoke-tests the real clients the way Trio calls them, on synthetic material |
| `docs/plan.md` | The only plan: vision, working rules, steps |
| `docs/reference.md` | How this version works, with the verified client calls |
| `docs/archive/` | History; nothing in it is in force |

Run the checks with `python3 -I -B -m unittest discover -s tests -q`.

The rules follow ideas from others, all under the MIT licence; no text or code was copied. Approving once, a limit of rounds and what "done" means: [skyhook-skills](https://github.com/skyhook-io/skyhook-skills), [superpowers](https://github.com/obra/superpowers) and [adversarial-fix-loop-skill](https://github.com/cambium-earth/adversarial-fix-loop-skill). Research in two looks: [model-crosscheck](https://github.com/SameerKhan/model-crosscheck), [agent-council](https://github.com/yogirk/agent-council) and [council-skill](https://github.com/tsenart/council-skill). Checks on the very commit that goes in: [gastown](https://github.com/gastownhall/gastown). The `Record:` line: [Entire](https://github.com/entireio/cli).
