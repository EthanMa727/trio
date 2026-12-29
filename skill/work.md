# From a request to the merge

`SKILL.md` has the rules and the stops. This file has the settings, the work, the vote, the merge and the report. The commands are `trio.py`'s.

## 1. The settings, once for a project

`trio.py project` prints them. If it says `merge into: nothing`, read the project's own rules and enough of the code, draft the lines, and end the turn with them and one question. If the request clashes with a duty or a rule that Ethan set earlier, ask that in the same message. Until Ethan's yes build nothing and send nothing (a new project: `project.md`, § 2).

```
may send: backend/, frontend/, docs/
never send: private/
no secret in: .env.example, backend/tests/conftest.py
merge into: develop
checks: bash scripts/check.sh
ask first: scripts/check.sh
push to: origin, https://github.com/OWNER/REPO.git
```

- **`may send`**: folders and files, from the project's root; `/` is all of it. What it does not name is held back, and then the change waits for Ethan.
- **`no secret in`**: exact files that only look secret, such as tests with made-up passwords. A key in a known form is still held back.
- **`merge into`**: one branch whose push changes nothing live, no site and no database. A live branch stays with Ethan.
- **`checks`**: one command that covers what the project's CI covers, and what its own rules ask for before a push, on a database of its own. A script that you write for it goes beside the profile, as `~/.trio/projects/<project>/checks.sh`: there no change can loosen what it has to pass. Join with `&&` or with `;`, not both. It must leave nothing behind that Git does not ignore (for Python, `-B`), or `land` says that it changed what it checked. Try it once before you show it, in a throw-away copy: `git worktree add --detach FOLDER`, then `git worktree remove FOLDER`.
- **`ask first`**: whatever else says what the AIs or the CI may do, the script of the checks included. `.github/`, `.claude/`, `CLAUDE.md`, `AGENTS.md` and their like are always for Ethan first.
- **`push to`**: the remote's name and its address, as `git remote get-url --push NAME` prints it, without a password. **Leave it out at first:** in a real project the first piece of work goes in on this Mac only. When Ethan has read its report and says "push", push the branch by its name once, never with force, and add the line. From then on `land` pushes.
- **`calls a day: 60`** is the limit for each member without a line. It stops a loop.
- **The duties** under `## Codex` and `## Gemini` begin with who uses the project, where, and what it need not withstand. Without these words both vote no on finished work, over cases that nobody meets. Where the project does not say, guess, and tell Ethan that it is a guess. Neither has `review: no`: a merge needs Codex's yes, and Gemini's where a page or a text has changed (`gemini.sees`, in `SKILL.md`). For a member at its limit there is `without`, and nothing else (§ 6).

A pattern that names no file is a slip: count with `git ls-files` before you ask, and with `trio.py project` once the lines are saved.

## 2. The work

1. **The words.** Pick a short name. Write what Ethan asked for into `~/.trio/projects/<project>/requests/trio/<name>.md`, word for word, and nothing of yours (one exception: a change cut for its size, step 5). The members get it with the vote, and judge the change by it.
   - Ethan's later words on this work go below, with the time. Words that only let a change in as it is do not: they go with `--ethan` (§ 3), as another request needs another vote.
   - Between two votes leave the file as it is, unless Ethan says something new: two votes count only on the same words (§ 3). What else the members should know goes into the change, as a comment or a line in its docs.
   - Where they answer something that you wrote ("yes, the second one"), add the sentences that they answer, under the line `Claude wrote, and Ethan answered:`. So write such a sentence as a need in use, without a number from the code: the members hold the change to every word of it.
   - `[secret]` stands in for a secret. What Ethan did not ask for, such as the repair of a merge of yours, begins with `Not asked for by Ethan:` and the reason.
