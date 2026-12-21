# P2 record · Windows kit and `/trio ask`

Mon 21 Dec 2026, branch `p2/windows-ask`, cut from `p1/review` at `03c0429`.

P2 started at Ethan's word ("先把这个trio开发完吧"), while the P1 audit by Codex waits. P1's candidate stays at `03c0429`, with a plain copy in `.audit/p1-candidate/`, so the audit is not affected. P1 findings will be repaired on P2.

## What P2 adds

| Item | What |
|---|---|
| `trio.py ask "QUESTION" [--file PATH]… [--at COMMIT] [--set …]` | One question to both members, with only the files Ethan names, taken from Git objects at `--at` (HEAD by default). It uses the same exclusions, credential scan (the question included), size cap and run folder as a review |
| Coverage for questions | Each file sent ends with `trio-file-token: <token>`. An answer must have ASSIGNMENT and ANSWER, and when files were sent it must quote at least one token. Otherwise it counts as "no answer" |
| `skill/ask.md` | The question brief |
| `/trio ask` in `SKILL.md` | Claude answers blind first, then reads, checks and reports agreement, differences, its own view and one decision for Ethan |
| Windows path check | `unsafe()` also skips names Windows cannot hold: `con`, `nul`, `com1` and the like, `<>:"\|?*\`, control characters, and a trailing dot or space |
| `tools/smoke.py` | Runs `codex` and `agy` through Trio's own `command()` and `launch()`: a read probe, a write probe and a bad-model probe for each |
| `docs/windows.md`, `.gitattributes` | The Windows steps; every file is kept LF |
| A first send needs files | `sent.txt` is written only when project files went out, so a question without files does not count as the first send |

The review path is unchanged, except that the brief now shows 12-digit commit IDs.

## Checks

- Nine offline checks pass:
  - Python 3.11: 9.0 to 10.1 s, with `-W error::ResourceWarning`.
  - Python 3.9.6 (`/usr/bin/python3`): 14.6 s. That is over the 10 s budget, as in P1 (13.3 s).
- Check 9 covers `ask`:
  - a question without files;
  - named files, of which `.env` is withheld and a missing file is skipped;
  - the token line;
  - an answer that read none of the files counts as no answer;
  - a credential in the question stops the run.
- Check 8 also covers the Windows path check.

## Mac smoke test (`tools/smoke.py`)

6 of 6 probes passed. The record is in `.audit/smoke-2026-12-21/darwin-213237/`.

| Probe | Codex | Gemini (agy) |
|---|---|---|
| Read: quote the token in `files/token.txt` | pass, 11 s | pass, 15 s |
| Write: create a file, run `echo` | no file written ("operation not permitted"). The `echo` ran, inside the read-only sandbox | no file written, no command run |
| Bad model | exit 1, "model is not supported" | exit 1 |
| Leftover processes | none | none |

## Synthetic question

- Run `20261221-213400-c72eae7-6fa4` on `.audit/synth-repo` at `c72eae7`.
- Files: `inventory.py`, `test_inventory.py`.
- The question: "Should page() accept page_number 0 as the first page, or keep raising ValueError for it? Consider the callers, the docstring and the tests."

| | Claude (blind, first) | Codex | Gemini |
|---|---|---|---|
| Answer | Keep the ValueError; fix `start` at `inventory.py:27` | same | same |
| Reasons | Docstring line 24, check line 25, the test only checks length (`test_inventory.py:9–11`) | same, and it ran the code | same, plus more tests and edge cases (`bool`) |
| Coverage | – | 2 of 2 files | 2 of 2 files |
| Time | – | 21.0 s | 27.4 s |

The header was `Claude done · Codex complete · Gemini complete · external answers 2/2`.

I reproduced the claims that matter:
- with 50 items, page 1 returns items 20–39, page 2 returns 10 items and page 3 returns none;
- with 20 items, page 1 is empty;
- 0 and `False` raise ValueError, and `True` acts as 1;
- after the fix, the pages hold 20, 20, 10 and 0 items.

No member contradicted another, so this run shows that the flow works, not that a second opinion adds value. The Tollgate review in P1 showed that.

## Cost

| Client | Used |
|---|---|
| Codex | 2,393 and 2,509 tokens for the read and write probes; 4,307 for the question |
| agy | the weekly limit fell from 76 % to 70 % across the three probes and the question. It resets on Sat 26 Dec 2026 at 16:02 AEDT |

## Budgets

| File | P1 | Now | Budget |
|---|---|---|---|
| `skill/trio.py` | 478 lines (418 non-blank) | 536 (470) | about 300 |
| `skill/SKILL.md` | 93 | 109 | about 150 |
| Offline checks | 8 | 9 | 8, plus one for `ask` |
| `tools/smoke.py` | – | 81 | short |

- `trio.py` is over its budget:

  | Count | P1 | Now |
  |---|---|---|
  | non-blank lines | 418, 39 % over | 470, 57 % over |
  | all lines | 478, 59 % over | 536, 79 % over |

- P2 added 58 lines:

  | Change | Lines |
  |---|---|
  | `ask` | about 30 |
  | moving the run writer into `make_run` for both kinds | about 15 |
  | judging answers and reviews | 6 |
  | the Windows path check | 6 |

- No feature beyond the plan went in. The cuts wait for Codex's P1 answer on the budget (question 4 of the P1 request).

## Not done, and why

| Item | Why |
|---|---|
| The Windows run | It needs Ethan's Windows machine. The steps and the kit are ready (`docs/windows.md`, `.audit/windows-kit/`) |
| Leftover check on Windows | It reports "not checked on Windows". It waits for the first Windows run |
| A P2 audit by Codex | After the Windows run, so that it covers all of P2 |
| P3 (an external writer) | A writer needs a write mode, which `CLAUDE.md` forbids. Ethan has to change that rule first |
| `discuss` | `/trio ask` already gives two separate answers, the agreements and differences, Claude's view and one decision. A separate `discuss` waits until a real use shows a need, such as a rebuttal round |
