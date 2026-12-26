# Trio · vision and plan

The only plan: what Trio is for, how Claude works on it, and the next steps in their order. What is not in here is not done. Ethan asked for it on Fri 25 Dec 2026: one clear plan, the wrong turns cut, faster work, and a plan that is also the rule for each next step.

**State:** S1 and S2 are done (Fri 25 Dec 2026). S3 is in work: Tollgate's settings are in since Sat 26 Dec 2026; its first job is in and pushed, and later ones are pushed without a question. The second job is next. Codex and Gemini have looked at this plan (`86e8e2e`): five points each, none in the way, none against a wish of Ethan's; what was right is in here.

## 1. Vision

- **V1 · One lead.** Ethan states a need. Claude leads the work and has Codex and Gemini do their share. Ethan carries no papers between them and opens no sessions for tests.
- **V2 · Two kinds of work.** A single job, such as a study, a question or a review; or a whole project. Ethan types `/trio` once in a session, and plain words do from there.
- **V3 · Research.** All three search, each alone: on the web, in depth where the question needs it, with the skills and servers (MCP) that Ethan names. Ethan gets what they agree on and where they differ. Then each reads the other two and says what is wrong or better there. Ethan talks it over with them, or sends them for another round. What comes of it can become a project.
- **V4 · A project.** All three look for material and write a plan, each alone. They read each other's plans and argue them out, and Claude takes the best one, with what is better in the others. Ethan says yes once. Then it is built part by part, each part reviewed and repaired, until it is done or a real problem stops it.
- **V5 · Shared by strength and quota.** Claude leads, writes the code and checks every claim. Codex and Gemini research and review. The front end goes to them where a trial shows that it saves work. Ethan can set each one's duties beforehand, and change them with a sentence at any time. Within them Claude decides who does what and with which material, by speed and by what is left of each quota.
- **V6 · Merged and pushed without a question** when all three agree. Ethan hears of it only when they do not.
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
| Claude shares out tasks and material | V5 | Within one change |
| It repairs by itself and goes on to the end, or to a real problem | V4, V8 | Within one change: three real ones in Tollgate, two made-up ones to the merge |
| Web search, deep research, skills and MCP where a task needs them | V3 | Works on made-up material; one question for the web in a real task. Gemini only searches: pages, sub-agents and servers are for Codex and Claude |
| All three look for material and plan, "再探讨和分析 找到最优解" | V4 | Tried once by hand: S4 |
| Work shared by speed and quota: research and reviews only, or the front end too | V5 | By hand: S4 |
| A single job: each alone, what is the same and what differs, then each judges the others | V3 | Works, from any folder (S1) |
| A talk with the three, a second round, then a plan, then it is built | V3, V4 | The talk and the further round: in the flow since S1, not used yet; the plan and the build: S4 |
| "每一步要留痕", "之后有问题可以回溯" | V7 | Works (S2), seen on a made-up project |
| "不要过度打扰我" | V8 | One yes to a project's settings, then one report for each change (S2) |
| Merged and pushed when all three agree, a word only when they do not | V6, M1 to M8 | Works on a made-up project with the real clients and a remote on this Mac (S2). Tollgate: S3 |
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

- **M1 · What a yes is.** Codex, Gemini and Claude have each seen the whole change and Ethan's request word for word, and each says yes. A member that is out, at its limit for instance, is not a yes: that merge waits, and other parts go on. A yes counts for one exact commit on the branch as it then stood: when either moves, the tests run again and all three vote again. A change that they did not see whole, because a file was held back or left out, waits for Ethan.
- **M2 · The project's own tests** pass on exactly what goes in.
- **M3 · After a no** Claude repairs the point, or shows by a test that it is wrong, and all three vote again. Nobody is asked again without a new change or new evidence. After three rounds with a no, Ethan gets one message: who said what, Claude's view, one question.
- **M4 · Ethan is asked first, even when all agree,** about the files that say what the AIs or the CI may do, such as `CLAUDE.md` and `.github/`.
- **M5 · A branch that changes something live** stays with Ethan. In Tollgate that is `main`.
- **M6 · The remote first.** If it refuses, nothing is merged here either. Nothing is ever forced.
- **M7 · The way back** is a small change like any other, with the same vote; Ethan's word alone is enough, too.
- **M8 · The first real job stays on this Mac.** Ethan reads its report and says "push". From the next one on it goes by itself.