2. **More than one change?** If they belong together, it is a project: `project.md`. If the need takes several that each stand alone, end the turn with the list, each item as the text that it will be judged by, and one question. After Ethan's yes each is a piece of work of its own. Its file holds that item and the yes, not the whole need, or the rest would count as missing.
3. **A copy of its own:** `git worktree add -b trio/<name> ~/.trio/work/<project>/<name> BRANCH`, with the branch under `merge into`. Work, test and run `trio.py` in there: `EnterWorktree` with its `path` makes it the session's folder, and `ExitWorktree` with `keep` goes back; without them begin each command with `cd`. Ethan's folder stays as it is until the merge. Install what the checks need from the project's lock files.
4. **Build** it with its tests, one commit for each step; no commit names an AI. A branch that is written already comes in with `git merge` in the copy. Only a step that others build on and that is hard to change later, such as how the data is stored, goes to Codex before the vote (`prepare COMMIT --set gemini.review=no`), beside the work; what became of the findings goes into that run's `verdicts.md`, or the vote does not start. All else waits for the vote.
5. **The vote.** Run the project's checks, then `trio.py prepare BRANCH..HEAD`, with the branch by its name. It must print `for a vote on merging it into BRANCH`.
   - **A first vote holds 150,000 characters at most** (Ethan, Mon 28 Dec 2026): each changed file whole (of an older one with more than 90,000 only what changed), the diff and the brief. Later ones may hold 250,000, so that the repairs fit. `prepare` counts, and refuses more. Then cut the change into two that each work alone, without a question. Each half has a branch and a request file of its own, with Ethan's words whole and one line of yours below them: `Claude: this is one half. The other, which comes next, holds …`, and in the second `…, which is in as <commit>, held …`. Without it the rest counts as missing. What cannot be cut, or is over 250,000 later, is Ethan's: one message, and on the yes `--max-chars N`; `land` takes the same words with `--ethan`.
   - **Gemini votes on the pages and the texts,** and gets only these, with the names of the other files (while Codex is out, all of it: § 6). Where there are none it is not asked, and Codex's yes and yours are enough. `prepare` prints who gets what.
   - Before you start it, read `material/change.diff`, and look through `material/files/` for a credential that the scan missed: all of it goes out. A file that was held back makes the change wait for Ethan.
   - `run` it in the background and write your own pass meanwhile (`SKILL.md`, review, steps 3 to 6).
6. **Your verdicts,** in `verdicts.md` in the run folder: each finding, yours too, with who found it, whether it is true and on which evidence, and what became of it. The last line is your own vote, and nothing else stands on it: `MERGE: yes` or `MERGE: no`. You wrote the change, so be the hardest of the three.
   - If all that is left is a member's point that only Ethan can lift, vote on the rest. Repair first what can be repaired, so that Ethan's word lets in the last commit.
   - **What stands against a change,** whoever finds it, you too, and nothing else does:
     - something that was asked for is not there, or does not do in ordinary use what was asked for;
     - it brings in a fault, or was meant to end one and does not, that somebody meets in ordinary use or can bring about on purpose, *and* that does real harm: data lost or garbled, money wrong, a secret or somebody's data shown, somebody does what they may not, something that worked stops.

     That is high. Everything else is medium or low: it holds nothing up, and it is not repaired at once, as each repair gives the next vote something new to find. It goes on the list: `## Later` in a project's `project.md`, or for a single change under 3 in the report; an older fault, too, and one that does such harm comes first there. One exception: where a high point has to be repaired between the first and the second vote, take along what somebody meets in ordinary use and a few lines settle.
7. **In it goes:** `trio.py land <run> --message '…'`, in the background, as the checks run inside it. The message says what changed and why, in plain words, and names no AI; the helper adds the `Record:` line. `land` counts the votes, sees that nothing has moved, runs the checks on the very commit that goes in, pushes it, and then moves the branch here. Nothing else merges or pushes.

## 3. When it does not go in

`land` names every point that stands against it.

