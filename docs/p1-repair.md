# P1 repair · Mon 21 to Wed 23 Dec 2026

Codex's P1 audit (`.audit/codex-reply-p1-2026-12-21.md`) raised twelve findings, A01–A12: seven high and five medium. Claude checked each against the P2 code (`ca1abbc`), the version now in use. The probes are in `.audit/p1-repair-2026-12-21/`: `probe.py` and `probe2.py`, with their `*-before.out` and `*-after.out`. All twelve findings were confirmed. The only exception is part of A12: the exact size boundary already held in P2, but the subject was not counted.

The repairs are on `p2/windows-ask`, on top of `ca1abbc`. Ethan's limits for this round:
- about 450 non-blank lines of Python as a reference;
- keep the fingerprint check, the timeout handling and both platforms;
- no P3 write mode and no new real-project review;
- Codex re-reviews before either is lifted.

Round 1 is below. § Round 2 records the repairs after Codex's re-review; it changes A05's `--allow` IDs, A06's word count, A07's wording, A08's records after a stop and A10's pass rule.

## Findings

| ID | Finding | Verdict and probe | Repair | Check |
|---|---|---|---|---|
| A01 · high | Approval carried to another scope | Confirmed. A 0/0 run created `sent.txt`, and later commits got no reminder | `sent.txt` and the first-send note are gone. Every `prepare` prints the checkout, the full commit, the files sent and held back, the recipients and any exception. `SKILL.md`: go on only when Ethan's request named that commit and those files, or the whole commit; otherwise ask once. An approval covers that run only. A run with no member asked is refused | t1 |
| A02 · high | The diff wider than the files selected | Confirmed. The withheld child reached both captures | Each section comes from that file's own two blobs: `git diff <blob> <blob>`, or Python for an addition or a deletion. No path can widen it | t5, in both directions |
| A03 · high | Renames, copies and globs | Confirmed, all five cases | The checks run on the whole change, before `--only`: an unpaired removal of an excluded file stops the run, and `--removed-ok PATH` clears one removal. A rename is named on both sides or neither. Excluded blobs come from both trees, and copies are found with `--find-copies-harder`. The `.env*` and `id_*` globs are used. The promise is limited to paths, Git's pairs and exact copies | t5 |
| A04 · high | A shallow clone | Confirmed. Another ID and the whole tree were selected | `project()` refuses a shallow clone | t1 |
| A05 · high | The scan's reach | Confirmed: one-run duties, a held file's name, the whole-file exception | The briefs are built in memory and scanned with the material, before anything is written. A member sees only how many files were held back. `--skip-scan FILE` is replaced by `--allow ID`, where the ID binds to the line's place and text. A stop names the place and the ID, never the value | t6 |
| A06 · high | Invalid answers counted | Confirmed, all four cases | The sections must come in order. Only coverage lines count, and each needs its own path beside its token. The last section needs three words or more. agy needs exactly one final result with SUCCESS, and a denial is no review. Failures are short categories with the exit code. Tokens sit at the end of each file and at the end of a deleted file's section | t2, t3 |
| A07 · high | Sent material differing from the prepared copy | Confirmed. The fingerprints differed, yet 2/2 was counted | Before each launch, Trio compares the copy's fingerprint and the brief's hash with `run.json`. A mismatch fails that member's attempt, and that member is sent nothing | t1 |
| A08 · medium | A reused run; lost workers | Confirmed | A run starts once: `attempts/` is made once. Allocation is inside the error handling, so every attempt leaves a record. A missing record gives "no record from …", and the count gives "no attempt record" | t1, t4 |
| A09 · medium | Cancellation and cleanup | Confirmed: an unbounded final wait, `taskkill` without a timeout, unbounded joins | Both stop steps have bounded waits. `taskkill` has a 30 s timeout, and its result is checked. The joins are bounded. Ctrl-C and SIGTERM kill the live clients, and the message says cleanup is unconfirmed. The record says "group empty", "stopped the rest of its group" or "cleanup unconfirmed"; on Windows, "not checked on Windows" | t4 |
| A10 · medium | Blind pass order | Confirmed | `prepare` prints the material folder. `status` and `answer` refuse until `claude-pass.md` names the commit and has five words or more. `SKILL.md`: verify against `material/files/`, `change.diff` and `git show <base>:<path>`, and label any context from the live checkout | t2, t3 |
| A11 · medium | Report strings and privacy | Confirmed: modes 755 and 644, a raw denial joined into one line | umask 077, and `~/.trio` is chmod 700: folders are 700 and files 600. Reasons are fixed categories with the exit code; raw denial text is never shown. Expiry goes by the run ID's time and is documented as best effort | t2, probe2 A11 |
| A12 · medium | Names, binary text, the size limit | Confirmed. The exact boundary already held in P2, but the subject was outside the count | Held back: control characters (on every platform), empty, `.` and `..` parts, Windows names on Windows, any NUL, non-UTF-8 text, and blobs over four times the limit (checked before loading). Two names that differ only in case stop the run. The size counts the material plus the larger brief | t7 |

