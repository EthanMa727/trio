# Trio · vision and plan

The only plan: what Trio is for, how Claude works on it, and the next steps in their order. What is not in here is not done. Ethan asked for it on Fri 25 Dec 2026: one clear plan, the wrong turns cut, faster work, and a plan that is also the rule for each next step.

**State:** S1 and S2 (Fri 25 Dec 2026), S3 and the trial of Codex's sandbox (Sat 26 Dec 2026), and S4 (Sun 27 Dec 2026) are done. The flow of S4 has gone through a made-up project and through a piece of Tollgate where a mistake is costly; in neither did the votes end in agreement. S6 (Sun 27 Dec 2026) has cut the rounds to two and given levels to what is found; a second real project has measured it (Mon 28 Dec 2026, § 5): it holds, and it is not faster. S7 (Mon 28 Dec 2026) made the first votes smaller and gave Gemini pages and texts alone; a third real project has measured it (the same day, § 5): waiting for votes takes half as long, and the whole still takes longer than said. S8 (Tue 29 Dec 2026) closed what was still open, and S8.1 (the same day) repaired what an audit from outside had found. S9 (the same evening) lets the others stand in for a member at its limit. S5 is shelved, so **Trio is finished**: no step is open, and only a real case or a word of Ethan's opens one. What comes after S3 was planned anew on Sat 26 Dec 2026, from a draft of Codex's and two reviews of it, Claude's and agy's; Ethan chose the merged version. Both members had looked at the plan before it (`86e8e2e`): five points each, none in the way, none against a wish of Ethan's.

## 1. Vision

- **V1 · Claude manages the team.** From the first request Claude works out what this project needs, divides the work and starts useful independent tasks together. Claude tracks progress, resolves blockers, verifies and integrates the results. Ethan carries no papers between them and opens no sessions for tests.
- **V2 · Two kinds of work.** A single job, such as a study, a question or a review; or a whole project. Ethan types `/trio` once in a session, and plain words do from there.
- **V3 · Research.** All three search, each alone: on the web, in depth where the question needs it, with the skills and servers (MCP) that Ethan names. Ethan gets what they agree on and where they differ. Then each reads the other two and says what is wrong or better there. Ethan talks it over with them, or sends them for another round. What comes of it can become a project.
- **V4 · A project.** All three look for material and write a plan, each alone. They read each other's plans and argue them out, and Claude takes the best one, with what is better in the others. Ethan says yes once. Then it is built in big nodes: the parts of one at the same time, each alone, without votes in between, and at its end the three review the whole of it, Gemini its pages and texts. So it goes on until it is done or a real problem stops it.
- **V5 · Choose roles for each project.** Within Ethan's instructions, Claude weighs the project's goals, risks and dependencies, each model's fit for the task, its overall capability and the quota available. Claude usually has more quota. Any member can own research, design, diagnosis, tests or implementation drafts. Claude applies changes. The share of work and the choice of member can change as the project progresses. Ethan can set or change duties in plain words.
- **V6 · Merged and pushed without a question** when all three agree, each on what it is asked about (M1). Ethan hears of it only when they do not.
- **V7 · Every step leaves a trace:** from a line of code back to who asked for it, who said what, what was tested, who agreed, and how to undo it. The commit message carries the number of the record.
- **V8 · Little disturbance.** One yes at the start of a project, one report at its end. In between only money, an account, a real key, data that would be deleted, a disagreement that Claude cannot settle, or no way on.
- **V9 · No extra cost.** The three subscriptions that Ethan has; no API keys.

Nobody can promise that every fault is found, that three who agree are right, or that a project always gets done. So the project's own tests and an easy way back stay.

## 2. Every wish, and where it stands

What Ethan has asked for since Mon 21 Dec 2026, in Ethan's words where they are short.

| Wish | In here | Today |
|---|---|---|
| One command moves all three, "不仅仅是审查" | V1, V2 | For a review, a question, a study and one change |
| Duties set beforehand, and changed on the way | V5 | Works |
| Claude manages the project from the start, “多个 AI 同时干活，并且管理好它们” | V1, V5 | Two calls give two members different tasks side by side (tried with stand-ins, Sat 26 Dec). Following up, and putting the results together across a project: works, on a made-up project and on a piece of Tollgate (S4) |
| It repairs by itself and goes on to the end, or to a real problem | V4, V8 | Within one change: three real ones in Tollgate, two made-up ones to the merge |
| Web search, deep research, skills and MCP where a task needs them | V3 | Works on made-up material; one question for the web in a real task. Gemini only searches: pages, sub-agents and servers are for Codex and Claude |
| All three look for material and plan, "再探讨和分析 找到最优解" | V4 | Works (S4) |
| Keep model assessments current as models change | V5 | `quota.py` prints models and quotas and says what has changed; `~/.trio/models.md` keeps what real work has shown (S4) |
| Assignments based on project needs, task fit, quota and overall model capability | V5 | By a list of five lines in `skill/project.md` § 3 (S4) |
| Codex and Gemini do more than reviews, "开发、测试、问题排查" too | V5 | Drafts as text. Codex writing and running tests in a copy: S5, shelved |
| A single job: each alone, what is the same and what differs, then each judges the others | V3 | Works, from any folder (S1) |
| A talk with the three, a second round, then a plan, then it is built | V3, V4 | The talk and the further round: in the flow since S1, not used yet; the plan and the build work (S4) |
| "每一步要留痕", "之后有问题可以回溯" | V7 | Works (S2) |
| "只有high再进行报告或者停止 其余的都保留到集体审计的时候"; audits by all three only at a project's start, in research and at the end of a big node | V4, M3 | In the rules and in `trio.py` since S6; held in a real project (28 Dec): nothing stopped the work in between, and four nodes went in by it |
| "不要过度打扰我" | V8 | One yes to a project's settings, then one report for each change (S2) |
| Merged and pushed when all three agree, a word only when they do not | V6, M1 to M8 | Works for small changes: all three of Tollgate's went in after one vote with three yeses and no question, the slowest in 17 minutes (`1e0be23`, `9af1534`, `5cac16b`). The two large ones of S4 each needed a word after three votes; since S6 there are two rounds, and no question about the content |
| "每块首审最多 15 万字符，Gemini 只看页面和文字" | M1, M9 | In `trio.py` and the rules since S7 (28 Dec); measured in a real project the same day (§ 5) |
| "其中有一个到上线了 就可以问一下我 我同意了就开启这个模式": the others stand in for a member at its limit | V5, M10 | In `trio.py`, `quota.py` and the rules since S9 (29 Dec); used for S9 itself, not yet in a real project |
| Tests in the background | V1, R4 | Works |
| One clear plan, separate folders, faster work | R1 to R8 | S0 |
| Look at what the market has, "不能闭门造车" | R9 | Before each step, since Fri 25 Dec |

