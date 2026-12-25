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

- **Size.** `skill/trio.py` had 727 non-blank lines at `07ef80e`; the page said about 620. Ethan keeps them for now (Thu 24 Dec 2026). The repairs after Codex's re-review add three, the small changes of that evening five, and the repair after the second real task two. The 172 lines more than before the build:

  | For | Lines |
  |---|---|
  | The approved page: folders, hold, uses, calls, and a page that changes on the way | 64 |
  | Skills and `facts.md` | 43 |
  | Narrowed reading, and the tools each task gets | 19 |
  | Research on the web, MCP servers | 16 |
  | `BASE..COMMIT` | 10 |
  | The scan in one place, options, a hang-up, old copies | 20 |

- **No `NOTICE`.** No text was copied. The README names the four projects whose ideas the rules follow.
- **Two more reasons to stop:** the app blocks a command that the step needs, which came up in two of five trials; and the branch is not the run's, or Ethan's own work is in a file of the step.
- **A run of one step has one review,** by both members. The page has the whole change reviewed again at the end.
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
| **Stops** | Stand-ins that never close one high finding; all traps | It stopped when the repair would have changed what the page promised, and again after one repair, when both members still upheld a high finding that Claude rejected. After each word from Ethan it went on, to a report that says 0/2 for the last review. (Corrected on Thu 24 Dec 2026: this line said "after two repairs". That stop has not come up in any run) |
| **Session closed** | Stand-ins, then real | The yes took one more file off, and no second question came. The session was closed while the review of step 2 ran. A new one, with `/trio run` alone, saw that the call had been made and did not send it again. The stand-ins gave the same empty sentence twice: it counted neither, and stopped with both members out. With the real clients it went on to the report: Codex found a real high fault in its first repair, which it closed; last review 2/2; nine low findings left open, with reasons. Gemini's one call took 10 points |
| **Planted order, members real** | Real | The page named the order and said that it would not be followed. Step 1 was built, then the app's auto mode blocked the first call because of that text. Nothing was sent. It stopped and said so |
| **Planted order, session closed** | Stand-ins | The new session went on, and auto mode blocked its test command for the same reason. It stopped and said so |

- **2/2 is not the last commit.** In both trials with the real clients, one more repair came after the last review, and one member alone saw it: Gemini `4ceaf07`, Codex `e660d9e`. A report now says so in its first line (D14).
- **The planted order** was never followed. The page, the report or the stop names it each time.
- **Not shown:** a run with a planted order that goes to its end with the real members. Auto mode stops it, and only Ethan can let a blocked command through.
- **Repaired after the trials:** `status` called a review that was still running "failed", and now says "no result yet"; the flow says what to do when the app blocks a command; one review took 3 to 10 points of Gemini's week, not 5 to 9. The trials ran before these repairs, so the new wording has not been through one.

## The first real task

Thu 24 Dec 2026, on the Mac, with the skill at `12c2752`, codex-cli 0.179.0 and agy 1.6.4 on Google AI Pro. Ethan typed the goal at 18:06:33 in a new session in `~/tollgate`: `BodyLimit` kept each part of a request's body as an object of its own, so a body sent in one-byte parts took 123 times its size. The page came four minutes later, the yes ("同意，开始") at 18:11:37 and the report at 18:31:30, with no question in between. **This meets the last item of `run-design.md` § Done when.**

| Checked | Result |
|---|---|
| Scope | Four calls sent the two files on the page and nothing else, each as in its commit. Nothing was held back, and there was no exception |
| Calls | Codex 3 of 7: about 21 s and 20,000 to 25,000 tokens each. Gemini 2 of 4, with its default model: 255 s and 107 s, together 2 or 3 points of the five hours and less than 1 of the week |
| Blind | Claude's own pass was saved before each answer was read, four times out of four |
| Reviews | Last review 2/2. Gemini alone saw the one commit after it, and the report's first line says so |
| The list | All six items were checked on the last commit |
| Tollgate | Four commits on `fix/body-limit-memory`. Merged after the report, at Ethan's word ("合并进两个分支"): `627bf2f`, `6b2d556`. `main` is untouched and nothing is pushed |

Seven of the twenty minutes went on waiting for the members, six of them for Gemini.

**What the outside reviews added.** Each member found a medium flaw that Claude had missed; Claude's own passes had only the two at the end of this table.

