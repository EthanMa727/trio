# P1 record

Mon 21 Dec 2026. Branch `p1/review`, from `main` at `3c09113` (rules and plan). Commits: `aee1144` (skill, helper, checks) and `096ba41` (the agy request and `--set` duties).

## Where P1 stands

| Acceptance item (plan § P1 acceptance) | State |
|---|---|
| 1. Eight offline checks | Pass: 9.3 s on Python 3.11, 13.3 s on Python 3.9.6 |
| 2. Smoke test of the real clients | Done before the core work; see `plan.md` § Smoke test results |
| 3. One `/trio review` of the synthetic repository through the installed skill | Half done. The helper ran from `~/.claude/skills/trio/` and Claude followed `SKILL.md` step by step. The skill itself only starts when Ethan types `/trio` (`disable-model-invocation`), so its start-up and reading of `SKILL.md` are not yet tested |
| 4. One Tollgate commit and file list, approved by Ethan | Proposed below; waits on Ethan's yes |
| 5. Codex's independent audit | After item 4 |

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

## Tollgate: proposed scope, waiting on Ethan

| | |
|---|---|
| Commit | `17572d4` "fix: the body limit keeps no bytes past the limit and no extra copies", Thu 17 Dec 2026, against `09226ab` |
| Files sent | `backend/app/limits.py` (111 lines, 4,397 bytes) and `backend/tests/test_limits.py` (657 lines, 24,189 bytes): the diff and both files in full |
| Not sent | nothing withheld or skipped |
| Size | 34,237 characters |
| Credential scan | clean. The only near-matches are test fixtures: `sk-test` and `ada@example.com` |
| Team | defaults; Tollgate has no profile yet |
| Prepared run | `20261221-210346-17572d4-e940`, local only, nothing sent |
| Tollgate before | HEAD `0c0cf86`, `git status` clean |

## Changes from the plan

- agy gets its own request that names its file tool (`ASK_AGY`).
- `--duty` is folded into `--set`.
- The repeat-run note is dropped.
- Claude takes its line numbers from `material/files/`.
