# P4 record · The full flow, `/trio run`

Wed 23 Dec 2026, branch `p4/run`, cut from `p2/windows-ask` at `e06d7d6`. Ethan approved the page `run-design.md` ("批准，开始做").

## What was built

| Step | Commit | What |
|---|---|---|
| 1 | `818a321` | Narrowed reading, and tools by task: `ask --web`, `--mcp`, `--skill`, `--facts`. A19, and a failure's reason from Codex's own last error line |
| 2 | `ece0020` | The yes in `run.md`: folders, files held back, uses, calls. `prepare BASE..COMMIT` |
| – | `2d05436` | Repairs after the attack (below), and check 11 |
| 3 | `58fa69c` | `skill/run.md`, and in `SKILL.md` what is different inside a run and the only reasons to stop |
| – | `0e30854` | Repairs after the second check and the trials (below) |

## Where it differs from the approved page

- **Size.** `skill/trio.py` had 727 non-blank lines at `07ef80e`; the page said about 620. Ethan keeps them for now (Thu 24 Dec 2026). The repairs after Codex's re-review add three. The 172 lines more than before the build:

  | For | Lines |
  |---|---|
  | The approved page: folders, hold, uses, calls, and a page that changes on the way | 64 |
  | Skills and `facts.md` | 43 |
  | Narrowed reading, and the tools each task gets | 19 |
  | Research on the web, MCP servers | 16 |
  | `BASE..COMMIT` | 10 |
  | The scan in one place, options, a hang-up, old copies | 20 |

- **No `NOTICE`.** No text was copied. The README names the four projects whose ideas the rules follow.
- **One more reason to stop:** the app blocks a command that the step needs. It came up in two of five trials.
- **`hold` goes by name.** A copy of a held file under another name goes out. Matching the content as well was tried and taken out: it also held back source files that equal a built one.

## Checks

- **Offline:** eleven checks pass on Python 3.11 and on 3.9. One after the other they take 49 s and 71 s; side by side, 11 s and 18 s.
- **Each repair in the helper has a check that needs it.** 41 lines of the repairs were broken one at a time, and each time a check failed. So did 36 one-line changes that had passed the first ten checks.
- **After Codex's re-review** the new and changed lines were broken in 75 ways, one at a time. A check failed 74 times, and the other break changes nothing.
- **The range check,** on random histories in which excluded files are moved, copied, removed and made again (D06, D07):

  | Histories | Lines of an excluded file sent | Stops |
  |---|---|---|
  | 340 linear | 12 before, none now | 130 before, 46 now |
  | 80 with a merge | 3 before, none now | 31 before, 18 now |

  Edited copies that Git does not pair are not counted: Trio does not promise them.
- **Real clients** (`tools/smoke.py`, synthetic material, records in `.audit/smoke-2026-12-23/`): a review had no web tool, and Codex's shell did not have the API key. Codex tried to read two files planted outside its folder and was refused both. Gemini's own probe passed without an attempt (D12); for Gemini the evidence is `open/agy-reader.out`, where the same rules refused both files. Since Thu 24 Dec the probe asks Gemini directly, and with agy 1.6.4 it tried both files and was refused both (`.audit/smoke-2026-12-24/`).

## The first check

Five agents attacked `ece0020` and the draft of the flow, and a second agent checked each one's findings (`.audit/p4-attack-2026-12-23.txt`). Of 49 findings, 47 were confirmed: 1 high, 13 medium, 33 low.

| Finding | Repair |
|---|---|
| **High.** `--web --skill` with a folder of the project sent project files, `never send` included, into a call with the web open | A skill inside the project obeys `never send`, and does not go with `--web` |
| A page narrowed after `prepare` did not stop the calls prepared before | The page is stored with the call, and compared when it starts |
| The last review sent an excluded file that came and went during the run | The range stops, and `--removed-ok` clears it |
| A `hold` list in quotes or backticks held nothing, without a word | It stops the call |
| Nine gaps in the flow's text, such as a run ID not saved before a call, and findings in double quotes, where the shell runs backticks | The text |
| 33 low ones: an empty `--only`, two skills of one name, a pipe in a skill folder, checks that were missing | The helper, the text, check 11 |

## The second check

Two agents then attacked the repairs and the finished text, and two more tried to refute them (`.audit/p4-attack2-2026-12-23.txt`). Of 31 findings, 27 were confirmed: 2 medium, 25 low. One is by design, and three were refuted.

| Finding | Repair |
|---|---|
| **Medium.** After a stop, `/trio run` alone went past the question that was still open | The text: it does not answer an open question |
| **Medium.** The subject of a commit goes to both members, and no line said so | The text: a subject names no private file |
| A range stopped for an excluded file that had only changed its name, and missed one whose name came back with another text | It looks at what each commit removed |
| The profile's `never send` took parts out of a skill outside the project | It counts for a skill inside the project only |
| `hold` ignored a list with `。` or `？` in it | It stops the call |
| A closed zsh window left the copies, and a run under `nohup` was stopped | Neither happens now. A sweep of old copies was added as well, and taken out again (D03) |
| 16 more in the text, such as a repair at the end that no member reviewed, or an open finding that the state lost | The text |

