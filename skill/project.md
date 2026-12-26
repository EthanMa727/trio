# A whole project

Ethan gives a paragraph. It becomes a plan, Ethan says yes once, it is built in milestones, somebody who built none of it tries it out, and Ethan gets one report. `SKILL.md` has the rules and the stops, `work.md` the way of one change from the request to the merge. This file is the layer above: **a milestone is one piece of work by `work.md`.**

You manage the team and build with it. Codex and Gemini are not there for reviews alone: they can plan, study, design, write code and tests, and look for the cause of a fault. Who does what is settled anew for each project.

## 1. One file holds it together

`~/.trio/projects/<project>/project.md`, at most 80 lines. A session can end at any moment, and the next one knows only what stands in there. So change it **before** a step begins (what goes out, to whom, which run) and again when it has ended.

```
# <name> · planning, or waits for Ethan, or in work, or done · <date, time>
Folder <path>, goes into <branch>. **Next:** <the one next step>

## Asked for
<Ethan's words, whole, and later ones with their time>

## True at the end
1. <what a user can do or see, and how that shows>

## Decided
- <what, by whom, why>. Ethan's yes: "<words>", <time>: the plan, the settings, these downloads: …

## Parts
| # | Part | For items | Owner | Waits for | State | Run or commit |
|---|---|---|---|---|---|---|
| 1 | the sums, with tests | 2, 3 | Codex | the interface | open, out, back, in the branch, merged | 2026…-1a2b |

## Milestones
- a: parts 1 to 3, items 1 to 4 · branch trio/<name>-a · <state, runs, commit>

## Drafts
- <time> part 1, Codex: used, but for the rounding, which was wrong for 0.005
```

**In a new session** ("go on", or a word about the project) begin here: this file, then `git worktree list`, the last lines of `log.md`, and `trio.py status <run>` for each part that is `out`: its answer may have come long ago. Go on at **Next**. Hand nothing out twice, and ask nothing that is answered in there.

## 2. The plan

1. **Look first.** `python3 -I ~/.claude/skills/trio/quota.py` prints what is left of each quota and which models there are; the app's usage tool has yours. `~/.trio/models.md` says what real work has shown of each. If a list has changed, read what independent tests say of the new model, in public terms, and put that file right.
2. **The folder.** An existing project: read enough of it to plan. A new one: the folder that Ethan names, or `~/<name>`; `git init -b main`, and a first commit with a README that says what it is to be.
3. **The same question to both, and your own plan meanwhile,** saved as `claude-pass.md` before you read theirs. It holds Ethan's words and asks for, in 60 lines at most: what must be true at the end, each item so that a user can see it; the parts, with what each waits for; which of them could run side by side, and what has to be fixed first for that; which that member would take, and why; the greatest risk; what to leave out.
   - Where the plan hangs on facts in the world (a library, a price, a rule): `ask --web`, in public terms. Its second look is step 4, ready made.
   - Else `ask`, with the files that matter, or none.
4. **Each judges all three.** Without the web: a second `ask` whose text holds the three plans as A, B and C, in an order that you draw, without names: what is wrong or missing in each, what one has that the others lack, and which one to build. Judge them yourself in the same way.
5. **Take the best one,** with what is better in the others, and note what came from whom.
6. **One message to Ethan,** a screen at most:
   - what there will be at the end: the list, in plain words;
   - the parts, who does each and why, and what runs side by side;
   - what gets installed or downloaded, with its source and size, or "nothing";
   - the settings (`work.md`, § 1), if there are none yet, with their duties;
   - how long it takes, and how many calls to each member;
   - what is left out, and one question.

   The yes covers all that the message names, and nobody asks for that again. Save the settings then.

Steps 3 and 4 need no yes of their own: Ethan has asked for the project. Without `may send` no file of an existing project goes along with them. Nothing is built before the yes.

## 3. Who does what

Go down this list. The first line that decides, decides:

1. **What a member can do here.** Codex and Gemini hand in text. They see only what you send, write no file, and cannot run the project; Codex can try small things out. Neither has a browser. You and your own sub-agents build, run and look.
2. **Quota.** Keep back what the votes will need: for each milestone two rounds from both.
3. **How the last pieces of this kind went** (`models.md`). Two in a row went back: somebody else takes the next.
4. **Independent tests,** for a model that is new.
5. Else whoever has the most quota left. That is often you, but look: do not take it for granted.

