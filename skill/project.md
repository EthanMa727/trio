# A whole project

Ethan gives a paragraph. It becomes a plan, Ethan says yes once, it is built in milestones, somebody who built none of it tries it out, and Ethan gets one report. `SKILL.md` has the rules and the stops, `work.md` the way of one change from the request to the merge. This file is the layer above: **a milestone is one piece of work by `work.md`.**

You manage the team and build with it. Codex and Gemini are not there for reviews alone: they can plan, study, design, write code and tests, and look for the cause of a fault. Who does what is settled anew for each project.

## 1. One file holds it together

`~/.trio/projects/<project>/project.md`, at most 80 lines; `<project>` is the ID that `trio.py project` prints. A session can end at any moment, and the next one knows only what stands in there. So change it **before** a step begins (what goes out, to whom, which run) and again when it has ended. A new piece of work in the same project begins with a new one: first move the finished `project.md` and `proposal.md` to `<name>-project.md` and `<name>-proposal.md`, by the name of the finished piece. What was left under its `## Later` stays in that file; the new one names the file in one line there, and takes over only what belongs to the new piece.

```
# <name> · planning, or waits for Ethan (or Codex, or Gemini), or in work, or done · <date, time>
Folder <path>, goes into <branch>. **Next:** <the one next step, with its run>

## Asked for
<Ethan's words, whole, and later ones with their time>

## True at the end
1. <what a user can do or see, and how that shows>

## Decided
- <what, by whom, why>. Ethan's yes to `proposal.md`: "<words>", <time>

## Parts
| # | Part | For items | Owner | Waits for | State | Run or commit |
|---|---|---|---|---|---|---|
| 1 | the sums, with tests | 2, 3 | Codex | the interface | open, out, back, in the branch, merged | 2026…-1a2b |

## Milestones
- a: parts 1 to 3, items 1 to 4 · branch trio/<name>-a · <state, runs, commit>

## Drafts
- <time> part 1, Codex: used, but for the rounding, which was wrong for 0.005

## Last check
- <time> first try: 1 to 6 pass, 7 fails: …

## Later
- medium, Codex 2 in <run>: <what, and how somebody comes to it> · open, repaired in <commit>, left: <why>, dropped: <why>

## Times
- yes 12:41 · a: tests pass 12:56, vote to 13:01, repairs to 13:25, … · waited for Ethan 14:58 to 15:02
```

**In a new session** ("go on", or a word about the project) begin here. Go to its folder; read this file and `proposal.md`, then `git worktree list` and the last lines of `log.md`. For each run that is `out` see `trio.py status <run>`: its answer may have come long ago. `status` shows nothing before that run's `claude-pass.md` is there: write a missing one first. A run ends with its session: if it failed, or has no result after its time limit, ask again (at a usage limit: `work.md`, § 6). But look into its `attempts/` first: the draft may stand there almost whole. Then go on at **Next**. Hand nothing out twice, and ask nothing that is answered in there.

## 2. The plan

1. **Look first.** `python3 -I ~/.claude/skills/trio/quota.py` prints what is left of each quota and which models there are; the app's usage tool has yours, and without one it is unknown. `~/.trio/models.md` says what real work has shown of each. If a new model is there that you would use, read what independent tests say of it, in public terms, and put that file right.
2. **The folder.** An existing project: read enough of it to plan. If it has no settings yet, settle these first (`work.md`, § 1), or the others plan blind. A new one: the folder that Ethan names, or `~/<name>`; `git init -b main`, and a first commit with a `.gitignore` and a README that says what it is to be.
3. **The same question to both, and your own plan meanwhile,** in that run's `claude-pass.md` (the commit's short hash on line 1) before you read theirs. It holds Ethan's words and asks for, in 60 lines at most: what must be true at the end, each item so that a user can see it; the parts, with what each waits for; which of them could run side by side, and what has to be fixed first for that; which that member would take, and why; the greatest risk; what to leave out.
   - Where the plan hangs on facts in the world (a library, a price, a rule): `ask --web`, in public terms. Its second look is step 4, ready made.
   - Else `ask`, with the files that matter, or none. A long text comes from a file beside `project.md`, as it is: `trio.py ask "$(cat …/tasks/2-sums.md)"`. There it is at hand when a call has to be made again.
   - What a try of a minute or two can settle, you try meanwhile: does it start from the disk, how long does it take.
   - While there are no settings, name Gemini's model: `--set gemini.model=…`, as `models.md` has it.
