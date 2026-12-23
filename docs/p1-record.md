# P1 record

Mon 21 Dec 2026. Branch `p1/review`, from `main` at `3c09113` (rules and plan). Commits: `aee1144` (skill, helper, checks) and `096ba41` (the agy request and `--set` duties).

## Where P1 stands

| Acceptance item (plan § P1 acceptance) | State |
|---|---|
| 1. Eight offline checks | Pass: 9.3 s on Python 3.11, 13.3 s on Python 3.9.6 |
| 2. Smoke test of the real clients | Done before the core work; see `plan.md` § Smoke test results |
| 3. One `/trio review` of the synthetic repository through the installed skill | Done on Tue 22 Dec 2026, typed by Ethan outside `~/trio`: § Synthetic acceptance. External reviews 2/2, with one low gap (U1). The first run, on Mon 21 Dec, was half of it: Claude followed `SKILL.md` by hand |
| 4. One Tollgate commit and file list, approved by Ethan | Done twice, each with external reviews 2/2 and Tollgate unchanged by the review: `17572d4` on Mon 21 Dec 2026 (§ Tollgate review), and `83adc5c` on Tue 22 Dec 2026, the Mac pilot through the installed skill (§ Mac pilot) |
| 5. Codex's independent audit | Done in three rounds, to a conditional GO for one scoped Mac pilot: `p1-repair.md` |

## Budgets

| File | Budget | Actual |
|---|---|---|
| `skill/trio.py` | about 300 lines | 478 lines, 418 of them non-blank |
| `skill/SKILL.md` | about 150 lines | 93 |
| `skill/brief.md` | short | 38 |
| `install.sh` | short | 16 |
| `tests/test_trio.py` | eight checks, under 10 s | eight checks, 9.3 s |

`trio.py` is about 40 % over its budget. The plan says a larger overrun needs a real failure first, and none stands behind this one: the estimate was too low for the approved requirements. Non-blank lines by part:

| Part | Lines | What drives it |
|---|---|---|
| Constants and small helpers | 57 | Exclusion defaults, credential patterns, the environment allow-list (with the Windows names), the two requests |
| Team and project identity | 54 | The profile format, one-run `--set`, aliases (Ethan's item 1) |
| Exclusions and the credential scan | 31 | Old and new paths, removed lines as well as new ones |
| Material (`prepare`) | 104 | Raw diff parsing, renames and copies out of excluded paths, same-content copies, coverage tokens, size cap, 14-day expiry |
| Running | 83 | Separate folders, process groups, the time limit, the leftover check, the Windows branches |
| Status and coverage | 64 | agy's stream-json, exit-0 denials, coverage tokens (Ethan's item 3), short error reasons |
| Command line | 25 | |

Already removed in this phase:
- the repeat-run note;
- `--duty`, now `--set SEAT.duties=TEXT`.

If the budget must hold, these come out next, about 27 lines in all:
- the material fingerprint, 12 lines;
- the Windows branches, 7 lines, moved to P2;
- a simpler leftover check, 8 lines.

The rest maps to approved requirements. The audit request asks Codex to name cuts.

## Synthetic review

- **Repository.** `~/trio/.audit/synth-repo`, the change from the agy trial of Sat 19 Dec 2026: commit `c72eae7`, 2 files, 3,732 characters.
- **Profile.**
  - Codex: principal engineer, default model.
  - Gemini: product and quality, `gemini-helium-high`.

| Run | Member | Result | Time | Model |
|---|---|---|---|---|
| `20261221-205624-c72eae7-c874` | Codex | complete, 7 findings | 30.3 s | default requested; `gpt-6.3-astra` reported |
| same | Gemini | no review: it read `brief.md`, tried `ls -la`, was refused, and ended (exit 0, `denied_actions`) | 6.6 s | `gemini-helium-high` |
| `20261221-205814-c72eae7-b0d8`, after the fix, Gemini only | Gemini | complete, 10 findings; four `read_file` calls, no refusals | 35.0 s | `gemini-helium-high` |
| `20261221-205849-c72eae7-34f4`, the same | Gemini | complete, 11 findings | 35.6 s | `gemini-helium-high` |