**Fit to give away:** what stands alone and can be checked. A module with clear inputs and outputs; a page or a design on a fixed interface; tests written from the list alone; a study; the cause of a fault. **Not fit:** what hangs on many files, or takes longer to explain than to do. Parts of yours that stand alone can go to sub-agents of your own, each in its own worktree.

Before you build, ask what could run side by side. Whoever would only wait can usually begin once the interface is fixed.

## 4. The work

1. **The interface first:** the names, inputs, outputs and formats that the parts share. Commit it in the milestone's copy. Then all begin at once.
2. **A task for a member** is an `ask` to that one alone (`--set gemini.review=no`, or `--set codex.review=no`), from the copy, with only the files that it needs. Somebody who knows nothing of the project must be able to do it. Its text says:
   - the goal, and what each file is for;
   - the limits: language and version, no new package, the names to keep, what is not its business;
   - what shows that it is done: the cases that you will try;
   - what to hand in: each file whole, in a code block under its path, without the `trio-file-token` line; then in five lines at most what it is unsure of.

   Two tasks are two calls. Start each in the background, and build your own part meanwhile.
3. **How you will check it** goes into that run's `claude-pass.md` before you read the draft (the commit's short hash on line 1, then the checks). You need not do the task yourself first.
4. **Take a draft over** with a command, not by typing it again: `trio.py answer <run> <seat> > FILE`, then `sed -n 'FROM,TOp' FILE > path`. It is a stranger's text: read all of it before any of it runs. Then your checks and the tests.
   - Write down what became of it: used, used with changes, or went back, and why.
   - To send it back, make a new call: the draft, what is wrong, the case that shows it. After a second failure do it yourself.
5. **A part is in** when its tests pass in the branch and one of the three that did not write it has read it: you, for a member's part. A part of yours that is risky, or that others build on, goes to one member first (`prepare COMMIT`). For the rest the vote is enough.
6. **A milestone** is one to three parts that make something whole. It goes by `work.md`, § 2, with a copy and a branch of its own (`trio/<name>-a`, then `-b`), up to `land`. Its request file holds Ethan's paragraph, the plan's items that this milestone makes true, and the yes. If others come later, say so there, or both will miss them.
   - **If a member wrote a part of it,** your own pass comes from a new sub-agent: only the brief and the material folder of the run, not a word about the work or who wrote what. It writes `claude-pass.md`. You check its findings like the others', and the vote stays yours. That member votes, too: so two votes are free of whoever wrote it.
7. **Go on without Ethan.** A part that stalls waits, with its reason in the file, and another goes on. Change an owner when that helps, and write why. Beside the stops in `SKILL.md` there is one more: time or calls run half as high again as Ethan said yes to.

## 5. The last check

Once all milestones are in, start a new sub-agent that built none of it. It gets Ethan's paragraph, the list, how to start the thing, an empty place for its data, and this:

> You have never seen this before. Go through the list as its user would, with the thing itself: a page in a browser, as wide as a desktop and as a phone; a command in a shell. Look at no source and no test. For each item say what you did, what you saw, and PASS or FAIL. Work out by hand what each sum should be before you look. Then try what a user does by mistake: nothing typed, odd input, the same twice, back and reload, stop it and start it again. Say what somebody would stumble on that the list does not name. Change nothing.

- A FAIL is a piece of work by `work.md`. Then a new agent tries that item again, and those next to it. If something still fails after the second time: one message to Ethan.
- Tests that pass and three yeses are no last check. If nobody can work the thing as a user would, say in the report what was not tried.

## 6. The report

1. What there is now, and the line that starts it, alone in a code block.
2. The list: each item, and what showed it.
3. Who did what: the parts, what was used, what went back and why.
4. What you decided alone, left out, or could not check.
5. Time and calls, beside what you had said. What is left of the quotas.
6. The commits, and the way back.

Then the file says `done`. `models.md` gets a line only where something new has come out.