Also changed:
- agy's instruction follows Codex's suggested wording, and the brief labels each section with what changed.
- `docs/plan.md` no longer promises a repeat note (line 77 of the old plan): a run is used once.

## What it cost

| | P1 (`03c0429`) | P2 (`ca1abbc`) | Round 1 (`302d055`) |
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
  - A two-file `prepare` makes 11 Git calls without an alias, 10 with one: nine or eight fixed, plus one `git diff` per modified file. Round 1 reported 10; a recount on Tue 22 Dec 2026 found 11, the same at `302d055` and after round 2. Before the compaction, the repairs had raised it to 17. The file contents are read in one batch.
  - The 10 s figure is now a measured goal, as Codex suggested, not a pass mark.

## Limits that remain

- An edited copy of an excluded file that Git does not pair is not detected; the plan says so.
- The credential scan is pattern-based.
- A lone CR or another line separator in a file's text can make part of that line look like a `#trio-file` header to a reader that breaks lines there. The helper splits on `\n` only, so its scan, IDs and count are not affected, and a look-alike can lose coverage but never fake it: coverage needs the exact path and its random token. Whether the real clients break lines there is unverified.
- The helper checks that Claude's pass exists, names the commit on its first line and says something after it. It cannot prove that Claude's judgement happened.
- Cleanup checks only the original process group. On Windows it is not checked at all, and the `.cmd` shims are unverified until the Windows kit runs.
- Python 3.11 can mark an interrupted thread as stopped, so the helper does not rely on joins after an interrupt. Its `finally` sets a stop flag, so no client starts afterwards, and for up to 10 s kills every client that has started, until each member has left its record. A worker still busy after that is reported as having no record.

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

## Round 2 · Tue 22 Dec 2026

Codex re-reviewed round 1 (`.audit/codex-reply-p1r2-2026-12-21.md`). It closed A01–A04 and A08, closed the other seven in part, and raised A13–A21. Claude verified each (`.audit/claude-verify-p1r2-reply-2026-12-21.md`, probes in `.audit/p1r2-verify-2026-12-21/`). All nine reproduce, four at a lower severity than Codex gave, and Claude found N1–N3. On Tue 22 Dec 2026 Ethan chose:
- one ID per match (A13);
- a changed copy fails only that member (A16);
- a targeted Codex check of this round before the Mac pilot;
- the Windows visit after this round and A20.

This round repairs what blocks the Mac pilot, plus N1 and N2.