M4, M5 and M8 are Claude's additions to Ethan's words. Each can be struck out.

## 5. Steps

Times are Claude's own work, estimated from the last repair round (about one and a half hours).

| | What | Time, cap | Done when |
|---|---|---|---|
| **S0** | One plan; the three projects in their own folders | done | Fri 25 Dec 2026 |
| **S1 Research** (done) | Ask from any folder. Three answers, each alone; each then reads the other two, once and without names; one report, where the page decides and not the count; a talk; a further round. No record is deleted after 14 days any more, those of reviews included. A skill from another project never goes into a call with the web | 1 h, cap 2 h | Fri 25 Dec 2026: a real question of Ethan's has gone through both rounds and come back as one report |
| **S2 Small requests** (done) | Plain words such as "fix this": built in a copy of its own, which keeps the project's team and its `never send`; reviewed, repaired, voted on, merged, pushed, one report. The trace. The page of `/trio run` goes; a project's settings name once what may be sent. Settled first (R9): an own merge, or GitHub's pull request with required checks and auto-merge if that costs nothing | 2 to 3 h, cap 3 h | Fri 25 Dec 2026: on a made-up project one request has ended merged and pushed without a question, and one on which the three differed in one message |
| **S3 Tollgate** | One message with the settings, the script for its tests and the number of commits that already wait on the branch, since the first push takes them along; Ethan says yes and names the first job. Only `feature/console` | 1 h, cap 1 h, then the job | The second job went in and out without a word from Ethan |
| **S4 A whole project** | Three plans, one chosen; the list of what must be true at the end, written before the parts; one yes; parts, each naming its items on the list; at the end an agent that built none of it uses the result as a user would; the work shared by quota. One part of the front end is written by a member and by Claude, and measured | 2 to 3 h, cap 3 h, then the project | A made-up project in three parts is finished from one paragraph; then a real one that Ethan names |