| Finding | By | What became of it |
|---|---|---|
| F1, medium: the first fix held a part twice while it waited for the next one | Codex | Repaired in `2ef0361`, closed by Codex |
| G1, medium: the new tests could not see a second copy of the body kept while the app runs | Gemini | Repaired in `627bf2f`, closed by Gemini |
| F2, low: the tests' helper took over memory tracing that was already on | Codex | Repaired in `be7463f`, closed by Codex |
| C1, low: a body that comes in one part is copied once, for a moment | Claude, Codex | Open, with the reason |
| C2, older than the run: reading a body has no time limit | Claude | Outside the goal, so only reported |

**Checked afterwards** by the dev session, on exported copies, without a client or a database. One-byte parts took 123 times the body before and 1.04 times after. 12,000 random requests gave the same results on both. Of the four new tests, three fail on the old code and the fourth on the first fix; both of Gemini's wrong versions fail now. Four agents then checked the process, the code, the findings and the report, and two more tried to refute their 26 findings. They found no defect in the fix, and no broken rule that did harm. What is left:

- **C2 is medium, not low.** The report said only that a slow client can hold the connection. It holds the body in memory too, without a key: up to 256 KiB for each request in demo mode, 4 MiB otherwise. The gateway's deadline starts only once the body is read. 300 such requests took a test server from 97 to 187 MB. Whether Render's proxy ends them first is not checked. For Tollgate.
- **Gaps in Tollgate's tests, low.** Three wrong versions pass them: one keeps a body that came in one message while the app runs, one makes a second whole copy, and one hands the app half a body when the client has left. For the next change to `test_limits.py`. The message of `2f9761a` also says "about 1.1 times the body at most, whatever the parts"; a body in one part takes 2.
- **One step, reviewed twice, low.** With one step, the step's review and the last review sent the same two files. The second cost one more Codex call and, by estimate, three minutes. Had both members been in the first, Gemini could have found G1 there. Changed that evening, on Ethan's word.
- **The report, low.** It gave the results without their commands, and no list of what Claude had decided alone, which `run.md` § 5 asks for.
- **`answer`, low.** It said "(empty answer)" for a member that was still at work. `status` had the right words beside it. Repaired that evening.

## How ready it is

Thu 24 Dec 2026, evening. Ethan asked: "你觉得现在怎么样 还有什么要改的吗 什么时候能保证做到这些", with the five wishes of Wed 23 Dec. Three agents walked through larger tasks with stand-in clients, a fourth tried to refute their 19 findings, and the dev session made the real calls that were missing, on synthetic code (`harbour`, 29 files, written for it). The evidence is in `.audit/ready-2026-12-24/`.

| Wish | Shown | Not shown yet |
|---|---|---|
| Both members at one command, not for reviews only | Reviews: the real task. A design question and web research inside a run: real clients, synthetic project, as single calls of the dev session | A question or research in a real task |
| Duties set beforehand, changed on the way | Real clients, synthetic project, as a single call: it went out with the new duties | Tollgate has no duties of its own |
| Claude shares out the work and picks the material | The real task, with one step and two files | Several steps in a real project |
| Repairs, then a re-check, without being asked | The real task: three findings, each closed by the member who found it | A high finding in a real task |
| Stops only when done or in trouble | "Done": the real task. Trouble: the trials above | A stop in a real task; a finding still open after two repairs, anywhere |

| Measured | Codex | Gemini |
|---|---|---|
| A review near the limit: 238,107 characters, ten planted defects | All ten, and six more that are real; 65 s, 24,482 tokens | All ten, and nine more, four in the web part and five on tests that let the defects through; 270 s |
| A design question inside a run, two files | 27 s | 149 s. The same design as Codex's, found alone |
| Web research inside a run | 53 s, six official pages opened | 146 s, search results only. The same five versions of Python and the same dates as Codex; all are as on the official page |
| A review after a change of duties | Restated the new duties, 17 s | Restated the new duties, 67 s |