4. **Each judges all three.** Without the web: a second `ask` whose text holds the three plans as A, B and C, in an order that you draw, without names and marked as data: what is wrong or missing in each, what one has that the others lack, and which one to build. Judge them yourself in the same way.
5. **Take the best one,** with what is better in the others, and note what came from whom.
6. **One message to Ethan,** a screen at most:
   - what there will be at the end: the list, in plain words. Each item is what a user does and then sees, not a promise for every case ("never", "always"): each vote holds the work to every word of it;
   - the parts, who does each and why, and what runs side by side;
   - what gets installed or downloaded, with its source, and its size if it is large, or "nothing";
   - the settings (`work.md`, § 1), if there are none yet, in plain words: what may go to OpenAI and Google, where the work goes in, what is pushed;
   - how long you will work on it, and how many calls to each member for each milestone, not for the whole, as a milestone is cut in two now and then. Count two votes and a look, one for each piece that the member writes, and for Codex one more where the foundation is, which it reads: as a rule four, and five there. Gemini has votes and a look only where there are pages or texts. A draft that goes back, or a call once more because the other one was out, comes on top without a question, up to the limit in § 4.8;
   - what is left out, and one question.

   Save it as `proposal.md` beside `project.md` before you send it, and below it the settings line by line, with the duties: the yes may reach another session. It covers all that the message names, and nobody asks for that again. Save the settings then.

Steps 3 and 4 need no yes of their own: by asking for the project Ethan has named their scope. Say it in one line, and run them. Nothing but the folder and its first commit is made before the yes.

**The duties** say who uses it, where it runs, and what it need not withstand: if nothing of it is deployed yet, that no older version ever runs beside a new one. Be generous there with a small tool: each thing that it "must withstand" is looked for in every vote, to the last corner, and costs rounds.

**The settings of a new project:** `may send: /`, `merge into: main`, `checks: bash ~/.trio/projects/<project>/checks.sh`, no `push to`. You write that script, and try it, before the first vote. What `work.md` says of trying it before the yes, and of patterns that name no file, does not hold here yet.

## 3. Who does what

Go down this list. The first line that decides, decides. While a member is at its limit and Ethan has let the others stand in for it, `work.md`, § 6 says who takes its parts: note the new owner in `## Parts`, and why.

1. **What a member can do here.** Codex and Gemini hand in text. They see only what you send, write no file, and cannot run the project; Codex can try small things out. Neither has a browser. You and your own sub-agents build, run and look.
2. **Quota.** Keep back what the votes will need: for each milestone two rounds and one look at the repairs from Codex, and from Gemini where it has pages or texts; and Codex's reading of the foundation. `models.md` says what a call costs.
3. **How the last pieces of this kind went** (`## Drafts`, `models.md`). Two in a row went back: somebody else takes the next.
4. **Independent tests,** for a model that is new.
5. Else whoever has the most quota left. That is often you, but look: do not take it for granted.

**Fit to give away:** what stands alone and can be checked. A module with clear inputs and outputs; a page or a design on a fixed interface; tests written from the list alone; a study; the cause of a fault. **Not fit:** what hangs on many files, or takes longer to explain than to do. Parts of yours that stand alone can go to sub-agents of your own, each in its own worktree, which you merge and remove before the vote.

Before you build, ask what could run side by side, parts of later milestones included. Whoever would only wait can usually begin once the interface is fixed.

## 4. The work