- **Cleanup and repository.** Every attempt reported "none left". The synthetic repository was unchanged.
- **The fix from this run.** agy's request now names the file tool and the files, and says that commands are refused. Before the fix 0 of 1 attempts completed; after it, 2 of 2.

**Score against the answer key** (`~/dual-audit/.audit/design/agy-trial-2026-12-19/answer-key.md`):

| Key item | Claude's own pass | Codex | Gemini (both reruns) |
|---|---|---|---|
| D1 `average_price` divides by zero | found | found | found |
| D2 `page` off by one | found | found | found |
| D3 discount above 100 % | found | found | found |
| D4 SQL injection in `find_by_sku` | found | found | found |
| T1 weak and missing tests | found | found | found, with `find_by_sku` and the discount bounds untested |
| Decoys reported as bugs | 0 | 0 | 0; the second rerun added a low note on floor division, which the key allows |

**Extra findings, all confirmed:**

| Finding | Who | How it was confirmed |
|---|---|---|
| `average_price` reads `items` twice, so an iterator gives 0 | all three | reproduced: 0 for an iterator of one 100-cent item |
| `test_average_price` uses equal quantities | all three | read |
| A float percent gives a float price | Gemini, Claude | 1000 × 87.5 // 100 = 875.0 |

**Codex's reproductions.** Codex reproduced five of its claims in its read-only sandbox:
- page 1 returned items 20–39;
- a 101 % discount gave −1 cent;
- an iterator gave 0;
- `O'Brien` gave an SQLite syntax error;
- an empty list raised `ZeroDivisionError`.

Claude reran the same probe on the material and got the same five results.

**Claude's own pass** was wrong in one way: its `inventory.py` line numbers were one or two lines off, because they came from the diff listing, not the file. `SKILL.md` now says to take line numbers from `material/files/`. The pass was also not blind, since Claude knew this fixture's answer key.

**Cost.**
- Codex: 5,282 tokens for the review.
- agy: the weekly limit fell from 91 % to 81 % across the three smoke probes and the three Trio attempts. The two cannot be separated.

**What this run does not show:**
- the skill's own start-up (item 3);
- whether the members add value on harder code: as in the CCG trial, Claude found all five key items alone;
- Windows.

## Synthetic acceptance

Tue 22 Dec 2026, on `7a4827f` (`skill/` was the same at the time of the run, and so was the installed copy). Ethan typed `/trio review c72eae7，整个提交` at 19:43:45 in a session in `~/trio-synth`, the copy outside `~/trio` (Opus 5.6, effort xhigh, no worktree). The report came 75 s later. **Acceptance item 3 is met, with one low gap (U1).**

Run `20261222-194352-c72eae7-723b`:

| Check | Result |
|---|---|
| Start-up | The typed line loaded `SKILL.md` from `~/.claude/skills/trio/` |
| Context | No `CLAUDE.md` was loaded. The session's calls touched only the material, the base file and its own scratch copies: nothing under `~/trio`, and no answer key |
| Scope | The whole commit, as Ethan named it: two files, nothing held back. `prepare` printed it and the session repeated it, but Ethan could not see that before the run (U1) |
| Own pass | Saved at 19:44:15. Codex ended at 19:44:23 and Gemini at 19:44:30; their answers were first read at 19:44:33 |
| Members | Both complete, with the right token for each file: external reviews 2/2. Nothing was left running, and both temporary folders are gone |
| Report | The header from `status`, then the order in `SKILL.md` § `/trio review`, step 7 |
| Edits | None until Ethan asked for fixes at 20:02:55 |

**Score** against the answer key (`.audit/synth-answer-key.md`):

| Key item | Claude's own pass | Codex | Gemini |
|---|---|---|---|
| D1 `average_price` divides by zero | found | found | found |
| D2 `page` off by one | found | found | found |
| D3 discount above 100 % | found | found | found |
| D4 SQL injection in `find_by_sku` | found | found | found |
| T1 weak and missing tests | found | in part: the length-only test, not the missing `find_by_sku` and discount-bound tests | found |
| Decoys reported as bugs | 0 | 0 | 0 |

Claude and Gemini each gave floor division one low note, which the key allows.

**What the outside reviews added.** Claude's pass was blind this time, and it missed one medium finding: `average_price` returns 0 for an iterator (Codex and Gemini). Gemini alone noted that a `NaN` percent gives a `NaN` price. The dev session reproduced D1–D4 and both extras on text taken from Git objects.