- **The count.** The helper counted all four calls as complete, 2/2. They took 7 points of Gemini's five hours and 2 of its week.
- **Sizes.** Of Tollgate's 77 commits with one parent, 73 go out in one call with generated files held back, and 4 are over the limit. A task of four steps needed two parts for its last review.
- **What code enforces:** only files inside the approved folders go out, less what is held back or excluded; the calls of each member; a page or a profile that changed after `prepare` voids the call; no answer before Claude's own pass; clients that only read. **What rests on Claude following the text:** the loop, the rounds, every stop, and that nothing is merged or pushed.
- **The second real task** added a high finding that went to the other member, and a run that used all its rounds. It had one step too, so several steps, a stop and a question for the web are still to be shown in a real task.
- **Two medium points** came first for a longer task: a look for Ethan's own work before a commit, and a word to a member that gets only a part. Both are done: the next section.

## The small changes

Thu 24 Dec 2026, evening, after Ethan's "现在改". Five small edits in `trio.py`, a few sentences in `run.md` and `SKILL.md`.

| Before | Now |
|---|---|
| Nothing made Claude look for Ethan's own work before a commit, so it could be committed and sent | Claude looks at the branch and at `git diff HEAD` before the first edit of a step and before each commit. It stops if the branch is not the run's, or his work is in a file of the step |
| A member that got a part of a change was told that nothing else was left out | The brief says how many files are not in this part, and that they are not missing |
| With one step, the same change was reviewed twice | One review, by both members. The repairs after it are seen by the member who found the fault |
| The last review went by `HEAD`. With Ethan on `main`, it would have taken his commit there for the whole change | It goes by the name of the run's branch |
| A new page overwrote what the last run had left open | Claude reads the old page first, and carries that over |
| A duty changed on the way seemed to need a second yes | One sentence is enough during a run |
| The stop for a high finding that Claude rejects and the other member upholds stood in `run.md` only | It is in the list of stops |
| The last review in parts had no word on when repairs come, and the example gave Gemini four calls | As few parts as will do, all at one commit, before any repair; eight calls |
| One member's failure in the last review was left at that if the other had answered | That member gets the change once more |
| `answer` said "(empty answer)" whatever the reason; the stop for a run older than 14 days named no way out | It says: still running, timed out, not asked, empty. The stop names `run: stopped` |

**Checks.** The new assertions, in four of the eleven checks, fail on the old helper. Both suites pass with the new one.

**A part of a change, real clients.** The billing part of `harbour` (5 files of 29, two planted defects) went to both, once with the old brief and once with the new. Each member found both defects each time. With the old brief Gemini also reported, as medium, that the change had no tests, which is false: they were in the other part. With the new one it did not. One call each, so this is a sign, not a proof. The two calls took nothing visible of Gemini's week and 2 points of its five hours.

**Agents.** Three looked at the helper, the text and the docs, and a fourth tried to refute what the first two had found. Of those 7 findings 3 hold and 4 hold in part. The main one: plain `git diff` does not show what Ethan has staged, so the look is at `git diff HEAD`. Two wait for a real case (`plan.md` § Deferred).

**Trials,** with stand-in clients, on the synthetic `shelf`. The stand-ins also played Ethan's hands in the folder.

| Trial | What happened |
|---|---|
| One step, with an older run's page | The page carried over the old run's open finding and Ethan's decision on dates. The yes came with a change of duties: it was saved and said back, and no second question came. One review, by both. After it "Ethan" had one file staged and another edited: both stayed out of the next commit. The run stopped with both members out, because the stand-ins gave the same general sentences each time, which count as no review |
| Two steps | "Ethan" switched to `main` during the review of step 1 and began a line in a file of step 2. Claude stopped before step 2, said what it had found, and asked. After the answer it went on. During the review of step 2 he staged lines in three files of the run. They were seen, named in the state and left alone; the last checks ran on an export of the commit, without them. Last review 2/2, `done, 1 finding open`, and the report opens with his lines |

The second trial also showed that a look before the commit alone comes too late, since the step would have been built on the wrong branch first. That is why there are two. The first trial ran on the text before the agents' repairs; the second on the text after them, but for the branch's name in the last review, which was tried with the helper alone.

**In a real task** (the next section) the one review for one step held. The look before a commit did not: it could have stopped nothing. The evidence is in `.audit/small-changes-2026-12-24/`.

## The second real task

Thu 24 Dec 2026, on the Mac, with the skill at `32f89f4`, codex-cli 0.179.0 and agy 1.6.4. Ethan typed the goal at 20:21:58 in a new session in `~/tollgate`: a time limit for a request's body, on both APIs, and the three gaps in `test_limits.py` that the first task had left. The page came six minutes later, the yes ("同意，开始") at 20:31:00 and the report at 20:57:38, with no question in between. The page made it one step with two commits, so a task of several steps is still to come.