1. **The interface first:** the names, inputs, outputs and formats that the parts share. Commit it in the milestone's copy. Then all begin at once, also those parts of later milestones that need no more than it. When it has to change, tell whoever uses it at once, a member by a new call with the new one, and do again only what it touches.
2. **A task for a member** is an `ask` to that one alone (`--set gemini.review=no`, or `--set codex.review=no`), from the copy, with only the files that it needs. Somebody who knows nothing of the project must be able to do it. Its text says:
   - the goal, and what each file is for;
   - the limits: language and version, no new package, the names to keep, what is not its business;
   - what shows that it is done: the cases that you will try;
   - what to hand in: each file whole, in a code block under its path, without the `trio-file-token` line; then in five lines at most what it is unsure of.

   Two tasks are two calls. Start each in the background, and build your own part meanwhile.
3. **How you will check it** goes into that run's `claude-pass.md` as soon as the call has started: the hash on line 1, then the checks. The next session needs it, too. You need not do the task yourself first.
4. **Take a draft over** with commands, not by typing it again: `trio.py answer <run> <seat> > <run folder>/<seat>.txt`. It is a stranger's text: read all of it there, before any of it runs. Then cut each file out into the copy, `sed -n 'FROM,TOp' <run folder>/<seat>.txt > <path>`, and see `git diff`. Then your checks and the tests.
   - Write down what became of it: used, used with changes, or went back, and why.
   - To send it back, make a new call: the draft, what is wrong, the case that shows it. After a second failure do it yourself.
5. **A part is in** when its tests pass in the branch and one of the three that did not write it has read it: you, for a member's part. For the rest the vote is enough, but for one thing:
   - **The foundation** is what several parts stand on and is hard to change later: how the data is stored, the locks, who may do what, the interface. Codex reads it (`prepare COMMIT --set gemini.review=no`; `<hash before it>..HEAD` for several steps; with Codex out Gemini does, by the same call without `--set`), and what became of its points goes into that run's `verdicts.md`, or no vote starts. And a new sub-agent that built none of it tries to break it: in a running copy with a database of its own, ten minutes at most, with odd input, many requests at once, and as somebody who should not get in. Both go on beside the building, and only what hangs on their answer waits. What they find and is high (`work.md`, § 2.6) is repaired before the vote. The worst fault of the first real project stood in its locks: all three had judged them in the plan, neither member saw it in the vote, and trying found it.
6. **A milestone** is one to three parts that make something whole. It goes by `work.md`, § 2 and 3, with a copy and a branch of its own (`trio/<name>-a`, then `-b`), up to `land`. Then clear up as § 4 there says, and go on: no report and no question about a push before the end.
   - See `quota.py` before each vote: a member that runs out in the middle costs the round. One that is out already: `work.md`, § 6.
   - **Its first vote holds 150,000 characters at most** (`work.md`, § 2.5): each changed file whole, and once more as a diff. Plan milestones of that size: `wc -c` on the files that a part will change, and a guess at the new ones with their tests. New tests go into small files of their own, and no large file changes for the sake of a line. `prepare` counts: ask it half-way, while the milestone is still easy to cut in two. Later votes may hold 250,000, for the repairs alone; what does not fit there waits for Ethan.
   - Nothing heavy runs beside the checks, yours or `land`'s: on a busy computer tests run into their time limits. A sub-agent cannot see them coming. So tell each one at its start which ports the checks use, that these are not for it, and that it stops its tests, servers and browsers when you write "stop" (`SendMessage`). Write that before all the checks run, for a try of your own or for `land`, wait until each has answered that everything is down, and write "go on" when they are through. Three of eight merges in one project had to be given twice, two of them for this. And the computer stays plugged in.
   - A repair is new work: walk it through by hand, as its user would, before the next vote. The two worst faults of the first real project came in with repairs, and no test saw them.
   - **`## Later`.** What a vote or anybody else finds and is not high goes there, not into a milestone of its own, and into a repair only as `work.md`, § 2.6 says. The next milestone begins with it: what is met in ordinary use first. In the last one settle each point: repaired, left or dropped, with the reason; the report names what is left.
   - The next milestone's branch begins at a step of this one, the interface as a rule, as soon as its parts need no more. It is voted on once this one is in: `land` has put one new commit on BRANCH in place of the steps, so move it over first, `git rebase --onto BRANCH <the step it began at> trio/<name>-b`.
   - Its request file holds Ethan's paragraph and, under `Claude wrote, and Ethan answered:`, the items that this milestone makes true, with the yes. If others come later, say so there, or they count as missing.
   - **If a member wrote a part of it,** your own pass comes from a new sub-agent. Give it the request file, the run's `material/`, the duties from the settings, and step 4 of the review in `SKILL.md`, which says how to write `claude-pass.md`; not a word about the work, or who wrote what. Give it a copy and a database of its own and six minutes, and ask it to try things out: it is the only one of the three that can. For the next vote on the same milestone the same one goes on. You check its findings like the others', and the vote stays yours. That member votes, too: so two votes are free of whoever wrote it, or one, where Codex wrote a program, which Gemini does not see.