| ID · severity (Codex / Claude) | Finding | Repair | Check |
|---|---|---|---|
| A13 · high / medium | One `--allow` ID cleared several hits; an ID carried to later commits; a stop past ten hits was silent | The ID binds to one match: the commit, the file or section, the line within it, the position, the rule and the line's text. A stop lists ten hits and counts the rest | t6 |
| A14 · medium / low | The reported model could carry any text into the report | A reported model shows only if it is a plain name of up to 64 characters; otherwise `unknown`. The plan says the stop names the file, never the matched text | t3 |
| A15 · medium / low | The count misread ordinary text | Coverage needs each file's exact path beside its own token on one line. A heading is the whole label, then a colon or the end of the line. The last section counts if it has a letter, in any script. Claude's pass needs the commit on its first line and a letter after it | t3 |
| A16 · high / low | The plan said a changed copy stops the run; the code fails only that member | Kept per member, as Ethan chose. The reason says that member was sent nothing; the plan says a member whose copy matches still runs | t1 |
| A17 · medium / medium | The scope lost paths; a copy named its source; `--only` matched folders by prefix | One scope line per file sent, with what changed. A copy is labelled "added", without its source. `--only` takes exact paths, and a folder only with a trailing `/`. A commit that changes no file is told apart from one whose files are all held back. C1 controls, U+2028 and U+2029 hold a file back | t1, t5, t7 |
| A18 · medium / low | A client could start, or still be starting, after a stop, and the records were lost | A stop flag: no client starts once it is set. For up to 10 s, the `finally` kills every client that has started until each member has left its record | t4 |
| N1 · low | `review: off`, `none` or `skip` kept the member | `review` takes yes or no (also y, true, 1 and n, false, 0), and blank means the default, yes; anything else stops | t1 |
| N2 · low | Replace refs and grafts could change the base and the project | Every Git call has `--no-replace-objects`, and `GIT_GRAFT_FILE` points at the null device | t1 |

### Self-check before the Codex check

Before the commit, a workflow of nine agents attacked this round's changes in five areas (scan, count, scope, stop, and a critic) and verified each finding. All 24 findings held, and none blocks the Mac pilot. Claude fixed what this round introduced or made worse, and the gaps in its own A13, A18 and N1 repairs. The rest are under "Left out on purpose". Records: `.audit/p1-repair2-2026-12-22/adversarial/`.

| ID · severity | Finding | Repair | Check |
|---|---|---|---|
| count-1 · high | A last section of digits or underscores only, such as `1.`, counted as complete, and a pass of `1.` was accepted | The last section, and the pass after its first line, need a letter, in any script | t3 |
| count-2 · low | A full-width colon, or a heading alone on a CRLF line, was not read as a heading, so a full answer counted as none | Headings and `COVERAGE` take `:` or `：`, and a heading may end before a CR | t3 |
| count-3 · low | The pass message did not say what the helper looks for | It names line 1 and the findings below it | — |
| stop-2 · low | A member with no attempt record was reported without "cleanup unconfirmed" | Its line says "no attempt record · cleanup unconfirmed" | t4 |
| scan-1 · medium | An ID followed the line's number in the whole `change.diff`, so under `--only` one file's ID could clear the same line in another file | The ID binds to the section's file and the line within it; the stop gives that line | t6 |
| scan-2 · low | A file name with ` · ` in it was cut short in the stop | The section is named from the list of files sent | t6 |
| scope-1 · medium | A profile line the helper could not read was skipped, so `gemini.review = no` left Gemini on | Such a line stops `project`, `prepare` and `ask`. A BOM, a `# ` title and quotes around a pattern are read | t1 |
| scope-3 · low | Bidi controls, zero-width marks and backticks in a name could make a scope line show another file | They hold the file back as an unsafe name | t7 |
| scope-4 · low | An `--only` path that named no changed file was ignored | It stops `prepare` | t5 |
| scope-5 · low | With `GIT_GRAFT_FILE` set, Git's deprecation hint pushed its error out of the message | The hint is off | t7 |

The plan also says now that a match inside a file name shows that name (critic-1), and that an agy denial counts as "no review" only at exit 0 (critic-4).

Evidence, in `.audit/p1-repair2-2026-12-22/`:
- `revert-each.txt`, from `revert-each.py`: each of the 36 repair points of round 2 and the self-check, reverted on its own, fails its check at the intended assertion.
- `new-tests-on-302d055.txt`: the final checks fail on `302d055` in t1, t3, t4, t5, t6 and t7. t2 and t8 did not change and pass.
- `real-answer-replay.txt`: the 12 stored real answers get the same verdict from `302d055` and from the final code. Two Gemini-only reruns, whose pass was a one-line pointer to another run, are now hidden, as A15 intends.