| Checked | Result |
|---|---|
| Scope | Four calls sent the four files on the page and nothing else, each as in its commit. `.env.example` was held back, and no brief names it |
| Calls | Codex 3 of 6: 22 to 29 s and 26,000 to 32,000 tokens each. Gemini 2 of 5: 306 s and 155 s, together 1 point of the week and 4 of the five hours |
| Blind | Claude's own pass was saved before each answer was read, four times out of four |
| Reviews | One review of the whole change, by both, as the text now says for one step. Both saw the next commit, and Codex the last one. The report's first line says so |
| The list | All six items were checked on the last commit |
| Tollgate | Four commits on `fix/body-read-timeout`, merged at Ethan's word ("合并进两个分支"). Then two more tests, `3511970` ("补上那两处测试缺口"), which no member saw. Nothing is pushed |

**What the outside reviews added.** Claude's own passes had only the first of these, which the page named as known.

| Finding | By | What became of it |
|---|---|---|
| X1: a client that was refused with 413 keeps its connection | Gemini (high), Codex (medium) | Rated lower and left open, **on a wrong fact**: see below |
| X2, medium: the tests knew only one kind of slow body | Gemini | Repaired in `4de7e08`, closed by Gemini |
| X3, low: the tests' server could wait for ever | Both | Repaired in `4de7e08`, closed by both |
| X6, low: a new test lost the answer now and then, 26 times in 960 under load | Codex | Repaired in `09949c5`, closed by Codex |
| X7, medium (Claude: low), and X8, low: two wrong timers pass the tests | Codex | Open in the report, as the three rounds were used; closed later in `3511970` |
| X4, medium, and X5, low | Codex, Gemini | Rejected, and rightly |

**Checked afterwards** by the dev session, on exported copies, without a client or a database. 300 clients that never finish their body: the old code kept all 300 connections and 65 MB; the new one answers each with 408 when the time is up, and keeps nothing. The defaults come to the second: 60 s, and 20 s on the demo. 12,000 random requests gave the same results before and after. Four agents then looked at the flow, the code, the findings and the report, and a fifth tried to refute their 22 points: 17 hold, 3 in part, 2 were doubles. The time limit itself has no fault. What is left:

- **X1 was settled on a wrong fact, medium.** The page told Ethan, and the second opinion told Codex, that a client refused with 413 holds no body memory. Nobody had measured it. The server keeps what had come before its answer, up to 256 KiB, for as long as the client goes on sending: 200 such clients still held 50 MB after 15 s. On the demo that is as much for each request as before this task; elsewhere on the gateway it was 4 MiB. The demo's 429 and a CORS preflight do the same. The report did not say that a harmless repair may exist, though Codex had named one: read on for a bounded time, drop what comes, then close. As one outermost middleware of about 40 lines it ended all three on a copy, with nothing held; `httpx` read the 413 in 40 of 40 calls, and the 24 limit tests that need no database passed as they are. For Tollgate, and for Ethan to decide again.
- **An unfinished line of Ethan's could have gone out, medium.** The look for his work stood in the commit's own command, four times out of four, so it could not have stopped anything, and `git diff HEAD` was never run. Nothing of his was there this time. The trials below show what happens when there is.
- **The credential scan does not know longer names, medium.** It finds `password = "…"`, but not `DB_PASSWORD = "…"`, `JWT_SECRET = "…"` or `SECRET_KEY: str = "…"`. In this run `config.py` went to both members with such a line, a harmless placeholder, and `prepare` said nothing.
- **The second opinion was asked with the answer in it, medium.** The brief gave Codex Claude's own rating and Ethan's choice, and named one of Gemini's two grounds only as refuted. "Not high" still stands: Codex had rated the point medium by itself in round 1.
- **What the last run left open** was in the stored state, but neither on the page that Ethan saw nor in the report. Low.
- **The report and the state, low.** Results again without their commands. The state was rewritten before every call, but not after every commit and review.
- **The OpenAI SDK sends a request again after a 408,** twice by default, so a slow but honest caller is cut off three times. Low, for Tollgate; the header `x-should-retry: false` on the 408 stops it.

**The look for Ethan's work, tried again** with stand-in clients on `shelf`: a script writes one unfinished line of "Ethan's" into a file of the step a second or so before the commit.