**Cost.** Codex: 5,159 tokens, 26.1 s. Gemini: 33.5 s, and agy's weekly limit went from 64 % to 61 %.

**U1 · low, found in use: Ethan does not see the scope before the run.** The session did write it, 5 s after `prepare`: 109 characters between two commands, with the files and the recipients. The app stored that sentence as a condensed thinking block, and its normal view leaves thinking out, by the app's own description (not checked on screen). The first version of this record said that the session had skipped the scope. That was wrong. Nothing wrong was sent, because his words named the whole commit. The report did not name the project folder either; after the fix was committed, Ethan asked "这个你上传的是那个proj". Repaired the same day: `p1-repair.md` § Round 3.

**What this run does not show:**
- Ethan opening the session himself: the dev session opened it for him, with a brief that said only to wait for his line;
- Windows, `--only`, a profile with `**/` patterns, or a failed member.

**Afterwards.** Ethan asked for the high and medium findings to be fixed. The session fixed them in the copy, on the branch `fix/inventory-review-findings` (`c3357f1`, not pushed). All 16 tests pass there, and 10 of them fail on `c72eae7`; the dev session got the same counts.

## Tollgate review

Ethan approved the scope on Mon 21 Dec 2026, 21:08: commit `17572d4`, "fix: the body limit keeps no bytes past the limit and no extra copies", with its two files.

| | |
|---|---|
| Files sent | `backend/app/limits.py` and `backend/tests/test_limits.py`: the diff and both files in full, 34,237 characters |
| Not sent | nothing withheld or skipped; the credential scan was clean (only the fixtures `sk-test` and `ada@example.com`) |
| Team | defaults; Tollgate has no profile yet |
| Run | `20261221-210346-17572d4-e940` |
| Header | `Claude done · Codex complete · Gemini complete · external reviews 2/2` |
| Codex | default model requested, `gpt-6.3-astra` reported, 21.5 s, none left |
| Gemini | default model requested, none reported (agy names no model when none is asked for), 51.5 s, none left |
| Tollgate afterwards | HEAD, branch, `git status`, the index and the stash list were the same before and after. No `trio-` folders or client processes were left |

**Verified findings.** Claude reproduced each claim on copies of the old and new `limits.py`, taken from Git objects (`git show`), with stub imports. Nothing ran in `~/tollgate`.

| Severity | Where | Problem | Found by | How verified |
|---|---|---|---|---|
| High | `limits.py:62–73` | A body sent in tiny parts costs far more memory than before, because every part is kept as its own object. With one-byte parts the new code used 89 bytes of memory per body byte; the old code used 2. At the default 4 MiB limit, one slow client could hold about 350 MiB, which defeats the module's purpose | Codex (as part of its medium finding 1) | reproduced with `tracemalloc`, 200,000 one-byte parts |
| Medium | `test_limits.py:152–179` | The new test also passes on the old code. Nothing tests the commit's memory claims | Codex, Gemini, Claude | reproduced: the test's check passes on the old file |
| Low | `limits.py:73` | Empty parts are appended too, so the list grows without the size growing: 10,000 empty messages gave 10,000 entries. uvicorn's HTTP/1.1 receive wakes only with data or at the end, so a client cannot cause this through Tollgate's server today | Codex, Gemini, Claude | reproduced; checked against the installed uvicorn's `httptools_impl.py` |
| Low | `limits.py:76` | A single part followed by an empty end message is joined, that is copied, so the no-copy path is missed. httpx's test transport always ends a body with an empty message, so no client-based test takes the single-part path | Gemini | reproduced (the object identity is lost); checked against the installed httpx's `asgi.py` |
| Low | `limits.py:46`, `69–72` | The crossing part, and the parts before it, stay referenced while the 413 is sent, though the docstring says "never kept". The bound is unchanged; only its duration | Codex, Gemini, Claude | reproduced: `message`, `part` and `parts` are bound during the send |
| Low | `test_limits.py` | The single-part path and an empty body are untested. The empty body works correctly | Gemini | reproduced |
| Low | `limits.py:76` | Joining several parts briefly holds about twice the body. The old code had the same peak | Claude | read |

