# P1 repair · Mon 21 Dec 2026

Codex's P1 audit (`.audit/codex-reply-p1-2026-12-21.md`) raised twelve findings, A01–A12: seven high and five medium. Claude checked each against the P2 code (`ca1abbc`), the version now in use. The probes are in `.audit/p1-repair-2026-12-21/`: `probe.py` and `probe2.py`, with their `*-before.out` and `*-after.out`. All twelve findings were confirmed. The only exception is part of A12: the exact size boundary already held in P2, but the subject was not counted.

The repairs are on `p2/windows-ask`, on top of `ca1abbc`. Ethan's limits for this round:
- about 450 non-blank lines of Python as a reference;
- keep the fingerprint check, the timeout handling and both platforms;
- no P3 write mode and no new real-project review;
- Codex re-reviews before either is lifted.

## Findings

| ID | Finding | Verdict and probe | Repair | Check |
|---|---|---|---|---|
| A01 · high | Approval carried to another scope | Confirmed. A 0/0 run created `sent.txt`, and later commits got no reminder | `sent.txt` and the first-send note are gone. Every `prepare` prints the checkout, the full commit, the files sent and held back, the recipients and any exception. `SKILL.md`: go on only when Ethan's request named that commit and those files, or the whole commit; otherwise ask once. An approval covers that run only. A run with no member asked is refused | t1 |
| A02 · high | The diff wider than the files selected | Confirmed. The withheld child reached both captures | Each section comes from that file's own two blobs: `git diff <blob> <blob>`, or Python for an addition or a deletion. No path can widen it | t5, in both directions |
| A03 · high | Renames, copies and globs | Confirmed, all five cases | The checks run on the whole change, before `--only`: an unpaired removal of an excluded file stops the run, and `--removed-ok PATH` clears one removal. A rename is named on both sides or neither. Excluded blobs come from both trees, and copies are found with `--find-copies-harder`. The `.env*` and `id_*` globs are used. The promise is limited to paths, Git's pairs and exact copies | t5 |
| A04 · high | A shallow clone | Confirmed. Another ID and the whole tree were selected | `project()` refuses a shallow clone | t1 |
| A05 · high | The scan's reach | Confirmed: one-run duties, a held file's name, the whole-file exception | The briefs are built in memory and scanned with the material, before anything is written. A member sees only how many files were held back. `--skip-scan FILE` is replaced by `--allow ID`, where the ID binds to the line's place and text. A stop names the place and the ID, never the value | t6 |
| A06 · high | Invalid answers counted | Confirmed, all four cases | The sections must come in order. Only coverage lines count, and each needs its own path beside its token. The last section needs three words or more. agy needs exactly one final result with SUCCESS, and a denial is no review. Failures are short categories with the exit code. Tokens sit at the end of each file and at the end of a deleted file's section | t2, t3 |
| A07 · high | Sent material differing from the prepared copy | Confirmed. The fingerprints differed, yet 2/2 was counted | Before each launch, Trio compares the copy's fingerprint and the brief's hash with `run.json`. A mismatch is a failed attempt, and nothing is sent | t1 |
| A08 · medium | A reused run; lost workers | Confirmed | A run starts once: `attempts/` is made once. Allocation is inside the error handling, so every attempt leaves a record. A missing record gives "no record from …", and the count gives "no attempt record" | t1, t4 |
| A09 · medium | Cancellation and cleanup | Confirmed: an unbounded final wait, `taskkill` without a timeout, unbounded joins | Both stop steps have bounded waits. `taskkill` has a 30 s timeout, and its result is checked. The joins are bounded. Ctrl-C and SIGTERM kill the live clients, and the message says cleanup is unconfirmed. The record says "group empty", "stopped the rest of its group" or "cleanup unconfirmed"; on Windows, "not checked on Windows" | t4 |
| A10 · medium | Blind pass order | Confirmed | `prepare` prints the material folder. `status` and `answer` refuse until `claude-pass.md` names the commit and has five words or more. `SKILL.md`: verify against `material/files/`, `change.diff` and `git show <base>:<path>`, and label any context from the live checkout | t2, t3 |
| A11 · medium | Report strings and privacy | Confirmed: modes 755 and 644, a raw denial joined into one line | umask 077, and `~/.trio` is chmod 700: folders are 700 and files 600. Reasons are fixed categories with the exit code; raw denial text is never shown. Expiry goes by the run ID's time and is documented as best effort | t2, probe2 A11 |
| A12 · medium | Names, binary text, the size limit | Confirmed. The exact boundary already held in P2, but the subject was outside the count | Held back: control characters (on every platform), empty, `.` and `..` parts, Windows names on Windows, any NUL, non-UTF-8 text, and blobs over four times the limit (checked before loading). Two names that differ only in case stop the run. The size counts the material plus the larger brief | t7 |