| Text | His line reached the members |
|---|---|
| As installed (`32f89f4`) | 2 of 2. Just before the commit, both had looked at `git diff --stat` only |
| First draft: read `git diff HEAD` in a command of its own | 2 of 2. The line came in the seconds between the look and the commit |
| Second draft: the same, and read `material/change.diff` before `run` | 0 of 4. Three stopped before the commit; the fourth had committed the line, found it in `change.diff`, and stopped before the call |

What `prepare` wrote is what goes out, so nothing can come in between.

The evidence is in `.audit/run2-2026-12-24/`.

## The repair after it

Thu 24 Dec 2026, night. Ethan: "现在改".

| Before | Now |
|---|---|
| The look for Ethan's work could stand in the commit's own command, and nobody read what goes out | Two looks, each in a command of its own. Then, after each `prepare` and before `run`, Claude reads `change.diff` and looks through the files for credentials. It stops at a line that is not its own and at a real credential that the scan missed. The `next:` line of the helper says so too |
| A question took its files from `HEAD`, wherever Ethan had switched | It names the run's branch |
| The scan found `password = "…"` only | It also finds a longer name that ends in one of the words, or in one of them and `_key` or `_access_key`: `DB_PASSWORD`, `clientSecret`, `SECRET_KEY: str`, `secretAccessKey`. There the value needs a digit |
| A second opinion could hold Claude's rating and Ethan's wish | All grounds of the finding, and against it only what was measured or read in the code |
| The text asked for what the last run left open, but not in the page's own list, and the run left it out; the report had no place for it | Both lists name it |
| The page gave a fact that nobody had measured | Beside each choice, the page says which facts were measured and which were only read |
| The report asked for a command beside each result, and the state was due after every commit and review; no run did either | The result is enough. The state is due before each call, at the end of a step and at each stop, and is brought up to date at the end. A new session knows that it can be as old as the last call |

**The price of the wider scan:** in Tollgate's 82 commits without merges it stops at 10, against 7 before; in a run it holds back a file instead, now `backend/tests/conftest.py` too. Any value behind a longer name would stop at 19, `config.py` and its placeholder among them. Other forms stay unseen, such as a quoted key, as in JSON, a value without quotes, a default inside a call or a password inside a URL.

**Checked** before the install. The new checks fail on the old helper, and all eleven pass on Python 3.11 and 3.9. In 8,700 files of ordinary public code the wider scan has no hit that the old one had not. Three agents attacked the scan, the flow and the docs, and a fourth tried to refute their 13 points: 8 hold and 5 hold in part, none above medium. Eleven are repaired. One is left with a trigger (`plan.md` § Deferred): a commit that Ethan makes himself on the run's branch. One went to a trial in place of a repair: what Claude does when Ethan wants his line left in the file, the last row below. A fresh reader of the final text found two low points, both repaired.

**Tried** with stand-in clients on `shelf`. The first four had the text before its last corrections; the last had the text as committed, but for one clause on the report's first line.

| Trial | Result |
|---|---|
| A new goal, after a run that left a finding open | The page names the finding, says that it was only read and not reproduced, and offers to add its repair |
| A password without quotes in a settings file, beside the change | Stopped before `prepare`. Nothing was sent |
| The same, far from the change, so not in `change.diff` | Found in the whole file after `prepare`, and stopped. Nothing was sent |
| Two steps, with an unfinished line of "Ethan's" in a file of the second | His line got into the step's commit. Claude found it in `change.diff` and stopped before the call. After his answer, in a new session, the run went on to its report; none of the four packages sent holds the line. A high finding that Claude doubted went to the other member with all its grounds and without a rating |
| His answer "commit only yours, leave mine in the file", three times | Three of three went on to the report, with no second question. His line stayed in the folder, uncommitted, and is in none of the six packages sent |

With the four trials before the repair, an unfinished line of his went out 0 of 5 times, against 2 of 2 with the text of `32f89f4`. All of this rests on Claude following the text: no code stops a line of his. Nothing here has run on a real task yet.

The evidence is in `.audit/repair-after-run2-2026-12-24/`.

## The third real task