| | Round 1 (`302d055`), measured again on Tue 22 Dec 2026 | Round 2, with the self-check |
|---|---|---|
| `skill/trio.py`, non-blank lines | 533 | 544, 21 % over the reference of 450 |
| `skill/SKILL.md`, lines | 127 | 127 |
| `tests/test_trio.py`, lines | 513 | 603 |

The time went up in t1 (the replace and graft clones, the profile lines), t4 (the stop that waits for a late client), and t5 to t7 (the self-check's new `prepare` calls). The round-1 times in § What it cost were measured on Mon 21 Dec 2026; both rounds' times, measured again at low load, are in § Attack on the self-check's fixes.

Left out on purpose, each safe until its step:
- A19, an `ask` whose files are all held back still counting 2/2: until the P2 round, before any real `/trio ask` with `--file`.
- A20, the Windows kit's probes and non-UTF-8 output: before the Windows visit.
- A21, the batch reader trusting its format, and N3, a file and a folder that differ only in case crashing `prepare` with nothing sent: after the pilot.
- Refusing unknown `--allow` IDs, coverage spellings the brief does not ask for, and A07's empty-folder and race nits: until a real failure.
- From the self-check, each with its step:
  - stop-1 (medium; low for Claude), a second Ctrl-C or SIGTERM during the stop loop cutting it short: the skill stops a run with TaskStop, which sends one SIGTERM, and stop-2 keeps the report honest. Later, by ignoring further signals during the loop.
  - scope-2 (medium), the project ID moving when a lower root is merged in or after `git rebase --root`, so the profile no longer applies: after the pilot. The scope already shows the ID and the recipients.
  - scope-6 and scope-7, a hand-made commit-graph file and `GIT_DIR` in the environment: the plan says Trio trusts the checkout's `.git`. Until a real failure.
  - scope-8, two names that differ only in Unicode normalisation (NFC and NFD): with N3, after the pilot.
  - model-1, a reported model shaped like a credential, or named "unconfirmed"; a copy with a new mode labelled "added, mode …"; a stop that names review, model and effort when only one is wrong: cosmetic, until a real failure.

### Attack on the self-check's fixes

A second workflow attacked the self-check's fixes in four areas: the scan and `--only`, the profile, the count and names, and a critic of the docs and tests. A verifier checked each finding. All held, and none blocks the Mac pilot. Claude fixed what this round introduced and what remained of its own repairs. On Tue 22 Dec 2026 Ethan also asked for profile-1 now, since it is the same kind as scope-1.

| ID · severity | Finding | Repair | Check |
|---|---|---|---|
| profile-1 · medium | Common `never send` forms held nothing back, and nothing stopped: patterns split by spaces or `，`, a trailing `# note`, a leading `/`, `./` or `**/`, a trailing `/**`, a folder pattern with a wildcard | Patterns split on `,`, `，`, `、`, `;` and `；`. A space or `#` inside a pattern stops, and `?` stands for either. A leading `/`, `./` or `**/` and a trailing `/**` are dropped. That was meant only to widen patterns, but it narrowed three kinds of them (§ Round 3). Folder patterns take wildcards | t1 |
| profile-2 · medium | A key under a heading, a key with a list mark, bold or `=`, and a section other than Codex and Gemini were read as prose, so the setting did nothing | Each of these stops `project`, `prepare` and `ask`. The cost: duty prose that starts with a key, such as `- codex.review: no …`, also stops; a false stop is safe, a missed setting sends code against Ethan's choice | t1 |
| profile-3 · low | `##Gemini` and an indented heading were not read as headings | A heading is `##` and a word, with or without a space or indentation; `###` stays prose | t1 |
| profile-4 · low | After the self-check, the indented template stopped, with a hint that did not fit | Indentation is ignored | t1 |
| profile-5, critic2-3 · low | A profile byte that is not UTF-8 crashed the helper, and the profile was left open, so each suite run printed ResourceWarnings | Such a byte stops the helper, so `données/` cannot turn into a pattern that matches nothing. The profile is read and closed | t1 |
| profile-7 · low | A space before a quote kept the quote in the pattern | Spaces are stripped before quotes | t1 |
| scan-only-1 · low | Two sections whose header lines read alike, such as a rename and a deletion, shared one ID | The ID binds to the section's path in the list of files sent, not to its header line | t6 |
| critic2-2 · low | A numeral such as ①, Ⅻ or ² counted as a letter | Only letters count | t3 |
| critic2-4 · low | Three parts of the self-check had no failing check: double quotes, the pass message and `**COVERAGE**:` | Checks added | t1, t3 |
| critic2-7 · low | Under `--only`, a commit whose files in scope were all held back was reported as "every changed file was held back" | It says "every changed file in scope" | t5 |
| CN-01 · low | Round 2's heading rule, a colon or the line end right after the label, missed real headings such as `FINDINGS (2):`, `NO FINDINGS. …`, `## FINDINGS ##` and `FINDINGS -`. Such a review counted as "no answer outline", and Claude would not open it. The attack rated it medium, its verifier low: it fails closed, and the 12 real answers count | A heading is the label after any marks, then marks, spaces or a note such as `(2)` up to a colon or the line's end, or a stop such as `.` or `—` and a space. A15's ordinary text stays out: `FINDINGS.md`, `FINDINGS-old.md`, a sentence such as `FINDINGS follow below`. The attack's first fix took any mark after the label and let those in again; its verifier caught that. Claude also reads an answer not counted for its form, for leads only | t3 |
| CN-02 · low | `covered()` ran a regex per file on every coverage line, so `status` took over a second from about 1,000 files, and 9 s at 3,000 | Each line is first checked for the token as plain text | t3 |
| CN-03 · low | The heading regex took time that grew with the square of a run of blank or mark-only lines | A heading match stays on its own line | t3 |
| CN-04 · low | A long run of `*` in the coverage section took time that grew with its square, for each file | Fixed with CN-02, except on a line that holds the member's own token: 20,000 stars there take about 8 s | t3 |
| CN-05 · low | scope-3 also holds back real names with format characters, such as emoji joiners, ZWNJ in Persian, RLM and soft hyphens | Kept, since such a character can make `private/` miss its pattern while it looks the same. Claude reviews such a file itself from Git and names the character | — |

Recorded, not changed:
- profile-6, a key given twice: the last value holds, and `project` shows it. `never send` lines add up. The plan says so.
- critic2-1, under `--only`, a match in a file name: its line in the brief's file list moves when an earlier file is dropped, so its ID changes and the run stops again with the new ID. The plan says so.
- critic2-5, time rows that did not reproduce: the times below come from interleaved runs at low load, with their date. Times rise with load.
- critic2-6, `revert-each.py` counted any failure as a catch: it now counts a point only when its check fails at the intended assertion, and runs two points at a time. test_4's time bounds can fail under heavy load, for example with both interpreters at once; they are unchanged, so run the two suites one after the other.
- scan-only-2, a lone CR or another line separator in a file's text: § Limits that remain.
- Cosmetic, until a real failure: `--only /` is echoed as `--only ''`, and a stop counts a section's header as its line 1.
- CN-06, an `ask` whose named files are all held back still runs: part of A19, which stays before any real `/trio ask` with `--file`. scope-3 makes it more likely.
- CN-07, a `--file` name or a question that is not UTF-8 ends `ask` in a traceback and leaves an empty `run.json`: the same at `302d055`, and reachable only through the shell. After the pilot, with N3.
- CN-08, Python 3.9 and 3.11 ship different Unicode data: two Arabic marks, U+0890 and U+0891, are format characters on 3.11 only. Inherent.
- CN-09, Windows also reserves `COM¹` to `COM³` and `LPT¹` to `LPT³`: before the Windows visit, with A20.
- After CN-01, headings in forms the brief does not ask for, such as Title Case, translated or numbered headings, and a note after a coverage token, still count as no review, as at `302d055`. Claude reads such an answer for leads only, until a real failure shows the form.
- CN-10, a findings section such as `none` counts: the one-letter rule is A15's, so that a short Chinese conclusion counts, and Claude's step 6 judges substance.
- A status taken before `run` ends reports members still running as having no record: SKILL.md says to wait for the run. A torn attempt record would crash `status`: a 300-byte write, until a real failure.

Evidence, in `.audit/p1-repair2-2026-12-22/`:
- `adversarial2/`: each area's probes, findings and verdicts.
- `adversarial2/count-names-n5/`: the verifier's probes, rerun on the heading rule as committed: all 30 heading forms count, all 10 kinds of ordinary text stay out, no other verdict changes, and every hostile line takes at most 0.06 s.
- `revert-each.txt`, from `revert-each.py`: 60 repair points of round 2, the self-check and this attack round, each reverted on its own, each failing its check at the intended assertion. Two of the self-check's heading points are now inside CN-01's rule. One point puts back the attack's first CN-01 fix: the sentence case catches it.
- `new-tests-on-302d055.txt`: the final checks on `302d055`.
- `real-answer-replay.txt`: the 12 stored real answers get the same verdicts as in the round-2 replay.
- `timing.txt`: the interleaved suite times behind the table below.

What it cost, measured on Tue 22 Dec 2026 from 18:21: the two trees' suites interleaved, one run at a time, two rounds, at a five-minute load of 1.8 to 3.4 on 12 cores.

| | Round 1 (`302d055`) | Round 2, final |
|---|---|---|
| `skill/trio.py`, non-blank lines | 533 | 547, 22 % over the reference of 450 |
| `skill/SKILL.md`, lines | 127 | 129, within 150 |
| `tests/test_trio.py`, lines | 513 | 633 |
| Offline checks | 8 | 8 |
| Time on Python 3.11 | 13.0–13.2 s | 18.4–18.5 s |
| Time on Python 3.9 | 19.0–19.2 s | 26.4 s |

The attack round added one line to `trio.py`, the heading rule's second line; its other fixes changed lines in place. The 10 s figure stays a measured goal.

## Round 3 · Tue 22 Dec 2026, after the Mac pilot

Ethan: "现在修". A22 and A23 come from Codex's third review (`.audit/claude-verify-p1r3-reply-2026-12-22.md`), and U1 from the two real runs (`p1-record.md`). While repairing them, Claude compared the exclusion rule with both earlier versions and with Git's own ignore rules, and two workflows attacked the repair. That showed more gaps of the same kind: a pattern or a setting that does nothing, and nothing says so. Those in the lines under repair are repaired together.

| ID · severity | Finding | Repair | Check |
|---|---|---|---|
| A22 · high | `**/config/*.json` and `**/private/data/` held the path at the root only, so nested files were sent. Round 2's profile-1 lost the first; the second had never held a nested folder | What follows `**/` counts at the root and in every folder | t1, t5 |
| profile-8 · high | Brackets counted only as a set of letters, so `app/[id]/`, a Next.js route, held nothing. It held at `302d055`; profile-1 lost it. `app/[id]/*.[jt]sx` had never held, and since profile-1 `app/[user-id]/` ended the helper in a traceback on Python 3.9 | Each pair of brackets counts both ways, on its own. A backward range counts for nothing, on every Python version | t1, t5 |
| profile-9 · medium | A path with a wildcard that names a folder, such as `apps/*/private`, held none of its files without a trailing `/` | It holds them | t1 |
| profile-10 · low | `**/**`, `/**` and `**/` were cut down to an empty pattern, which held nothing | They hold what they name. `/` alone still holds nothing | t1 |
| profile-11 · medium | `private/**/*` missed the files directly in `private/`, and `a/**/b` missed `a/b` | An inner `/**/` also stands for no folder, as in Git | t1 |
| profile-12 · medium | Forms that Trio does not read held nothing, and nothing stopped: `*.{csv,tsv}`, `a\b`, `[a/, *.db]`, and Chinese marks as in `Client？Data/`, `*。csv` or `app/【id】/`. `data/[^_]*` held the opposite of what it says | Each stops, and the stop shows the line and says what to write | t1 |
| A23 · medium | A setting with a full-width `：` or `＝` under a heading was read as duty prose: it did nothing, and nothing stopped. So was a numbered one (`1. gemini.review: no`) and `gemini。review：no` | All of them stop | t1 |
| U1 · low | In both real runs Claude wrote the scope between two commands. The app kept that text out of sight, so Ethan did not see the scope before the run | When his request named the scope, Claude gives it in one short line and runs. Otherwise the turn ends with the whole scope and a question. The helper's last line says the same, and the report's scope line names the project folder and the recipients | t1, for the helper's line |

The attacks also found parts of the older code with no failing check: the same-content check inside folders, on the old side and in the parent commit, and patterns for a bracketed file name (`**/[id].tsx`). The code was right; t1 and t5 now cover them.

**U1, tried before it was accepted.** Fresh sessions followed the skill on the synthetic repository with stand-in clients, so nothing left the machine:

| Wording | Sessions | Before the run |
|---|---|---|
| `7a4827f` | 2, scope named | The scope in a condensed block, out of sight, in both |
| First repair: "in a message, before every run" | 2, scope named | The same in both, so it was dropped |
| Final: one short line, or the whole scope at the end of the turn | 6, scope named; one with Codex only, one an `ask` | One plain line of 64 to 87 characters in all six, with the right recipients |
| Final | 3, no commit named | Nothing started: the turn ended with the whole scope and one question in all three |

In the 2,596 messages with a command that Trio's sessions had written by then, text stayed as written up to about 195 characters in English and 95 in Chinese; 221 others were condensed. The two real runs' lines had 109 and 148. That is how this app and model behaved on Tue 22 Dec 2026, read from the session files, not from the screen. Another version may differ, so the report repeats the scope. In the first real use, on Wed 23 Dec 2026, the line was plain text again: 88 characters, 2 s before the run (`p1-record.md` § First real use).

**Left out on purpose.** Each holds nothing or stops, as described, until a real case shows it:
- **Silent, in `never send`:** a name typed composed and stored decomposed, or the other way round (`é`; with N3 and scope-8); a trailing full stop or a note in brackets (`private/（内部）`); a list in round brackets, or of one name in square ones (`[private]`); a pasted invisible character; an absolute path; a separator inside a name, unless `?` stands for it.
- **Silent, under a heading:** a setting after `①`, `a)`, `一、` or `- [x]` is read as prose. Only the first word of a heading counts, so text under `## Codex and Gemini` goes to Codex.
- **Stops, though it could be read:** a list whose first pattern has only marks before a full-width `：` or `＝`, such as `*：*.md`. Put another pattern first.
- **Narrower than `302d055`, and right:** `**/client*.csv` no longer holds `data/client/2026.csv`. Git's rule is the same.
- **One cure for the silent kinds,** not built: `project` could list the patterns that match no file. It would also list every pattern for files that Git ignores, so it waits for a pattern that fails in real use.

**Older faults found on the way, not repaired.** All three are the same at `302d055`:

| ID · severity | Fault | Cure | When |
|---|---|---|---|
| profile-13 · medium | An alias belongs to one folder. In a Git worktree, after the folder is renamed, or when the alias is set after a profile was saved, the profile no longer applies: `never send` and `review: no` are lost, and only the project ID in the scope shows it. scope-2 loses it by another way. The skill now warns of it | `prepare` says which profile it used, or that there is none, and the scope line passes it on | Before the first alias |
| profile-14 · medium | A short or misspelt key under a heading is read as prose: `review: no` under `## Gemini`, `never-send: private/`. Above the first heading both stop | To be chosen: ordinary duties also start with `Review:` | Before a profile is edited by hand |
| scope-9 · low | Git stops looking for edited copies when the new files times the files in the repository pass 1,000,000, or at a low `diff.renameLimit`, and Trio drops its warning. An edited copy of an excluded file is then sent | `-l0` in the diff call: 1 to 7 s in such a commit | Before a project of about 5,000 files |

Evidence, in `.audit/p1-repair3-2026-12-22/`:
- `final/run.sh` repeats every check below without a client; the logs are beside it.
- `new-checks-on-each-version.log`: the new expectations that each version misses. `7a4827f` misses 38 on Python 3.11 and 42 on 3.9; the repair misses none.
- `against-git-*.log`: 29,672 random patterns over real layouts, beside `git check-ignore`. Trio holds all 1.66 million paths that Git ignores. Sets with a backward range are left out: Git still counts the first letter of such a range.
- `random-*.log`: a million random pairs beside a matcher that a checking agent wrote from the plan's text alone. No difference, and nothing that `302d055` or `7a4827f` held is sent.
- `errors-*.log`: 12,000 random sets of letters, 11,331 of them different. Python 3.9 answers as 3.11 does, except for 41 contrived sets that end in a traceback, which sends nothing.
- `revert-*.log`: 33 repair points, each undone on its own and caught by its check, one of them on Python 3.9 only.
- `older-faults.log`: profile-13, profile-14 and scope-9 on three versions.
- `attack-1/` and `attack-2/`: the two workflows. The first reported 22 findings, of which 21 held; the second 13, of which 12 held.
- `u1/`: what the two real runs and the stand-in sessions showed before the run.

What it cost, measured on Tue 22 Dec 2026 from 23:17: the two trees' suites interleaved, one run at a time, two rounds.

| | Round 2, final (`7a4827f`) | Round 3 |
|---|---|---|
| `skill/trio.py`, non-blank lines | 547, accepted by Ethan | 554, 23 % over the reference of 450 |
| `skill/SKILL.md`, lines | 129 | 129, within 150 |
| `tests/test_trio.py`, lines | 633 | 671 |
| Offline checks | 8 | 8 |
| Time on Python 3.11 | 18.4–18.9 s | 18.4 s |
| Time on Python 3.9 | 26.2–26.5 s | 26.1–26.2 s |
| 20,000 paths against 20 patterns | 0.7 s; 0.9 s on 3.9 | 1.7 s; 2.4 s on 3.9 |

## Round 4 · Wed 23 Dec 2026: what Codex could reach (U2)

Ethan: "先补缺口". Claude found it while checking which open-source projects could supply the full flow (`.audit/oss-reuse-2026-12-23.md`): Model Crosscheck and Council both close these routes, and say why.

| ID · severity | Finding | Repair | Check |
|---|---|---|---|
| U2 · high | A read-only sandbox governs shell commands only. Under Trio's switches Codex kept the apps connected to Ethan's ChatGPT account (164 tools, among them ones that create and delete Google Calendar events), web search and its own agents. Instructions planted in a reviewed file could have used them. The smoke test of Mon 21 Dec asked for top-level tools only, so `plan.md` said "no MCP tool" | `command()` also passes `--ignore-rules`, `--disable apps`, `--disable plugins`, `--disable hooks`, `--no-subagents` and `web_search="disabled"` | t1, on the fake client's arguments; a new tools probe in `tools/smoke.py`, on the real one |

- **Past runs.** The logs of all nine runs with Codex show no call to an app, the web or an agent.
- **Not tried.** Whether such a call would have gone through under `approval_policy="never"`: a test would have touched Ethan's real calendar. Later the same day a synthetic MCP server showed that a tool not marked as read-only is refused under `never`, and Codex's source treats apps the same way. So creating or deleting an event would probably have been refused; reading, and the web, were the real exposure.
- **The review still works.** Codex alone, on the synthetic `c72eae7` with a temporary `TRIO_HOME`: complete, every key item found, 22 s and 3,251 tokens. The same commit took 5,159 on Tue 22 Dec with the apps' tools listed. That is one run each.
- **A renamed switch is safe.** Codex ends with `Unknown feature flag`, exit 1, and the member counts as failed.
- **agy, left as it is.** It has no connected app. Asked directly under Trio's switches, its `search_web` works and no tool opens a URL; under Trio's own prompt it declined to search. A query goes to Google, which already receives the material. A tool list for each run may close it (metaswarm's `--agent` file, not tried): with the full flow, or when a real case shows it.
- **Cost.** `skill/trio.py`: 554 to 555 non-blank lines. The suites take 19 s on 3.11 and 27 s on 3.9, as before. The checks with the real clients took 5,895 Codex tokens and 7 points of agy's weekly limit (41 % to 34 %).

Evidence, in `.audit/smoke-2026-12-23/`: `codex-tools-as-trio.*` (before), `codex-tools-closed.*` (the switches tried by hand), `agy-web*.out`, and `darwin-172550/` (the kit with the repaired helper: 8 of 8). The new probe's rule says `CHECK` for the old switches, and for a list of top-level tools only.