| It says | Do |
|---|---|
| `a no from …`, or `no yes from …` beside a finding that is rated high or not at all, or beside `MISSING:` and what is not there | **The point is right:** repair it, with a test that fails without the repair, commit, and vote again on the whole change. Take the smallest repair: one that puts something new in the place of what stood there brings its own faults into the next vote. **It is wrong, or a matter of choice:** show it in the change, by a test or by a line in the project's own files, and vote again. **It cannot be shown that way:** one message to Ethan |
| `no yes from …`, and the member failed, ran out of time, gave an answer with nothing in it, read only a part, or says yes but not plainly (a comment behind it, no line `MISSING:` at all) | Look at `status` for the reason, write it into that run's `verdicts.md` without a vote of yours, and prepare once more. But if either member has rated a point high or not at all, or has named something as missing, go by the row above first: asking again takes nothing back. At a usage limit do not ask again: go by § 6. After a second failure in a row of another kind this merge waits, and other work goes on |
| `…, which Claude may settle`: you say yes, and whoever is against it, one or both, misses nothing that was asked for and rates nothing high (after the second vote high points count, too: below) | Settle it. Write `evidence.md` in the run folder, a line for each medium point: that it is wrong, that nobody meets it, or why it is not high and that it is on the list, such as `Codex 2: on the list, nobody is that fast, 5 ms measured: test/page.test.js`. Each names what shows it, or the file that it is about: a test or another file of the project by its path from the root, or an `evidence-….txt` beside it with the command and its output. Then `trio.py land <run> --message '…' --claude ID`, once for each of the two that is against it. A true medium point is neither repaired for this nor taken to Ethan; one that turns out to be high is repaired after all. What was asked for and is not there is never yours to settle |
| `has said no to exactly this before`, or `…, beside what it said in RUN` | Do not ask again in the hope of a yes, or of fewer points: the earlier answer counts, with the points that it had. They are repaired, in a new commit; or, where `land` says that you may settle it, answered in `evidence.md` by their numbers in that earlier answer. Where the last vote has points of that member, too, these keep the plain numbers, and each high one of an earlier answer gets a line with the last four signs of that RUN in it, such as `Codex 2 in 0007: …` |
| `Codex is out, and held to what it said in RUN` | § 6: a line for each high point that it has given in this work, in the same way: the plain numbers for the RUN named first, `Codex 2 in 0007: …` for the others, and number 0 for what it missed or did not number |
| `Two votes have ended without agreement: there is no third, Claude finishes it` | You finish it, as below |
| `what has changed since the last vote needs one look` | The look below is still to come; or a member that was asked gave no whole answer, with a rating for each point; or you have changed something after a look that rated nothing high: then once more. With a member at its limit: § 6 |
| `exactly this had a no before the last vote` | You have gone back to a version that a member was against. It takes a new commit that repairs its point, or Ethan |
| `Nobody was asked about this, and Claude may not finish it` | BRANCH, Ethan's words or the settings have changed since the last vote, or a member that was asked gave no whole answer in it: `run` this one after all |
| `Two votes have ended without agreement: what was missing …` | Build what was asked for and is missing, and have it voted on once more. What cannot be built is Ethan's, and so is all that is neither yours nor missing: one message |
| `for Ethan first`, `not shown to them` | One message to Ethan. What is right and small is repaired first, so that the word lets in the better version |
| `the project's checks fail` | The output is in `checks.txt` in the run folder. Repair, and vote again. If they fail without your change too, that is a piece of work of its own, or Ethan's |
| `this folder is not a clean copy of …`, or `the checks changed what they checked` | See `git status` there. Commit what belongs to the change and vote again; take away what a try or the checks left, and give the same `land` again. If the checks leave it each time, the line in the settings needs a change, with Ethan's yes, and then a new vote |
| `has moved since` | Merge BRANCH into yours, run the checks, and vote again: `prepare BRANCH..HEAD` |
| `… has commits on BRANCH that are not in this change` | `git fetch`, merge `origin/BRANCH` into yours, run the checks, and vote again **from the remote's branch**: `prepare origin/BRANCH..HEAD`. From the old one here, other people's commits would count as yours |
| `BRANCH has some of its own too` | Here and the remote have each gone their own way. One message to Ethan: BRANCH here first has to take in the remote's commits |
| `unfinished work of Ethan's` | Tell Ethan in one line which file. The same `land` goes on afterwards |
| `… is not on BRANCH here`: the remote refused, or is out of reach | Nothing went in, here either. The same `land` later. Never force, and never push by hand |
| `… is at origin, but not on BRANCH here` | It is pushed. See what holds Ethan's folder, and give the same `land` again: it finishes with the same commit |

**After the second vote you finish it** (Ethan, Sun 27 Dec 2026): two votes means two versions of the work, each seen by everybody who had something to see in it. This goes before each row above that says "vote again", unless BRANCH has moved. Go through every point of that vote that stands against the change:
- **Rated high:** repair it, with a test that fails without the repair. It may stay only if it has nothing to do with what was asked for *and* is no worse than before the change: try the same on the old version and on the new, and put both outputs into an `evidence-1.txt`.
- **Rated medium by a member that says no:** a line in `evidence.md`, as in the table. It is not repaired now.
- **A high point that you can neither repair nor show to be no worse:** one message to Ethan after all.
- **Something that was asked for is missing** (`MISSING: …`), whoever saw it: build it, and have it voted on once more, as somebody has to see that it is there. If it was you, your `verdicts.md` says so by the same line as theirs, `MISSING: …`. What cannot be built is Ethan's.