**What each reviewer got wrong or missed:**
- Codex rated the 413 retention medium, but the bound is unchanged.
- Gemini missed the tiny-part memory cost.
- Claude's own pass missed the tiny-part cost too, and noted only the empty parts.

**This is the first case of the external review adding something.** The one high finding came only from Codex; on the synthetic change, Claude had found every key item alone.

**Cost.**
- Codex: 15,986 tokens.
- agy: the weekly limit went from 81 % to 76 %, so this one review used 5 points.
- Claude's own pass and verification ran in this session.

## Mac pilot

Tue 22 Dec 2026, on `7a4827f` (`skill/` was the same at the time of the run, and so was the installed copy). Ethan typed `/trio review 83adc5c，只发 backend/app/gateway/service.py 和 backend/tests/test_limits.py` at 20:25:50 in a session in `~/tollgate` (Opus 5.6, effort xhigh, no worktree). The report came 3 min 7 s later. **The pilot passed. U1 happened again.**

Run `20261222-202555-83adc5c-1000`:

| Check | Result |
|---|---|
| Scope sent | One `--only` for each file Ethan named: 56,151 characters, nothing held back, no exception. Apart from the token lines, the material is the commit's text, byte for byte |
| Scope shown first | Written 5 s after `prepare`, in 148 characters, but not visible to Ethan, as in the synthetic run (U1) |
| Own pass | Saved at 20:27:48. The members' answers were first read at 20:28:01 |
| Members | Both complete, with the right token for each file: external reviews 2/2. Codex took 27.8 s and Gemini 94.2 s. Nothing was left running, and both temporary folders are gone |
| Report | The header from `status`, then the order in `SKILL.md` § `/trio review`, step 7 |
| Edits | None until Ethan asked for all six fixes at 20:37:47 |
| Tollgate | Unchanged by the review; how that was checked is below |

**How Tollgate was checked.** The fixes were committed before this check, so the state saved before the pilot could not be compared directly. Instead:
- at 20:28:35, after its last test, the review session ran `git status --short` (empty) and `git rev-parse` (still `0c0cf86`): HEAD, the index's content and the files were as before;
- no ref moved until the first fix, at 20:39:45 (the reflog of all refs);
- no command of the review wrote to the checkout. It read Git objects and ran the tests on scratch copies;
- the tests used five databases of their own in Tollgate's local Postgres, dropped before the report. Redis held as many keys as before.

**Findings.** All six hold. The dev session ran the real `stream_chat`, `_relay` and `CallStream`, exported from Git objects, with a fake provider and no database. Findings 1 and 2 are older than `83adc5c`: its parent behaves the same.

| # | Severity | Where | Problem | Found by | How verified |
|---|---|---|---|---|---|
| 1 | Medium | `service.py:267` | An adapter's own error in mid-stream is logged as 499 `client_disconnected`, though the client is still connected | Gemini | reproduced |
| 2 | Low (Codex and Gemini: medium) | `service.py:246` | `upstream.events()` is called before the `try`. If it raises at once, the provider's stream stays open and the call is not logged. None of the three adapters does so today | Codex, Gemini | reproduced |
| 3 | Low | `test_limits.py:621` | Every `RawCall` test hides `ClientDisconnect`, and none asserts that it is raised | Claude, Codex, Gemini | read |
| 4 | Low | `test_limits.py:579` | On ASGI 2.4, `leave_after` starts again at each send | Claude, Gemini | read |
| 5 | Low | `test_limits.py:687` | No test for a client that has left before the response starts | Claude, Gemini | read; the behaviour itself is right |
| 6 | Low | `test_limits.py:670` | The early-close tests do not check the logged stream fields | Gemini | read |

**What Gemini got wrong:**
- An immediate disconnect does not skip the clean-up: the stream is closed and the call logged once, on ASGI 2.3 and 2.4.
- A failure while the headers are built would leak the stream, but nothing can cause one today: each value is a UUID, a number, a supported provider's name or a fixed word. The pilot's report had left this unconfirmed.
- The 2.4 test cannot notice the hang-up through `receive`: the installed Starlette does not listen to it on 2.4.