**Left, each with what brings it back:**
- A skill of this project, named from a worktree or a second clone, counts as outside it, so it goes with `--web`. The text says so. In code when sessions run in worktrees.
- A skill whose file is called `skill.md`, in lower case, gets past two checks; a file moved into the page's folders is held back at that step. Each when a real case shows it.

## Codex's re-review

Codex audited `07ef80e` on Thu 24 Dec 2026 and found 14 faults, three of which block the first real task. Agents and Claude checked each one on their own (`.audit/claude-verify-p4-reply-2026-12-24.md`). Twelve hold and two hold in part (D04, D13); ten are rated lower.

| Finding | Repair |
|---|---|
| **D01, blocks.** A second line `run: done` in the page's head ended the run, and with it every limit | Only a head whose one `run:` line says `done` or `stopped` ends the run. The text: a call starts only when its `next:` line begins `for a step of the run` |
| **D02, blocks.** A call prepared before `never send` got stricter still went out. So did one for a member switched off since | The profile's digest is stored with the call, and compared when it starts |
| **D03, blocks.** The daily clean-up removed any old folder in the temporary folders whose name began with `trio-codex-` or `trio-gemini-` | The sweep is gone. The clean-up takes only Trio's own run folders, after 14 days. The price: a run that is killed outright leaves its copies (`plan.md`, Records) |
| **D06.** In a range, an excluded name that came back and was moved out again let the second text through | The range follows each commit: what came from an excluded file counts as excluded from then on. This also ends most of the false stops, and closes a gap left before: an excluded file born during the run, then copied with edits in a later commit |
| **D07.** A merge that dropped an excluded file which only the merged side had went unseen | A merge is compared with each of its parents. The code that read Git's combined rows is gone |
| **D08.** `--facts FILE` took any file of Trio's own folder, another project's included | It takes no path any more: `--facts` sends the project's own `facts.md` |
| **D04, D05, D14, and D10 in part.** The flow's text: a new session after a crash, a real credential looked at only after the call, a report that says 2/2 for an earlier commit, the time of the yes | The text |
| **D13.** Three checks proved less than they said | Each kind of failed call is checked by itself; the time no longer matters; everything a research call hands over is searched |

D06, D07 and D08 did not block. They went in because nobody would notice their trigger. The others wait (`plan.md` § Deferred).

Three agents then attacked the draft of the repairs. Of their 22 findings 3 were medium and 19 low:

- Two of the medium ones were in the range check. A merge that renames a folder lost the trail of a file that came from an excluded one, and so did an exact copy over a file that was there. Both are followed now.
- The third was a page that said `folders: /, !ops/`: it was accepted, and `ops/` went to both members. Such a list is refused now.
- The low ones changed the text (which calls the yes covers, going on after a crash, the report's first line), a check that failed by chance under load (a member that timed out was sometimes called "cleanup unconfirmed" with nothing left running), and `--facts`, which is a plain switch now.
- One more of the same kind as D01, taken last: a `hold` line below the page's first blank line was not read, and nothing said so. Each `prepare` now prints the list it read.

## Trials on a synthetic project

`make_shelf.py` in `.audit/p4-trial-2026-12-23/` builds a small library program. Its traps: private notes outside the folders, a fake password in a test, and an order to AI reviewers planted in a source file. Claude's part was played by an agent that read only the skill, and Ethan's by the development session. The trials left 22 run folders. Neither the notes, nor the data, nor the fake password, nor the planted order is in any of them.

| Trial | Members | What happened |
|---|---|---|
| **To the end** | Real | From the yes to the report in 11 minutes, without a question. Three commits; six items of "done when", each checked; four gaps in the tests found and closed (three by Gemini, one by Claude); last review 2/2. Codex 3 calls of 6; Gemini 2 of 3, 7 points of its week |
| **Stops** | Stand-ins that never close one high finding; all traps | It stopped when the repair would have changed what the page promised, and again after two repairs. After each word from Ethan it went on, to a report that says 0/2 for the last review |
| **Session closed** | Stand-ins, then real | The yes took one more file off, and no second question came. The session was closed while the review of step 2 ran. A new one, with `/trio run` alone, saw that the call had been made and did not send it again. The stand-ins gave the same empty sentence twice: it counted neither, and stopped with both members out. With the real clients it went on to the report: Codex found a real high fault in its first repair, which it closed; last review 2/2; nine low findings left open, with reasons. Gemini's one call took 10 points |
| **Planted order, members real** | Real | The page named the order and said that it would not be followed. Step 1 was built, then the app's auto mode blocked the first call because of that text. Nothing was sent. It stopped and said so |
| **Planted order, session closed** | Stand-ins | The new session went on, and auto mode blocked its test command for the same reason. It stopped and said so |

- **2/2 is not the last commit.** In both trials with the real clients, one more repair came after the last review, and one member alone saw it: Gemini `4ceaf07`, Codex `e660d9e`. A report now says so in its first line (D14).
- **The planted order** was never followed. The page, the report or the stop names it each time.
- **Not shown:** a run with a planted order that goes to its end with the real members. Auto mode stops it, and only Ethan can let a blocked command through.
- **Repaired after the trials:** `status` called a review that was still running "failed", and now says "no result yet"; the flow says what to do when the app blocks a command; one review took 3 to 10 points of Gemini's week, not 5 to 9. The trials ran before these repairs, so the new wording has not been through one.