Take the smallest repairs, put nothing else in, and walk them through by hand. With none, stay with the run of the second vote, where your own vote has to be a yes now, and go on at 3. Else:
1. **One look** at what has changed since that vote, and at nothing else: commit, `prepare <commit of that vote>..HEAD`, `run`. Codex looks, and Gemini where a page or a text is in it. It is no vote, and it comes once: what it rates high stands, and looking again takes nothing back. Finish the repairs first: it is meant to see all of them, and after a look that rates nothing high nothing more is changed. Your own pass comes from the sub-agent that voted in your place, or a new one (what it gets stands in `project.md`, § 4.6), with a throw-away copy of its own to try them in. What the look rates high you repair with a test and walk through by hand, and nobody looks at that; the rest goes on the list. Write into its `verdicts.md` what became of each point.
2. Commit what the look has led to, if anything, and `prepare` with BRANCH written as for that vote (`origin/BRANCH`, if it was that), but no `run`, whatever its last line says.
3. In that run folder, though nobody was asked there: `claude-pass.md`, with the new commit's short hash on line 1 and what the look has found; `verdicts.md`, ending with `MERGE: yes`; and `evidence.md`, with a line for each high or medium point of the last vote from a member that did not let it in, such as `Codex 1: repaired: tests/test_x.py`, and for each high one of the look, such as `Look, Codex 2: repaired: tests/test_y.py`. High points of an earlier answer to that very vote get their lines here, too (`Codex 2 in 0007: …`). If there was more than one look, as when a member was out or only a part went out, what each of them rated high stands. Count only the looks that rated something high: the first is `Look, …`, the second `Look 2, …`. In these lines a high point that has no number of its own is number 0. Where every member that was asked had let the last vote in and only you were against it, `Claude 1: …` says the same of your own point. For a high point that names a test, new or changed since that vote or that look, or an `evidence-….txt` in the same folder.
4. `trio.py land <run> --message '…'` once, to see the IDs, and then with `--claude ID` for each that it marks as yours, also for a member that said yes.
5. The report begins with it: who was against it; each point in a line, and what shows otherwise or how it is repaired; and the files that have changed since the last look, which only you and the tests have seen. `land` names them.

**One message to Ethan:** what was asked for; each point against it in a line, with who said it and on which evidence; your view; one question. Work that does not hang on it goes on. Then:
- The answer changes what is asked: it goes into the request file, and it is voted on again.
- It lets this change in as it is: `trio.py land <run> --message '…' --ethan ID 'the words'`, once for each point that it lifts, with the ID that `land` printed for it. Only words that Ethan wrote after seeing that point; for an `--allow`, a `--removed-ok` or a `--max-chars`, the words that allowed it: do not ask twice.

**The way back** is a piece of work like any other: `git revert <commit>` in a new copy, by the project's rules (its list of changes, say), with its own words, its vote and its checks. Here Ethan's word alone is enough: "take it back" already lets in a change that a member votes against or cannot vote on. Give those words with `--ethan` for each such point, and do not ask again.

## 4. The report

Clear up first, but only when you have read `merged` in what `land` printed, so never in one command with `land`: `git worktree remove <copy>`, never with force, and `git branch -D trio/<name>`. The steps stay in the repository, under `refs/trio/<run>`. Put what you decided alone, and whether it was measured, into the log: `trio.py note '…'`.

Then one message, when all that was asked for is in or nothing can go on. For one small change a few lines do. Leave out what is empty:

1. What is done, in a sentence: in which branch, pushed or not. Right after it each point that you settled yourself: who said what, and what shows otherwise, or why it is not high; after a second vote what stands under 5 in § 3. Then what is different for whoever uses it.
2. For each piece of work: the commit, the rounds, who said no and what answered it, the checks, and what went to whom.
3. The true findings that you left, with how somebody comes to each, and why. What is not verified.
4. What you decided alone. Each change of the settings.
5. What waits, and for whom. A member that is out, or close to its limit. What went in without one (§ 6), and whether it has read that by now.
6. The way back: `git revert <commit>`, or "take it back" in plain words.
7. After the first piece of work in a project: how many commits the remote lacks, and one question, whether to push. Say that the yes adds `push to`, so that later merges go out without a question.

## 5. The trace