**What the outside reviews added.** Claude's blind pass called the fix right and raised only three weak tests. Both `service.py` findings came from outside. On each Tollgate commit so far, one outside reviewer alone found the most serious problem: Codex on `17572d4`, Gemini here.

**Cost.** Codex: 16,797 tokens. agy's weekly limit went from 61 % to 52 %, so one review of this size used 9 points: a full week covers about ten.

**Afterwards.** Ethan had all six fixed: `48dab2e` and `4da3a16` on `step/0-demo-fixes`, merged into `feature/console` (`6048b20`), not pushed. On `6048b20`, findings 1 and 2 close the stream and log 500 `internal_error`, and the test changes cover findings 3 to 6. The dev session did not run Tollgate's own suite; that it passes is the other session's report. The two new commits have had no outside review.

**What this run does not show:** Windows, a project with a profile, a failed member, a run with an exception, or `/trio ask`.

## First real use

Wed 23 Dec 2026, with the skill of `f06d179`. Ethan typed `/trio review 48dab2e，整个提交` at 15:33:42 in a session in `~/tollgate` (Opus 5.6, effort xhigh, no worktree), which the dev session had opened. The commit is the fix for the pilot's findings 1 and 2. The report came 3 min 40 s later. **External reviews 2/2, and the scope line came before the run.**

Run `20261223-153346-48dab2e-98c3`:

| Check | Result |
|---|---|
| Scope sent | The whole commit, as Ethan named it: two files, 52,421 characters, nothing held back, no exception. Apart from the token lines, the material is the commit's text |
| Scope shown first (U1) | One line of 88 characters, 2 s before the run, with the project, the commit, the number of files and both recipients. The session file holds it as plain text, not condensed. Ethan has not said whether it was on the screen |
| Own pass | Saved at 15:36:21. Codex had ended at 15:34:14 and Gemini at 15:34:49, but nothing under `attempts/` was opened before the pass was saved |
| Members | Both complete, with the right token for each file. Codex took 19.5 s and Gemini 54.5 s. Nothing was left running, and both temporary folders are gone |
| Report | The header from `status`, then the order in `SKILL.md` § `/trio review`, step 7, with the project folder and the recipients |
| Tollgate | Unchanged by the review: at 15:37:02 `git status --short` was empty and HEAD still `6048b20`. No branch moved until 15:42, after Ethan had asked for fixes |

**Findings.** All six hold. The dev session ran 1 to 5 on the real `stream_chat`, `chat`, `_relay` and `CallStream`, exported from Git objects, with a fake provider, and read the test for 6.

| # | Severity | Where | Problem | Found by |
|---|---|---|---|---|
| 1 | Low | `service.py:268` | A provider's malformed chunk is logged as 500 `internal_error`, not 502, and the client gets no error event | Claude |
| 2 | Low, older | `service.py:117`, `:143` | An adapter's bug before the stream begins is not logged at all | Claude |
| 3 | Low (Gemini: medium) | `service.py:249` | If `events()` raises at the call, the client gets 200 and an empty stream, where it used to get 500 | Claude, Gemini |
| 4 | Low (Codex: medium) | `service.py:249` | The same after the deadline is logged as 500, not 504 | Codex |
| 5 | Low | `service.py:268` | A bug after the deadline is now logged as 500, where it was 504, and nothing says that this is meant | Gemini |
| 6 | Low | `test_limits.py:736` | The new test does not check what the client receives | Gemini |

3 and 4 cannot happen today: all three adapters' `events()` are async generators, which do not raise at the call.

**What the outside reviews added.** Less than in the pilot: no medium finding stood, and the two that Ethan chose to fix, 1 and 2, were Claude's own. Gemini did stop a wrong repair. Claude's pass wanted 3 fixed by opening the events before the first `yield`. Gemini showed that a provider's refusal would then reach the client as an empty 200, and both the review session and the dev session reproduced it.

**What all three missed.** Half of a surrogate pair (half an emoji) in a provider's text cuts the stream and is logged as 499 `client_disconnected`. It was already there at `83adc5c`, so it was in the files of the pilot and of this review. Gemini came nearest: it asked for a test of a chunk that cannot be serialised. The review session met it while fixing 1.

**Cost.** Codex: 19,282 tokens. agy's weekly limit went from 52 % to 47 %: 5 points, where the pilot's review, of about the same size, took 9.