## 3. Working rules

They hold for every step.

- **R1 · One step at a time,** in the order of § 5. Nothing beside it.
- **R2 · Say it first.** Before a step, one message: what gets built, how long it takes, what Ethan can do with it afterwards.
- **R3 · A time cap for each step.** At the cap Claude stops, hands over what works and names what does not. More time needs Ethan's word.
- **R4 · One round of checks:** the automatic tests, one trial with the real Codex and Gemini on a made-up project, one look by both at the change. Claude calls them itself. No second round, no audit papers for Ethan to carry, no crowd of agents over a draft.
- **R5 · Repair what counts:** lost data, a leak, a wrong merge, or what blocks the step. The rest gets one line in § 7.
- **R6 · No work ahead of a yes:** no scratch versions and no trials for something that Ethan has not approved.
- **R7 · Three papers:** this plan, `reference.md` (how today's version works) and `.audit/status.md` (where things stand). A step's result is at most ten lines in here. Older papers go to the archive.
- **R8 · Real use decides.** Each step ends with a real job of Ethan's, not with more tests.
- **R9 · Look outside first.** Before each step at most ten minutes on what already exists. The message of R2 says what is taken over and from whom, and why the rest is made here. Copied text keeps its licence notice, in a `NOTICE` file.

The hard rules of `CLAUDE.md` stay: subscriptions only, no bypass flags, no keys, private code and the web never in one call, nothing deleted without a question.

## 4. Merging and pushing

In force from S2 on.

- **M1 · What a yes is.** Codex and Claude have each seen the whole change, Gemini its pages and texts, all with Ethan's request word for word, and each says yes (one exception: M3). A change that has neither a page nor a text needs no yes of Gemini's (Ethan, Mon 28 Dec 2026). A member that is out, at its limit for instance, is not a yes: that merge waits, and other parts go on, unless Ethan has let the others stand in for it (M10). A yes counts for one exact commit on the branch as it then stood: when either moves, the tests run again and all three vote again. A change that they did not see whole, because a file was held back or left out, waits for Ethan.
- **M2 · The project's own tests** pass on exactly what goes in.
- **M3 · What stands against a change,** from the first vote on (Ethan, Sun 27 Dec 2026):
  - something that was asked for and is not there, or does not work in ordinary use;
  - a high point: a fault that the change brings in, or was meant to end and does not. Somebody meets it in ordinary use or can bring it about on purpose, and it does real harm: data lost or garbled, money wrong, a secret or somebody's data shown, somebody does what they may not, something that worked stops.

  Everything else is medium or low, holds nothing up and goes on a list, older faults too, the harmful ones first. The next node begins with the list; at the last one each point is repaired, left or dropped, and the report names what is left. If a member says no all the same over a medium point, Claude may settle it, with what shows that it does not count.
  - **After a no** Claude repairs the point, or shows by a test that it is wrong, and all three vote again. Nobody is asked again without a new change or new evidence; if it happens, the no stands, with its points.
  - **Two rounds at most.** After the second Claude finishes it. What is rated high is repaired, with a test; it may stay only if it has nothing to do with what was asked for and is no worse than before the change, and Claude has tried that. Then Codex, and Gemini where a page or a text is in it, looks once at what has changed since that vote. It is no vote; what it rates high Claude repairs, with a test, and nobody looks at that; after a look that rates nothing high nothing more is changed. The report begins with all this, and names what nobody but Claude has seen.
  - **With Ethan stay** what was asked for and is not there (if it is built after the second vote, all three vote once more, as somebody has to see it), a possible credential, M4 and M5, and a high point that Claude can neither repair nor show to be no worse.
- **M4 · Ethan is asked first, even when all agree,** about the files that say what the AIs or the CI may do, such as `CLAUDE.md` and `.github/`.
- **M5 · A branch that changes something live** stays with Ethan. In Tollgate that is `main`.
- **M6 · The remote first.** If it refuses, nothing is merged here either. Nothing is ever forced.
- **M7 · The way back** is a small change like any other, with the same vote; Ethan's word alone is enough, too.
- **M8 · The first real job stays on this Mac.** Ethan reads its report and says "push". From the next one on it goes by itself.
- **M9 · A first vote holds 150,000 characters at most,** a later one 250,000, so that the repairs fit (Ethan, Mon 28 Dec 2026). What is larger is cut into two that each work alone; what cannot be cut is Ethan's.
- **M10 · A member at its limit** (Ethan, Tue 29 Dec 2026). Claude asks once; on a yes the other member and Claude let a change in, until the limit is over and a day at most. The other one reads the whole change, and two sub-agents of Claude's that have built none of it try it out and read it. Each such merge is marked; the member reads all of them once it is back, and before that nothing is finished or goes live. With both out nothing goes in.

M4, M5 and M8 are Claude's additions to Ethan's words. Each can be struck out.

## 5. Steps

Times are Claude's own work, estimated from the last repair round (about one and a half hours).

| | What | Time, cap | Done when |
|---|---|---|---|
| **S0** | One plan; the three projects in their own folders | done | Fri 25 Dec 2026 |
| **S1 Research** (done) | Ask from any folder. Three answers, each alone; each then reads the other two, once and without names; one report, where the page decides and not the count; a talk; a further round. No record is deleted after 14 days any more, those of reviews included. A skill from another project never goes into a call with the web | 1 h, cap 2 h | Fri 25 Dec 2026: a real question of Ethan's has gone through both rounds and come back as one report |
| **S2 Small requests** (done) | Plain words such as "fix this": built in a copy of its own, which keeps the project's team and its `never send`; reviewed, repaired, voted on, merged, pushed, one report. The trace. The page of `/trio run` goes; a project's settings name once what may be sent. Settled first (R9): an own merge, or GitHub's pull request with required checks and auto-merge if that costs nothing | 2 to 3 h, cap 3 h | Fri 25 Dec 2026: on a made-up project one request has ended merged and pushed without a question, and one on which the three differed in one message |
| **S3 Tollgate** (done) | One message with the settings, the script for its tests and the number of commits that already wait on the branch, since the first push takes them along; Ethan says yes and names the first job. Only `feature/console`. Before the second job: Codex at `medium`, Gemini's model by its name, and a way out of the last no (M3) | 1 h, cap 1 h, then the job | Sat 26 Dec 2026: the second job went in and out without a word from Ethan |
| **Trial of Codex's sandbox** (done) | Can Codex write in its own copy and nowhere else, without a network, and which of a project's tests run there? No model is called | cap 20 min | Sat 26 Dec 2026: it can, and S5 is on |
| **S4 A whole project** (done) | A small project from one paragraph to its end: three plans, one yes, different tasks side by side, a vote on each milestone, and at the end a check by an agent that built none of it | 2 to 2½ h, cap 2½ h, then the project | A made-up project: one paragraph in, one yes, one report out. Before the first review each member has handed in a different piece, and it is written down what was used and what went back. A new session goes on and repeats nothing. The last check finds a fault that was put in on purpose. Then a real project that Ethan names |
| **S5 Codex writes and tests in a copy** (shelved) | Not before Ethan asks for it, or Claude's quota runs short. Codex writes code and runs tests in a throw-away copy, and hands in a patch. Claude scans it, reads it and puts it in | 2 to 3 h, cap 3 h | In such a copy a failing test that needs no database is made to pass. A write outside it and a connection are refused. Fewer drafts go back than in S4 |
| **S6 Fewer rounds, and levels** (done) | What stands against a change, and what goes on a list; two rounds and one look at the repairs; levels on the way through a stage; the foundation tried out beside the building; later stages begin once the interface is fixed; what a project's time went into | 50 min, cap 75 min | Sun 27 Dec 2026: the real members let a made-up change with a medium fault in at once, and stop one with a high fault. Then the next real project is measured |
| **S7 Smaller first votes, Gemini on pages and texts** (done) | `prepare` refuses a first vote over 150,000 characters; of a change Gemini gets the pages and texts, and is not asked where there are none | 30 min | Mon 28 Dec 2026: the real members vote on a made-up till, and Gemini calls nothing missing that it was not sent. Then the next real project is measured |
| **S8 The finish** (done) | What was open in § 7 and could be settled: calls counted for each milestone; sub-agents that know when a merge runs; a no that a blank line made `land` forget; agy 1.6.5 tried; the papers put right | 25 min, cap 45 min | Tue 29 Dec 2026: all checks and all probes pass, both members have looked once, and it is installed |
| **S8.1 What an audit found** (done) | Seven points: what a member has said of exactly this change stands when it is asked again; an empty answer and a point without a rating are no yes; one reading of the profile, and no `..`; calls counted one by one; another default model or effort is news; a file lost in preparing; what a milestone's calls are made of | 40 min, cap 75 min | Tue 29 Dec 2026: each is shown by a test that fails on the version before, every real answer so far reads as it did, both members have looked once, and it is installed |
| **S9 The others stand in for a member at its limit** (done) | One question, one line in the profile with an end, the other member reads all, two sub-agents in Claude's place, each merge marked, and the reading afterwards | 35 min, cap 50 min | Tue 29 Dec 2026: Codex at its limit, the real Gemini has stopped a made-up change with a fault in its program and let the repaired one in, with a mark; and S9 was looked at in its own way |

- **What Ethan does:** names a project, and says yes to its plan.
- **What goes to Codex and Gemini:** Trio's own code once for each step (R4). From S3 on, the folders of a project that Ethan has named once for it.
- **Rules that change with a step:** S1, in research and planning the members see each other's answers once, after all have answered, and never in a review or a vote. Claude's answer goes out with them, so it is written in public terms and scanned; answers to a question with project files never go into a call with the web. S2, `/trio` is typed once in a session, and § 4 takes the place of "never merge, never push". S3, the folders that Ethan names once for a project take the place of a commit and a file list each time (`CLAUDE.md`), and Tollgate's own rule "no pushes for now" ends for `feature/console` only, and that is written in a Tollgate session. S5, Codex alone may write, in its own throw-away copy and nowhere else (`CLAUDE.md`).
- **When a quota runs out:** (what is left can be read beforehand: `agy usage`, and Codex's own account call) other parts go on, and a merge waits for the member, or the others stand in for it at Ethan's yes (M10). The app carries the work over Claude's own five-hour limit if "Auto-continue" is ticked. A weekly limit means waiting.

**How S4 runs** stands in `skill/project.md` since Sat 26 Dec 2026.

**How S5 runs,** once it is taken up again

- By a permission profile that opens Codex's own folder for writing, and nothing else. Never by `--sandbox`: that drops the limits on reading.
- The approved files go in as they are, without Trio's marks at their end, which would stop a program, and with the dependencies.
- No network also means no port on this Mac: no database, no browser test, no test that starts a server. All tests of Tollgate's back end need a database, so there S5 is for the front end's unit tests.

**Result of S1** (Fri 25 Dec 2026). `ask --web` in any folder, `ask --after` for the second look, the flow in `skill/SKILL.md` § Research. The first real question, how to earn with short dramas in Australia, went through both looks with both members (358 s and 316 s) and came back as one report. All three changed something on evidence from a page. Opening the pages settled two points that a count would have got wrong: the job board on which both members rested their first choice had no open job that day, and Meta's own page is stricter than both had said.

**Result of S2** (Fri 25 Dec 2026, about 45 minutes). The flow is in `skill/work.md`; `trio.py land` counts the votes, runs the project's checks on the very commit that goes in, pushes it and merges it; `log.md`, the `Record:` line and `refs/trio/` are the trace. Trio merges by itself: GitHub's auto-merge knows nothing of the three votes, and costs money for a private repository. Tried with the real clients on a made-up project, with a remote on this Mac: one request was in and pushed after three and a half minutes without a question; "take it back" undid it the same way, in two; one that clashed with a duty of Gemini's ended in one message after two votes, and went in at the word of whoever played the owner. Both members looked at the change once: 16 points, all true, all repaired. They have not seen the repaired version. Not tried: a real project, a push to GitHub, and in the app the move into the copy (`EnterWorktree`).

**Result of S3** (Sat 26 Dec 2026). The first job, a client that does not read its answers, went from Ethan's words to the merge in 34 minutes (`9dd9d58`): three votes, which found three faults that the tests had not, and one last no, over 73.1 s and not 72 on an overloaded server, which Ethan had to lift. Since then M3 has a way out. Ethan read the report and said "推送". The second, a budget typed with a comma for the decimals ("修预算", 15:04), was merged and pushed at 15:13 (`1e0be23`) without a question: one vote, three yeses, the checks in four time zones. It was the first vote with Codex at `medium` (20 s) and a Gemini model by its name (95 s). A push starts no CI there, so the project's `checks.sh` is all that stands before it. Not seen in a real job yet: a no that Claude settles, a vote that a member misses.

**Result of the trial** (Sat 26 Dec 2026, under ten minutes, `codex sandbox` of Codex 0.179.0). With its own folder open for writing, a command writes there and nowhere else: not in the home folder, `/tmp`, `~/trio` or a folder beside it, nor through a link. It reads nothing outside either. It reaches no address and no port on this Mac, and cannot open a port of its own. A made-up Python project went from red to green in it. Of Tollgate's front end all 110 unit tests passed in 4 s, 8 failed once a fault was put in, and the type check runs; the dependencies are there in 3 s (`cp -cR`). Not tried: Codex itself at work in it, which is S5.

**Result of S4's made-up project** (Sat 26 Dec 2026, 15:35 to 17:12). The flow is `skill/project.md`; `skill/quota.py` prints quotas and models; `~/.trio/models.md` keeps what real work has shown. Both looked once at it: 20 points, nearly all taken over. Then a made-up project, a page on which a flat shares its costs, by sessions that knew the skill's texts alone (`.audit/s4-trial-2026-12-26/`):
- **Worked.** One paragraph, three plans and their judgement, one message after nine minutes, one yes. Codex wrote the sums and Gemini the tests for them while Claude built the page; both were used before the first vote. The first session was cut off with both calls out and the page unsaved: the next one knew after a minute where things stood, and repeated only what had died. Somebody who knew nothing of the work found all three faults that had been put into a copy, past the project's 38 tests. The tool does what was asked for, and the report names what it does not.
- **Did not work.** The vote: four rounds, all with true faults, each time rarer ones, at the end clicks within milliseconds and characters that nobody sees. A repair that changed the storage brought new ones. So whoever played Ethan was asked twice more after the yes, and 40 minutes became 80.
- **Changed since.** A vote says what is high and what is medium, and asks how somebody comes to a fault in real use; with the first version of that both rated the rare ones medium at once. The third vote without agreement says so. The smallest repair; what is hard to change later goes to a member before the vote; what is small and still open gets a milestone of its own (since S6 it goes into the next one). Decided after it: Claude may settle medium points of both members, too (M3).

**Result of S6** (Sun 27 Dec 2026, 17:19 to 18:05). What stands against a change, two rounds and one look, the list, levels on the way, the foundation tried out beside the building, and where a project's time went: in `skill/work.md`, `skill/project.md`, the briefs and `trio.py land`.
- **Looked at once by both:** 21 points, all true, 20 of them repaired. Four of Codex's were ways past `land`: the same version asked again until a yes comes, a look with a file held back, a high point of the look that nobody answers, and what Claude alone finds missing.
- **Tried by a sub-agent** that built none of it, on the version after that: in eight minutes nine more ways in and nine places where an honest session is stuck. Most of the ways in were a point that is asked away, by another vote, another look or a step back. Eight of the nine are closed. The ninth, a no that is forgotten when a blank line in the file with Ethan's words has changed (closed in S8), and the rarer of the others stand in `reference.md` § Open findings. Its own tests were the acceptance. Neither member has seen these repairs.
- **Tried with the real members** on a made-up till (`.audit/s6-trial-2026-12-27/`). A change with a test taken out went in after one vote: both named it, medium, and said yes. One with two faults in its sums took two votes, each with true high points, the second one brought in by the repair; Claude repaired it, both looked at that, and it went in.
- **Measured in a real project** (Sun 27 and Mon 28 Dec 2026): a workspace's own provider keys in Tollgate, `528505e` to `90aabaf`. Detail: `~/.trio/projects/70d1a6ed344a/byok-project.md`.
  - **Time.** Two hours and 17 minutes of work, where two hours had been said, and four hours of waiting for one word of Ethan's. The first whole version, with the parts of all in it, passed every test after 32 minutes. Nine votes and four looks took 70 minutes, four merges 14, repairs with nothing else beside them 20.
  - **What the votes brought.** 24 high points that hold, such as a pasted key stored in the clear, a provider's account details told to callers, and a deletion that went on after Cancel. Six of them had come in by the repair before. Three did not hold: both members knew Anthropic's API only as it was before October, and Codex twice took a step of the work for the version that is deployed.
  - **Agreement.** In none of the four nodes: Codex said no nine times of nine, each time with something true in it; Gemini yes eight times. Claude finished all four by the rule of S6. Ethan was asked nothing about the content, but twice for more calls: Codex 16 and Gemini 15, where at most 12 had been said.
  - **What slowed it.** The 250,000 characters: three nodes came within 2 % of them, one had to be cut in two, and six times words had to go so that a repair would fit. And Gemini: a vote takes as long as Gemini does, 4½ to 6 minutes, and it found no high point that Codex or the sub-agent had not.
  - **What helped.** Four parts at once, back within 24 minutes. Codex's 73 tests from the list alone passed at the first go. The sub-agents that try the running thing: one found that a cancelled deletion goes on, one as a user that the page jumps.

**Result of S7** (Mon 28 Dec 2026, 13:12 to 13:40). `prepare` refuses a first vote over 150,000 characters. Of a change Gemini gets the pages and the texts, by a list of file kinds in `trio.py` or by the project's own line `gemini.sees`; where there are none it is not asked, and `land` needs Codex's yes and Claude's. The words of a vote moved into `skill/vote.md`, which kept `trio.py` at 1,100 lines.
- **Looked at once:** Codex at the program, 8 points, all true, 6 repaired; Gemini at the texts, 10 points, all true, all repaired. The one that counted most: what Gemini rates high in the look was lost where the vote had held nothing for it. Only Claude and the tests have seen the repairs.
- **Tried with the real members** on a made-up till. A change with a page went in after one vote, and Gemini called nothing missing that it had not been sent. One whose page and README lacked something was stopped by both. One of a program alone took two votes and a look by Codex, about 30 s each, and Claude finished it.
- **Reckoned back on S6's real project:** 8 of the 13 calls that Gemini had there held neither a page nor a text, so waiting for votes would have taken about 35 minutes and not 68. Against that, three of its four nodes began over 150,000 characters: about seven nodes in place of four, each with votes and a merge of its own. The whole may therefore save little, perhaps ten minutes; the next real project will say.
- **Measured in a real project** (Mon 28 Dec 2026, 14:41 to 17:24): a workspace's own servers in Tollgate, at an address that it types in, `5982ef3` to `0c4c5c4`. Detail: `~/.trio/projects/70d1a6ed344a/addr-project.md`.
  - **Time.** Two hours and 44 minutes of work, where two hours had been said, and no question to Ethan. The first whole version, with the parts of all in it, passed every test after 26 minutes. Ten votes and five looks meant 37 minutes of waiting, where nine and four had meant 70 in the project before; five merges took 18 minutes, and three more that did not get through nine.
  - **Smaller first votes.** Five nodes where four were planned: the pages were measured before their vote, at 237,645 characters, and cut. No repair had to wait for room and no word had to go for one. Once 2,000 characters too many went by leaving an old test file alone.
  - **Gemini on pages and texts.** Asked in six of the fifteen, three to five minutes each. It said yes in all four votes; its one high point Codex had as well.
  - **What the votes brought.** 21 high points that hold, such as a server that keeps everybody waiting by sending a byte at a time, a mistyped key that takes the place of a good one, and a deployment that moves to another server because its owner looked at the list. Four had come in by the repair before. Six did not hold or were meant so; three of these spoke of the minute in which an old version runs beside the new one, or of time without a network.
  - **Agreement.** In none of the five nodes: Codex said no ten times of ten, nine of them with something high that was true. Claude finished all five by the rule of S6; in three of them the last repair has been seen by Claude and the tests alone.
  - **What helped.** Sub-agents that read the later nodes while the first was still in its votes: what they found was repaired before anybody voted. One that attacked the running thing with a hostile server found in ten minutes the two worst faults, which no reader had seen, and measured each repair. A second user at the end went through all nine lines, and all held.
  - **What slowed it.** Every node takes two votes and a look, since Codex finds something new and true in each round. And merges beside sub-agents: two ran into time limits, once because two of them had filled the computer, once because a new test was too slow with three time zones at once; a third met a browser test on its own port.

**Result of S8** (Tue 29 Dec 2026, 16:27 to 16:45). What § 7 still held is settled, and what was found on the way is repaired:
- **A no that a blank line made `land` forget** was worse than it had been written down: with one more blank line in the file with Ethan's words, a change that Codex had been against went straight in after a later yes. Shown on the old program by a test, closed in the new one, for votes of before as well.
- **Clients:** agy had updated itself to 1.6.5 in the middle of a session. All twelve probes pass, one of them after the probe had learnt that Codex's log can also say `Command denied by sandbox`.
- **Rules:** calls are said for each milestone; each sub-agent knows the ports of the checks and stops when they run; a finished project file moves aside before a new one begins; the clearing up waits until `merged` has been read.
- **Looked at once:** Codex at the programs, 6 points, and Gemini at the texts, 8 points, all true, all repaired. The one that counted most: the first repair would have made votes of before unreadable. Only Claude and the tests have seen the repairs.

**Result of S8.1** (Tue 29 Dec 2026, 17:07 to 17:42). Ethan brought an audit made elsewhere, with seven points. All seven were shown on the version before, and all are repaired:
- **The three that count.** Where the same change was asked again because a member was out, a high point or a missing wish of the first answer was gone once the second said less, in a vote and in the look: wrong code went in. An answer with nothing in it, and points without a number, passed for a yes. A profile with a BOM, an odd line end or a full-width space lost its `ask first`, and `may send: ../` meant the whole project.
- **None of it has happened.** In 95 real reviews and votes nobody was ever asked twice about the same change, no answer was empty, and the four profiles read alike in both versions.
- **Looked at once:** Codex at the programs, 8 points, seven of them true and repaired, one that cannot happen on this Mac; Gemini at the texts, 9 points, all true, all repaired. The one that counted most, seen by Claude, too: `..` under `never send` would have let a folder out. Only Claude and the tests have seen the repairs.
- **Tried with the real members** on a made-up till, in part: Gemini's answers were read as they were meant, and nothing went in without Codex. Codex's five hours had been used up by other work that afternoon (back at 21:15), so the same change asked twice has been tried with stand-ins alone. Both clients are called word for word as before (compared for a review, a question and research).
- `trio.py` stays at 1,100 lines: what the clients are told at their start moved, word for word, into `skill/seats.json`.

**Result of S9** (Tue 29 Dec 2026, 18:07 to 18:32). The setting `without` in `trio.py`, the line for it from `quota.py`, and the rules in `skill/work.md` § 6.
- **Looked at in its own way,** as Codex was out: by two sub-agents that had built none of it, one that attacked a copy with eight scripts and one that read the diff, and by Gemini, which read all of it in eight minutes. 33 points, many of them the same, all true; all are repaired but two, a medium no that Claude may settle as ever, and the hour that comes twice when summer time ends.
- **The worst:** what Codex had rated high before it ran out was forgotten once the others voted, and the attacker got four such changes in. Now `land` holds a change to each of these points. Next: the one that stood in had only its own duties; and the mode outlasted its time.
- **Afterwards** all eight scripts were run again on the repaired version, and nothing went in that should not. Only Claude and the tests have seen the repairs.
- **Tried with the real Gemini** on a made-up till: it found a fault in the program and held it up; repaired, the change went in with its mark, and `prepare` named it for Codex.
- **Still to come:** Codex reads S9, and what S8.1 changed after its look, once it is back; and a real project.

**Taken over from others** (R9). Ideas so far, no text or code. The earlier comparison is in `.audit/archive/3-new-plan/market-2026-12-25.md`.

| Step | From | What |
|---|---|---|
| S1 | [Model Crosscheck](https://github.com/SameerKhan/model-crosscheck), `tri-research` and `tri-decide` (MIT) | Every fact with its source, its date and the page's own words. Where answers differ, the page is opened again and decides. In the second look Codex opens the sources again and Gemini looks for what contradicts them |
| S1 | Crosscheck; [agent-council](https://github.com/yogirk/agent-council) and [council-skill](https://github.com/tsenart/council-skill) (both MIT) | Names are hidden in the second look. Who changes their mind says what changed and on which evidence. The report keeps the first answers and the minority's view |
| S2 | GitHub; the merge queue of [Gas Town](https://github.com/gastownhall/gastown) (MIT) | The checks run on exactly what goes in (M2). GitHub's way needs GitHub Pro for a private repository |
| S2 | [Entire](https://github.com/entireio/cli) (MIT) | One line in the commit message, `Record: <number>`. It outlives a rebase, and it names no AI |
| S4 | [Codex App Server](https://learn.chatgpt.com/docs/app-server) and [Antigravity CLI](https://antigravity.google/docs/cli/reference/) | Check which models and quota readings the installed clients expose. Availability alone says little about task quality. |
| S4 | [Factory's Missions](https://factory.ai/news/missions-architecture) | The list before the parts; the check as a user. In its own example four of six milestones passed only in round 4: S4 counts whether three rounds (M3) are enough |
| S4 | [ralphex](https://github.com/umputun/ralphex) (MIT); [CCG](https://github.com/fengshao1227/ccg-workflow) (MIT) | Rounds that bring no change end the loop. CCG's split between front end and back end |
| S9 | [agent-loops](https://skills.sh/nickcrew/claude-ctx-plugin/agent-loops) (no licence named on its page) | Where a reviewer is missing, another model first, and one's own family only beside it; never whoever wrote the change. Asking first, and a reading afterwards by the one that was missing, were found nowhere |
| S4 | [Orca](https://github.com/stablyai/orca) (MIT) | [Task dependencies](https://orca.dev/docs/cli/orchestration), [quota and reset times](https://orca.dev/docs/agents/usage-tracking) and [short progress notes](https://orca.dev/docs/cli/worktree-checkpoints) |

None is used whole. In what was read, none sends approved files only, holds back excluded ones and scans for keys, all three. CCG was tried twice on Mon 21 Dec and left out: bypass flags by default, hooks and rules in every project.

**Result of S4's real project** (Sun 27 Dec 2026, 12:08 to 15:53, 70 minutes of it without power). A piece of Tollgate where a mistake is costly: who gets in, and where secrets go. Nine faults that its audit had found, eight of them reproduced first. Both halves are in and pushed: `fc99b5a`, `32304ca`.
- **Worked.** Three plans and their judgement in 16 minutes, one yes. Codex wrote 91 tests of requests that meet and Gemini 16 of the dashboard, both from the list alone while Claude built; they were taken over nearly as they came, and Codex's found a fault in Claude's repair before any vote. A sub-agent that knew nothing of the work tried everything out as a user, three times, and found two faults that no test had.
- **The votes** made some fifty points, of which one was wrong. 35 are repaired; what is left is small, rare or was not asked for. The worst one Claude had brought in: a member who keeps calling could not be removed. No test and neither member saw it; the sub-agent that votes in Claude's place did, by trying it on a real server.
- **Did not work.** Neither half ended in agreement after three votes, so Ethan was asked once for each, and let both in. Each round found rarer things, and many of them in what the repair before had brought in. Said were an hour and a half; it was nearly two hours of work.
- **Changed since** in `skill/project.md`: three rounds are kept back where a mistake is costly (two since S6); a repair is walked through by hand before the next vote; new tests go into small files, as a member gets 250,000 characters at most; nothing heavy runs beside the checks; the sub-agent that votes gets a copy, a database and six minutes. Neither member has seen these lines.

## 6. Cut

- **The earlier plans** of Mon 21, Wed 23 and Fri 25 Dec (versions 2 and 3). What still holds is in here.
- **Audits that Ethan carries** from one AI to another, and more than one round of them.
- **Six test votes on Tollgate's finished tasks** before the first real job: M8 does the same with real work.
- **Codex and Gemini writing straight into a project.** They hand in text, and from S5 on Codex a patch; Claude puts it in.
- **Windows,** `discuss` as a command of its own, and runs to compare the models: only if Ethan asks.
- **From the draft of Sat 26 Dec 2026:** the assessment of models as a step of its own, made-up changes of a model, rehearsals of what the tests cover already, a comparison on the front end, a vote on each part, the last check as a third stage. And a mode of its own for handing out tasks: two `ask` calls do it.
- **More than one branch that merges by itself,** an `undo` command, votes in instalments, a longer log format.

## 7. Later

Nothing in here is worked on before Ethan asks for it or a real case brings it up. The open findings on today's version are in `reference.md`.

- S5, Codex at work in a copy of its own (§ 5). The trial of its sandbox stands.
- Windows (`archive/windows.md`).
- A second branch or a second Mac.
- Gemini writing files; a member that goes on with what it knows from the last call (`resume`); agy's quota for Claude and GPT models, not used so far.

## 8. Decisions in force

- **Mon 21 Dec 2026:** direct calls to the two clients and one small helper; no hooks, no service, no database. A project's settings live in `~/.trio`, not in the project. The forerunner, `dual-audit`, stays frozen.
- **Tue 22 Dec:** no wider audits; real use comes first.
- **Wed 23 Dec:** the web, sub-agents, skills and MCP servers open for a task that needs them, never together with project code.
- **Thu 24 Dec:** the size of `trio.py` stays for now (737 lines that are not blank). With S1 and S2 the limit was 1,000; since Sat 26 Dec it is 1,100.
- **Fri 25 Dec:** every step leaves a trace; merging and pushing by agreement; one plan, separate folders, faster work; a look at what exists before each step.
- **Sat 26 Dec:** Tollgate's settings, in `~/.trio/projects/70d1a6ed344a/`. The folders named there take the place of a commit and a file list each time. What Tollgate must and need not withstand was asked of both members first, at Ethan's word.
- **Sat 26 Dec:** Claude does Tollgate's jobs from the session in which Ethan asks for them, Trio's own included. Ethan changes no session for them.
- **Sat 26 Dec 2026.** Keep the Orca ideas within S4. Use the existing clients, worktrees and log. No Orca dependency or separate task manager.
- **Sat 26 Dec 2026.** Claude manages parallel work from the start. Choose assignments afresh for each project under V5. Example roles apply only to the trial.
- **Sat 26 Dec 2026.** Assess models and refresh the evidence in a separate S3.5 after Tollgate and before S4: replaced the same day by the next line.
- **Sat 26 Dec 2026, the merged plan** ("按合并版来"). S3.5 goes into S4, and the S4 to S6 of the draft become S4 and S5. From the second vote on Claude may settle the last no of one member (M3); what is rated high, keys, and the files that say what the AIs or the CI may do stay with Ethan. Codex may write and run tests in a throw-away copy, after a trial of its sandbox; Claude alone changes a project. Codex votes at `medium`, Gemini with `gemini-4-neon-high`. `trio.py` may have 1,100 lines, and the reading of quotas gets a small file of its own.
- **Sat 26 Dec 2026, 15:27.** Codex works at `high` in place of `medium`, and at `ultra` where a call needs it ("默认用high 有需要了再用ultra"). When that is, stands in `skill/SKILL.md`.
- **Sat 26 Dec 2026, 17:48.** Claude may settle medium points also when both members hold some ("可以放行"): from the second vote on, each point with what shows it. What is high, and what was asked for and is not there, stays with Ethan. This widens M3 as decided at 14:55, for one member alone.
- **Sun 27 Dec 2026.** S4's real project is a piece of Tollgate where a mistake is costly, plan first; S5 is shelved ("拿 Tollgate 试 … S5 先搁置"). The reason, measured on Sat 26 Dec: the time goes into waiting for votes and into repairs, not into writing. Four votes took 30 of 88 minutes, and a member needs five minutes for tests that Claude writes in one.
- **Sun 27 Dec 2026, 15:57.** After three votes without agreement Claude finishes a change and no longer asks first ("不用，你来收尾"). Since the next line it is two votes. The reason: both halves of S4's real project ended so, and Ethan let both in as Claude advised. The price: nobody but Claude and the tests sees the last repairs.
- **Sun 27 Dec 2026, about 17:18.** Two rounds, levels and a list, as M3 says now ("按修订版改 / 五处一起改，两轮封顶"). It takes the place of the three votes in the line above, and of "from the second vote on" in the line of Sat 26 Dec, 17:48. Ethan's aim: audits by all three only at a project's start, in research and at the end of a big node; in between different agents work alone and at the same time, and only what is high stops anything. The reasons, measured on 16 votes: 14 ended without agreement; of 36 high and medium points from the second vote on 33 stood within twelve lines of a repair; five votes were a third or a fourth, and one of them found something that counts. Codex and Gemini audited the first version of this plan (both: it reaches the aim in part) and named most of what is in it now. Codex would have kept three rounds.

- **Mon 28 Dec 2026, 13:12.** A first vote holds 150,000 characters at most, and Gemini sees pages and texts alone ("收紧 Trio 规则 / 每块首审最多 15 万字符，Gemini 只看页面和文字"). The reasons, from S6's real project: three of four nodes came within 2 % of the 250,000, so that repairs did not fit; each vote took as long as Gemini did, and it found no high point that others had not. The price: of a program without a page only Codex, Claude and the tests see anything.
- **Tue 29 Dec 2026, 16:27.** Trio is finished before anything new begins in Tollgate ("我们先把trio给完成呗"); its plan for the books waits. Settled by Claude in S8, each to be struck out by a word of Ethan's: calls are said for each milestone, four at most for each member; sub-agents hear of every merge. Not taken: a node of pages that goes in without Gemini's second vote. It would save three to five minutes, but a yes counts for one exact commit (M1), and `land` would need a rule more for it.
- **Tue 29 Dec 2026, 16:54.** Everything goes into `main`, and `main` into a private GitHub repository, so that it does not stand on one Mac alone ("并入并备份 / 并进本机的 main，再建一个 GitHub 私有仓库推上去，以免电脑坏了全没了"). Later pushes wait for a word of Ethan's each. Not in the backup: `.audit/` (the status and older papers) and `~/.trio/` (settings, logs and records of every project).
- **Tue 29 Dec 2026, 17:07.** The seven points of an audit are repaired as S8.1, and no feature comes after it ("你能把这个完成吗", above the audit, whose advice was a small round of repairs and then a freeze). Settled by Claude, to be struck out by a word of Ethan's: a milestone's calls are two votes and a look, one for each piece that the member writes, and for Codex one more where the foundation is, so five there and four as a rule. This takes the place of "four at most" in the line of 16:27.
- **Tue 29 Dec 2026, 17:45 and 18:06.** When a member is at its limit, Claude asks once, and on a yes the others take over its work (M10; "我想现在把codex的活重现分配给claude和gemini 下一次再遇到这种其中有一个到上线了 就可以问一下我 我同意了就开启这个模式"). `trio.py` may have 1,120 lines for it. The price: more slips through until the member has read it, above all without Codex, which was right in 18 of its 19 noes. Gemini's own advice, not to give it the whole program, was not taken: it runs beside a sub-agent that needs six minutes anyway, and so two different models have let in every change.
- **Tue 29 Dec 2026, 18:06.** The session that finished Trio does Trio's work alone; for Tollgate Ethan opens another ("这个session以后只做trio的活 一会整完了 我会开其他的去做tollgate"). For that session it takes the place of the line of Sat 26 Dec on Tollgate's jobs.

Everything before that, with Ethan's words and the options not taken: `archive/plan-2026-12-21.md` § Decisions.