Also changed:
- agy's instruction follows Codex's suggested wording, and the brief labels each section with what changed.
- `docs/plan.md` no longer promises a repeat note (line 77 of the old plan): a run is used once.

## What it cost

| | P1 (`03c0429`) | P2 (`ca1abbc`) | Now |
|---|---|---|---|
| `skill/trio.py`, non-blank lines | 418 | 470 | 533, 18 % over the reference of 450 |
| `skill/SKILL.md`, lines | 93 | 109 | 127, within 150 |
| Offline checks | 8 | 9 | 8: the `ask` check merged with the rest |
| Time on Python 3.11 | 9.3 s | 10.1 s | 13.2–14.8 s |
| Time on Python 3.9 | 13.3 s | 14.6 s | 19.8 s |

- **Lines.**
  - The repairs added 80 lines. Compaction took 17 back: batched Git reads, one `read` path, shorter messages.
  - The largest additions: the whole-change checks and two-blob rendering (A02, A03), the in-memory scan (A05), the ordered count (A06), and the bounded stop and records (A08, A09).
  - Nothing was added beyond the findings.
- **Speed.** Most time goes to Git subprocesses and to the real-process timeout checks.
  - A two-file `prepare` makes 10 Git calls (P2: 11). Before the compaction, the repairs had raised it to 17. The file contents are now read in one batch.
  - The 10 s figure is now a measured goal, as Codex suggested, not a pass mark.

## Limits that remain

- An edited copy of an excluded file that Git does not pair is not detected; the plan says so.
- The credential scan is pattern-based.
- The helper checks that Claude's pass exists and names the commit. It cannot prove that Claude's judgement happened.
- Cleanup checks only the original process group. On Windows it is not checked at all, and the `.cmd` shims are unverified until the Windows kit runs.
- Python 3.11 can mark an interrupted thread as stopped. The helper does not rely on joins after an interrupt; its `finally` kills every live client.

## Real-client check

On Mon 21 Dec 2026, with codex-cli 0.179.0 and agy 1.6.1, on `.audit/synth-repo` only. The helper ran from this branch, not from the installed skill. No real project was sent.

| | Review of `c72eae7` (run `20261221-223832-c72eae7-29eb`) | Question on the same files (run `20261221-224041-c72eae7-6463`) |
|---|---|---|
| Count | `external reviews 2/2` | `external answers 2/2` |
| Codex | complete, 26 s, 5,163 tokens; `COVERAGE: path TOKEN` once per file | complete, 19 s, 4,076 tokens; the same layout, with `files/` before each path |
| agy (`gemini-helium-high`) | complete, 39 s; a `COVERAGE:` heading, then the pairs | complete, 33 s; the same layout, with `files/` |
| Answer key | Codex 5/5, agy 5/5, no decoy reported as a bug | Both name a content check for `page`; agy prefers page 2, which also catches a hard-coded start |
| Extra claims | Claude reproduced each: single-use iterators in `average_price`; `nan` and float percents in `apply_discount`; an apostrophe breaks `find_by_sku`; untested weighting | — |
| Cleanup | group empty for both | group empty for both |

- agy's weekly limit went from 70 % to 64 % over the two runs. It resets on Sat 26 Dec 2026, 16:02.
- The synthetic repository was unchanged.
- agy read every file with its file tool. Neither run had a denied action.
- agy's answer linked to files in its temporary folder. These are local paths, and the folder is deleted after the attempt.