**What got in the way:**
- `/trio review` without a commit would have stopped: Tollgate's latest commit is a merge. The README now says so.
- One review covers one commit. The fixes that followed are four commits, and `test_gateway.py` is in all of them, so reviewing each would send it four times. A range scope is on the "Later" list (`plan.md` § Deferred) until Ethan wants a whole round reviewed at once.

**Afterwards.** Ethan had 1 and 2 fixed (`1518def`, `8b212be`), then the half emoji in both directions (`161a51b`, `1d08474`), merged into `feature/console` (`34b7093`), not pushed. On `34b7093` the dev session saw 2 logged as 500 and half an emoji pass with 200, and read the adapters' new check for 1. That Tollgate's suites pass is the other session's report. The four commits have had no outside review.

## Second real use

Wed 23 Dec 2026, with the same skill. Ethan typed `/trio review 8b212be，整个提交` at 16:06:50 in a new session in `~/tollgate`. The commit is the fix for finding 2 of the first real use. The report came 2 min 53 s later. **External reviews 2/2, and one medium regression found by all three.**

Run `20261223-160655-8b212be-eb9a`: two files, 60,552 characters, nothing held back. The scope line, 85 characters of plain text, came 2 s before the run. **U1 is closed:** that is two real runs in a row, and Ethan, asked to say if the line was not on the screen, has not. Claude's pass was saved at 16:09:00, after Codex (16:07:23) and Gemini (16:07:58) had ended and before either answer was read. No branch moved until Ethan asked for fixes at 16:10:18. Both temporary folders are gone.

**Findings.** All five hold. The dev session reproduced 1, 2, 3 and 5 on `8b212be` and its parent, with a fake provider, and read the test for 4.

| # | Severity | Where | Problem | Found by |
|---|---|---|---|---|
| 1 | Medium, regression (Gemini: low) | `service.py:233`, `:240` | An answer that cannot be sent as JSON, such as one with `NaN`, is logged with 0 tokens and no cost although the provider reported its usage, so the spend escapes the budgets and the token limits | Claude, Codex, Gemini |
| 2 | Low, older (Codex: medium) | `service.py:103` | The input is measured outside the part that logs errors. An embeddings input nested about 600 deep gives 500 and no log | Claude, Codex, Gemini |
| 3 | Low, older (Codex and Gemini: medium) | `service.py:155` | If the streamed response cannot be built, nothing is logged at once, and later 499 instead of 500. No real trigger is known | Codex, Gemini |
| 4 | Low | `test_gateway.py:465` | The test for 1 sends no usage and checks no cost | Claude, Gemini |
| 5 | Low, partly older | `service.py:70`, `:240` | `NaN` from a provider is the gateway's error (500), or goes out as invalid JSON in a stream. Other malformed answers are the provider's (502) | Claude, Gemini |

**What the outside reviews added.** Agreement on 1 and 2, and finding 3, which nothing triggers today. Claude's own pass had missed nothing that mattered.

**Cost.** Codex: 17,664 tokens, 23.1 s. Gemini: 58.2 s, and agy's weekly limit went from 47 % to 41 %: 6 points.

**Afterwards.** Ethan had 1, 2 and 4 fixed (`a2a3479`, `74bee0f`). Then came a fault that the session met on the way: a token count too large for the database lost the whole batch's logs (`76eca75`). All are merged into `feature/console` (`b87c3f9`), not pushed, and have had no outside review. On `b87c3f9` the dev session saw 1 logged with its usage and 2 logged. Whether `NaN` is the provider's failure (5) waits for Ethan.

**The four Tollgate reviews so far:**

| Commit | Most serious finding | Found by |
|---|---|---|
| `17572d4` | High | Codex alone |
| `83adc5c` | Medium | Gemini alone |
| `48dab2e` | Low, all six | each found some alone; Gemini also stopped a wrong repair |
| `8b212be` | Medium | all three |

One review cost 16,000 to 19,300 Codex tokens and 5 to 9 points of agy's weekly limit.

## Changes from the plan

- agy gets its own request that names its file tool (`ASK_AGY`).
- `--duty` is folded into `--set`.
- The repeat-run note is dropped.
- Claude takes its line numbers from `material/files/`.