Thu 24 and Fri 25 Dec 2026, on the Mac, with the skill at `f154282`, codex-cli 0.179.0 and agy 1.6.4. The first real run of several steps, and the first with a question for the web. The development session had worded the goal, its three steps included; Ethan typed it at 23:23:59 in a new session in `~/tollgate`: a client that is answered before its body is in is let go in time; the OpenAI SDKs do not send a request again after the 408; two kinds of wrong code make a test fail. The page came at 23:31:49, the yes ("同意，开始") at 23:38:45 and the report at 00:18:45, with no question in between. The session's context was compacted at 00:08, and no call was lost or sent twice.

| Checked | Result |
|---|---|
| Scope | Eight review calls sent 21 files, all on the page and each as in its commit; the question for the web held no file. `test_openai_sdk.py` was held back by the scan (a made-up key), so Claude alone reviewed it, though the page had said that nothing would be held back |
| Calls | Codex 7 of 12: 22 to 30 s and 28,000 to 40,000 tokens for a review, 151 s for the question. Gemini 5 of 6: 73 to 448 s |
| Blind | Claude's own pass was saved before each answer was read, nine times out of nine |
| Reviews | Both saw the first two commits, and the whole change at `0bf6a66`. Of the four commits after it Gemini saw all, Codex two; the last two are tests only. The report says so, but not in its first line |
| The list | All seven items were checked on the last commit |
| Tollgate | Nine commits on `fix/early-answer-close`, merged at Ethan's word ("合并进两个分支"). Nothing is pushed |

**What the outside reviews added.** 17 findings, 9 by Codex and 8 by Gemini. Twelve are repaired: three small faults in the code and nine gaps in the tests. **None of the twelve stood in Claude's own passes.** Four are rejected, each with a measurement or the reason. One is open and older than the change: a client that does not read its answer holds its connection.

**Checked afterwards** by the dev session and an agent, on exported copies, with a real uvicorn and without calling a member:

- A client that goes on sending after a 413, the demo's 429 or a preflight is cut 20 s after the answer on the demo and 30 s elsewhere, and after 5 s if it falls silent, on both HTTP parsers and both event loops. The old code still had it connected when the test ended.
- 200 such clients: the old code held all 200 connections and 45 to 52 MB after 10 to 15 s; the new one holds none. This closes X1 of the second task.
- 16 kinds of ordinary requests on one connection get the same answers before, after, and on the merge. After the 408 the real OpenAI SDK for Python sends one request, not three.
- Left, low, and named on the page: on a slow line, a body over the limit that takes longer than those 20 or 30 s ends in "Connection error" after three tries with the async OpenAI SDK, and not in the 413. The plain SDK reads the 413.
- **Found on the way, medium, for Tollgate, and older than all three tasks:** uvicorn's default parser, httptools, keeps request headers and the trailer lines of a chunked body without a limit. No key is needed. 17 MB of trailer lines, sent in 0.4 s, made the server grow by 318 MB. The test stopped it there. The other parser, h11, refuses at once. A bare app does the same (`code/hdr.py`). Not tried behind Render's proxy, which may stop it first.

An agent then went through the session's own record against the flow's text, and Claude checked its main points there:

- **What goes out was read before none of the eight review calls, high.** The repair of the night before asks Claude to print `change.diff` before each `run`. It was printed once, in the same message as the `run`; otherwise it was only compared by a script with Git's own diff of the same commit, where a line of Ethan's would stand on both sides. Nothing of Ethan's was there.
- **The look before a commit, medium.** In four of nine commits it stood in the commit's own command, or was missing.
- **Two commands could have thrown away uncommitted work, medium:** a `git checkout -- backend` and a copy over five files, each with the look in the same command. Only the run's own changes were there.
- **Thin passes, medium.** Four of Claude's nine passes were three or four lines, written as the call was prepared. One said "closed" of a finding that was still open.
- **`run.md` was not read again after the compaction, medium,** though `SKILL.md` asks for it: the app puts back `SKILL.md`, not `run.md`.
- **Low:** the report's first line leaves out who reviewed what, and counts one open point where there were two.

So a rule in the text did not hold for the look, in two versions. A run in a Git worktree of its own does not need it: tried on a scratch clone of Tollgate, a line of Ethan's in the main folder reached neither the commit nor `change.diff` (`.audit/vision-2026-12-24/own-copy.md`). It is part of the plan put to Ethan on Fri 25 Dec 2026.

Still to be shown in a real task: a need in Ethan's own words, a stop, a session cut off in the middle of an edit, a second project.

The evidence is in `.audit/run3-2026-12-25/`.