- **What Ethan does:** says yes to this plan; at S3 says yes to Tollgate's settings, names the first job and says "push"; at S4 names the project and says yes to its plan.
- **What goes to Codex and Gemini:** Trio's own code once for each step (R4). From S3 on, the folders of a project that Ethan has named once for it.
- **Rules that change with a step:** S1, in research and planning the members see each other's answers once, after all have answered, and never in a review or a vote. Claude's answer goes out with them, so it is written in public terms and scanned; answers to a question with project files never go into a call with the web. S2, `/trio` is typed once in a session, and § 4 takes the place of "never merge, never push". S3, the folders that Ethan names once for a project take the place of a commit and a file list each time (`CLAUDE.md`), and Tollgate's own rule "no pushes for now" ends for `feature/console` only, and that is written in a Tollgate session.
- **When a quota runs out:** (what is left can be read beforehand: `agy usage`, and Codex's own account call) other parts go on, and a merge waits for the member. The app carries the work over Claude's own five-hour limit if "Auto-continue" is ticked. A weekly limit means waiting.
- **For S3** the order is worked out: version 3, § 7, A2, in `.audit/archive/3-new-plan/`, less its test votes (§ 6). Where it differs from this plan, this plan counts.

**Result of S1** (Fri 25 Dec 2026). `ask --web` in any folder, `ask --after` for the second look, the flow in `skill/SKILL.md` § Research. The first real question, how to earn with short dramas in Australia, went through both looks with both members (358 s and 316 s) and came back as one report. All three changed something on evidence from a page. Opening the pages settled two points that a count would have got wrong: the job board on which both members rested their first choice had no open job that day, and Meta's own page is stricter than both had said.

**Result of S2** (Fri 25 Dec 2026, about 45 minutes). The flow is in `skill/work.md`; `trio.py land` counts the votes, runs the project's checks on the very commit that goes in, pushes it and merges it; `log.md`, the `Record:` line and `refs/trio/` are the trace. Trio merges by itself: GitHub's auto-merge knows nothing of the three votes, and costs money for a private repository. Tried with the real clients on a made-up project, with a remote on this Mac: one request was in and pushed after three and a half minutes without a question; "take it back" undid it the same way, in two; one that clashed with a duty of Gemini's ended in one message after two votes, and went in at the word of whoever played the owner. Both members looked at the change once: 16 points, all true, all repaired. They have not seen the repaired version. Not tried: a real project, a push to GitHub, and in the app the move into the copy (`EnterWorktree`).

**Taken over from others** (R9). Ideas so far, no text or code. The whole comparison: `.audit/archive/3-new-plan/market-2026-12-25.md`.

| Step | From | What |
|---|---|---|
| S1 | [Model Crosscheck](https://github.com/SameerKhan/model-crosscheck), `tri-research` and `tri-decide` (MIT) | Every fact with its source, its date and the page's own words. Where answers differ, the page is opened again and decides. In the second look Codex opens the sources again and Gemini looks for what contradicts them |
| S1 | Crosscheck; [agent-council](https://github.com/yogirk/agent-council) and [council-skill](https://github.com/tsenart/council-skill) (both MIT) | Names are hidden in the second look. Who changes their mind says what changed and on which evidence. The report keeps the first answers and the minority's view |
| S2 | GitHub; the merge queue of [Gas Town](https://github.com/gastownhall/gastown) (MIT) | The checks run on exactly what goes in (M2). GitHub's way needs GitHub Pro for a private repository |
| S2 | [Entire](https://github.com/entireio/cli) (MIT) | One line in the commit message, `Record: <number>`. It outlives a rebase, and it names no AI |
| S4 | [Factory's Missions](https://factory.ai/news/missions-architecture) | The list before the parts; the check as a user. In its own example four of six milestones passed only in round 4: S4 counts whether three rounds (M3) are enough |
| S4 | [ralphex](https://github.com/umputun/ralphex) (MIT); [CCG](https://github.com/fengshao1227/ccg-workflow) (MIT) | Rounds that bring no change end the loop. CCG's split between front end and back end, to compare |

None is used whole. In what was read, none sends approved files only, holds back excluded ones and scans for keys, all three. CCG was tried twice on Mon 21 Dec and left out: bypass flags by default, hooks and rules in every project.

## 6. Cut

- **The earlier plans** of Mon 21, Wed 23 and Fri 25 Dec (versions 2 and 3). What still holds is in here.
- **Audits that Ethan carries** from one AI to another, and more than one round of them.
- **Six test votes on Tollgate's finished tasks** before the first real job: M8 does the same with real work.
- **Codex and Gemini writing straight into a project.** They hand in text, and Claude puts it in (S4).
- **Windows,** `discuss` as a command of its own, and runs to compare the models: only if Ethan asks.
- **More than one branch that merges by itself,** an `undo` command, votes in instalments, a longer log format.

## 7. Later

Nothing in here is worked on before Ethan asks for it or a real case brings it up. The open findings on today's version are in `reference.md`.

- Windows (`archive/windows.md`).
- A second branch or a second Mac.

## 8. Decisions in force

- **Mon 21 Dec 2026:** direct calls to the two clients and one small helper; no hooks, no service, no database. A project's settings live in `~/.trio`, not in the project. The forerunner, `dual-audit`, stays frozen.
- **Tue 22 Dec:** no wider audits; real use comes first.
- **Wed 23 Dec:** the web, sub-agents, skills and MCP servers open for a task that needs them, never together with project code.
- **Thu 24 Dec:** the size of `trio.py` stays for now (737 lines that are not blank). With S1 and S2 the limit is 1,000.
- **Fri 25 Dec:** every step leaves a trace; merging and pushing by agreement; one plan, separate folders, faster work; a look at what exists before each step.
- **Sat 26 Dec:** Tollgate's settings, in `~/.trio/projects/70d1a6ed344a/`. The folders named there take the place of a commit and a file list each time. What Tollgate must and need not withstand was asked of both members first, at Ethan's word.
- **Sat 26 Dec:** Claude does Tollgate's jobs from the session in which Ethan asks for them, Trio's own included. Ethan changes no session for them.

Everything before that, with Ethan's words and the options not taken: `archive/plan-2026-12-21.md` § Decisions.