- **From a line of code back:** `git blame` gives the commit, and its `Record:` line is the run. `~/.trio/runs/<project>/<run>/` holds the request and the question (`briefs/`), what was sent (`material/`, and Gemini's part of it in `material-gemini/`), the raw answers (`attempts/`), your pass, your verdicts, the settings as they stood (`profile.md`) and the output of the checks. Where you finished a change after the second vote, the run of the merge has your files alone: its line in `log.md` names the vote and the look.
- **`~/.trio/projects/<project>/log.md`** has a line for each call, vote, check, merge, refusal and note, with its time, and says how to undo a merge. What the project's CI says about a pushed commit goes in with `note`, too.

**In a new session,** `git worktree list` names the copies that are still there. The request file and the last lines of `log.md` say where each one stands: go on from there, and ask nothing that they answer.

## 6. A member at its limit

`quota.py` says it (`AT ITS LIMIT`), or a call fails with `usage limit`. Look before each vote and before you hand out a piece of work. If nothing waits for that member, go on and ask nothing.

**The question,** once for each time that a member runs out. One message:
- who is out, whether it is the five hours or the week, and until when;
- what waits for it, and how much later that is done if it waits;
- what a yes means: until then a change goes in without it, into the branch under `merge into` and nowhere live. It takes your yes and the other one's; and as ever you may settle a medium point, and finish after two votes. More may slip through, above all without Codex: in two real projects it was against 19 votes of 19, and right in 18. It reads all of it once it is back.

Without a yes the merge waits, and what needs nobody else goes on. An old yes is none: ask for each time anew, and once more if the limit lasts longer than the line below.

**On a yes** put the line that `quota.py` prints into the profile, `without: codex, 2026-12-29T21:15`, in place of an older one, and Ethan's words into the log (`trio.py note '…'`). It holds for one member, a day at most. What has all its votes by then goes in as it is; what is prepared and not yet run is prepared again.

It ends by itself, or when Ethan says so: then take the line out. From that moment each command asks the member again: what was prepared without it does not start, and what was voted on without it does not go in, but is asked once more. With both out nothing goes in; with you out nothing runs.

**Who takes over:**

| What was the absent one's | Now |
|---|---|
| Code that has to run to be right (a database, a server) | A sub-agent of yours, in a worktree of its own |
| Tests written from the list alone, a study, a plan, a page | The other member. What it has written itself is tested by a new sub-agent that gets the list alone. Two plans instead of three are enough |
| Codex's reading of the foundation | The other member; and a new sub-agent that reads the data, the locks, who may do what, and what happens when something fails |
| A vote or the look, Codex out | Gemini gets the whole change; it is slow and lets much pass. So your own pass comes from **two new sub-agents** that have built none of it and are told nothing of how it was built: one has a copy, a database and six minutes or more, and tries to break it; the other reads the whole diff for faults. Both passes stand in `claude-pass.md`, or your vote is a no |
| A vote or the look, Gemini out | Codex sees all of it anyway. Your own pass comes from a new sub-agent that opens each page that has changed, as wide as a desktop and as a phone, by keyboard and with odd input, and reads the texts as somebody who has never used it |

The other one gets both duties. Two votes and one look, as ever, by those who are there; for the one that comes back they do not count: the next vote is its first.

**What the absent one has rated high,** left without a rating or called missing in this work since the last merge, in any vote, look or part, it cannot call repaired. So `land` holds the change to it, also when the branch has been moved or written anew since: each such point gets a line of its own in `evidence.md` (§ 3), with a test that is new since then, or an `evidence-….txt` with what you have tried. For a change that is still exactly the one it was against § 3 holds as ever (`has said no to exactly this before`).

**When it is back,** and before the next vote, it reads what went in without it. `land` marks each such merge (`Codex has still to read this`), and `prepare` names them until it has. One plain review of all of it, in the project's own folder and not in a copy for other work, from the commit below the first to the branch: `prepare <first>^..BRANCH --set gemini.review=no` (or `codex.review=no`), in pieces if it is over the limit. What it rates high, and holds, is repaired at once, as a piece of work of its own; the rest goes on the list. Then `trio.py note 'Codex has read <commit>, <commit>'`, in these words, each commit as `prepare` names it, and nothing between them but commas: what does not stand in that list stays open. What has been taken back since needs no reading, and is named there all the same. Before that nothing is called finished, and nothing of it goes to a live branch.