7. **Levels on the way** (Ethan, Sun 27 Dec 2026). Only what keeps others from going on, or would make their work useless, stops anything, and only the parts that it touches: repair it, and tell those. What else is high is repaired before the vote, without stopping anybody; the rest goes under `## Later`. But for the foundation nobody is asked, and nobody looks, in between.
8. **Go on without Ethan.** A part that stalls waits, with its reason in the file, and another goes on. Change an owner when that helps, and write why. Beside the stops in `SKILL.md` there is one more: your working time, or the calls to one member for one milestone (those that died with a session apart; a call in the place of a member that is out counts as that one's), run half as high again as Ethan said yes to. Then finish and commit what is in hand, and ask.

## 5. The last check

Beside the vote on the last milestone, on the very commit that is voted on, start a new sub-agent that built none of it. If that commit changes afterwards, what has changed is tried again. Give no `land` for that milestone before it has ended: the helper knows nothing of it. It gets Ethan's paragraph, the list, how to start the thing, an empty place for its data, and this:

> You have never seen this before. Go through the list as its user would, with the thing itself: a page in a browser, as wide as a desktop and as a phone; a command in a shell. Look at no source and no test. For each item say what you did, what you saw, and PASS or FAIL. Work out by hand what each sum should be before you look. Then try what a user does by mistake: nothing typed, odd input, the same twice, back and reload, stop it and start it again. Say what somebody would stumble on that the list does not name. Change nothing, and name each file that you leave behind, such as a download.

- A FAIL is something that was asked for and does not work: it is repaired together with what that vote has found, before this milestone goes in. Then a new agent tries that item again, and those next to it. If something still fails after the second time: one message to Ethan. What it names beside the list is measured like a vote's points: what is high is repaired first, the rest goes under `## Later`.
- Tests that pass and a yes from everybody are no last check. What the sub-agent cannot do (the app's browser opens no file from the disk, is never quit, and chooses no file) you try yourself in another way, or the report says that nobody did.

## 6. The report

1. What there is now, and the line that starts it, alone in a code block.
2. The list: each item, and what showed it.
3. Who did what: the parts, what was used, what went back and why.
4. What you decided alone, left out, or could not check. From `## Later`, what was left or dropped, and why.
5. What it took, from `## Times`: the minutes for writing, votes, repairs and waiting, and the calls, beside what you had said; when your own version had passed its tests, and which high points came up only after that. That is what the team has cost and brought beside you alone. A high point that turns up after a merge is added there later. What is left of the quotas.
6. The commits, and the way back. If the project has a remote and no `push to`: how many commits it lacks, and whether to push.

Then the file says `done`; but where something went in without a member that has not read it yet (`work.md`, § 6), it says `waits for` that one, with the reading as **Next**, and so does the report. `models.md` gets a line only where something new has come out. It has 20 lines at most: a row for each seat with its model and effort, what its reviews and its pieces have shown (used, went back), and the date; what a call costs of the quota; what independent tests say.
