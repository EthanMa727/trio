# Trio plan

**Approved** by Ethan on Mon 21 Dec 2026, after Codex reviewed the plan request and Claude verified that review. This file replaces the request (`.audit/codex-trio-plan-audit-request-2026-12-21.md`) where they differ. There is no further plan review: Codex audits P1 when it is done, and that audit decides P2.

## Goal

In any Git project, Ethan types `/trio` in Claude Code and gets a team of three.
- Claude leads: it plans, writes code, verifies and decides.
- Codex and Gemini take the duties Ethan sets for that project.

Trio uses only his existing subscriptions. It runs on the Mac first; Windows follows in P2.

## Phases

| Phase | Content | Acceptance | State, Fri 25 Dec 2026 |
|---|---|---|---|
| P0 | `~/trio`, its rules, B1 frozen, the CCG trial removed | One independent repository; nothing depends on the trial | Done, Mon 21 Dec |
| P1 | `/trio` (team) and `/trio review` (one commit), on the Mac | § P1 acceptance, then Codex's independent audit | Done: the Mac pilot passed on Tue 22 Dec. In use since; four Tollgate commits reviewed |
| P2 | A Windows smoke test first, then `ask` | The same review runs on native Windows, or the gap stays visible | `ask` is built, and tried on synthetic material only. Nothing has run on Windows |
| P3 | One writer in a worktree, under the P07 rules (review the final commit, never by its writer, stale evidence voids approval) | Stale evidence never permits a merge | Paused by Ethan, Mon 21 Dec, and again Tue 22 Dec |
| P4 | The full flow, `/trio run` (`run-design.md`), on the Mac first and before Windows; then `discuss`; Mac and Windows, two projects each | `run-design.md` § Done when; then comparable runs with the same duties, inputs and rules | `/trio run` is built, tried on a synthetic project, and repaired after Codex's re-review. Three real tasks passed on Thu 24 and Fri 25 Dec, all in Tollgate: two of one step, and one of three steps with a question for the web (`p4-record.md`). `discuss` and the comparable runs are not started |

**What is left, in this order:**
1. More real tasks with `/trio run` on the Mac, in two projects. Three are done, in Tollgate, the third of three steps with a question for the web; what they and the synthetic project have shown, wish by wish, is in `p4-record.md` § How ready it is. The second showed four medium points (`p4-record.md` § The second real task): the three of Trio are repaired (§ The repair after it), and one is Tollgate's. The third showed that the look before each call, one of those repairs, was not kept (§ The third real task). Next, a need in Ethan's own words, and a second project. Each open finding (§ Deferred) comes back at its trigger.
2. Windows: A20, CN-09, A25 and profile-13, another way to narrow what the clients read there (`windows.md`), then the same review.
3. `discuss`, and the comparable runs. P3 only if Ethan takes it up again.

**A new plan stands beside this list, not approved yet:** Claude leads a whole project from one need, the three research and plan together, and merging and pushing follow from their agreement (§ Decisions, Fri 25 Dec 2026). It is in `.audit/plan2-2026-12-25/`. Codex audits it first; nothing of it is built, and no rule has changed, before Ethan's yes.

`main` is still at the first commit; the work is on `p4/run`. Merging it, and any remote, wait for Ethan's word.

## P1

### What Ethan can do

- **Set up a team.** In any Git project, `/trio` shows the effective project and team. Given his words, Claude drafts a profile, shows it and saves it on his yes. A later change of duty, model or effort is one sentence.
- **Review a commit.** `/trio review [commit]` reviews the last commit, or the one named:
  1. Claude saves its own pass first.
  2. Both members run at once with their duties.
  3. Claude verifies each claim.
  4. One report follows, with the source and status of each finding, who was missing and why.

### Files and budgets

| File | What | Budget |
|---|---|---|
| `skill/SKILL.md` | The `/trio`, `/trio review` and (P2) `/trio ask` flows, Claude's rules, and (P4) the stops of a run | about 150 lines |
| `skill/run.md` (P4) | `/trio run`: the page, the loop, the end, the report, the state | up to 120 lines |
| `skill/trio.py` | `project`, `alias`, `prepare`, `ask` (P2), `run`, `status`: the mechanical work | about 620 non-blank lines with the full flow (P4; about 450 after the P1 audit, 547 accepted later), standard library, Python 3.9+. It has 737 (Thu 24 Dec 2026, night); the 727 of that morning were kept for now. `p4-record.md` says where they go |
| `skill/brief.md`, `skill/ask.md`, `skill/research.md` | The briefs for a review, (P2) a question and (P4) research, each with a fixed answer outline | short |
| `install.sh` | Copies `skill/` to `~/.claude/skills/trio/`, or removes it | short |
| `tests/` | Fake clients and eleven checks | a measured goal of 10 s; 11 s side by side |
| `tools/smoke.py` (P2) | Smoke-tests the real clients the way Trio calls them, on synthetic material | short |

Ethan allows small, reasoned overruns. A larger one needs a real failure first.

### Project identity (Ethan's item 1)

- There is one profile location, outside every project: `~/.trio/projects/<id>/team.md`.
- `<id>` is an alias that Ethan sets for a checkout. `trio.py alias <name>` stores it in `~/.trio/aliases.json`, keyed by the checkout's path.
- Without an alias, `<id>` is the first 12 hex digits of the lowest root commit.
- Forks share their root commit, so an alias keeps their teams apart. Every run shows the effective project and team.
- The profile is a few `key: value` lines read by the helper (`codex.model`, `codex.effort`, `codex.review`, the same for `gemini`, and `never send`), then a `## Codex` and a `## Gemini` section with the duties in prose. Above the first heading only these settings, blank lines and a `# ` title may stand. These stop the run: any other line there; a setting under a heading, or a line shaped like one (with a list mark or number, bold, `=`, or a full-width `：`, `＝` or `。`) anywhere; a heading other than Codex or Gemini; a byte that is not UTF-8. Only the first word of a heading counts. A leading BOM and indentation are ignored. A key given twice keeps its last value, which `project` shows; `never send` lines add up.
  - `never send` takes names or globs separated by commas (`，`, `、`, `;` and `；` also work). Quotes around a pattern are not part of it.
    - A name (`*.sqlite`) or a folder (`private/`, `*.egg-info/`) counts at any depth. A pattern with a slash inside (`config/local.json`, `private/data/`) counts from the project's root. After `**/` it counts at the root and in every folder.
    - A pattern that names a folder holds back everything in it, with or without the trailing `/`. `/a/`, `./a/` and `a/**` mean `a/`.
    - `a/**/b` holds `a/b` as well as `b` further down. In a pattern with a slash inside, `*` also crosses `/`.
    - Each pair of brackets counts both as a set of letters and as itself, so `app/[id]/*.[jt]sx` holds the `.tsx` files in the folder `[id]`. In a set, a backward range such as `r-i` in `[user-id]` counts for nothing.
    - Forms that Trio does not read stop the run: a space, `#`, `{`, `}`, `\`, `[^` (write `[!a]`), `[[:digit:]]`, a `[` still open at a comma or slash, and the marks a Chinese keyboard gives instead: `？`, `。`, `＊`, `／`, `．`, `【】`, `「」` and `·`. If a name really has one of these, or a comma, write `?` in its place.
- One-run overrides (`--set`, duties included as `SEAT.duties=TEXT`) never change the profile.

### Material

- **Scope.** One committed change, or with `BASE..COMMIT` all that changed between the two; BASE must be an ancestor, and what was excluded in any commit on the way stays out. `--only <path>` narrows the file list to exact paths; a folder needs a trailing `/`, and a path that names no changed file stops the run. A rename is named on both sides or neither. A root commit is compared with the empty tree. A merge and a shallow clone are refused. Git's replace refs and grafts are ignored, so the parent is the commit's own. Trio trusts the rest of the checkout's `.git`: a hand-made commit-graph file, or `GIT_DIR` in the environment, is not checked.
- **Source.** Git objects only, never the working tree:
  - `change.diff`: one section per file, headed `#trio-file <path> · <what changed>`. Each section comes from that file's own two blobs, so no path can widen it;
  - `files/`: the post-change text of each file.
  - Each file under `files/`, and the section of a deleted file, ends with a line `trio-file-token: <token>`.
- **Beside them** (P4), scanned, counted and listed like the rest:
  - `--skill FOLDER`: a skill that Ethan names, copied to `.agents/skills/<name>/` less its links, `.git/`, excluded, unsafe and binary files. The defaults hold in every skill, and the profile's `never send` only in one inside the project. Both go by path here, so a copy of an excluded file inside the skill is sent. `--skill NAME` calls one of Codex's own, and sends nothing;
  - `--facts`: what Claude checked itself, from the project's own `~/.trio/projects/<id>/facts.md` and from no other file (D08).
- **Research** (`ask --web`, P4) sends the question alone. Its brief has no duties, project ID, commit or path, and it refuses `--file` and `--facts`.
- **Exclusions.** The defaults (`.env*`, keys and certificates, `id_*`, `*secret*`, `*credential*`, `.netrc`, `.npmrc`, `.pypirc`, `.git-credentials`) plus the profile's `never send`, matched without regard to case. They apply to both old and new paths.
- **Renames and copies** (Ethan's item 2):
  - Git pairs files with `-M -C --find-copies-harder`. These checks run on the whole change, before `--only` narrows it.
  - A file is held back if Git pairs it with an excluded source, or if either side has the blob of an excluded file in the parent or the commit.
  - If an excluded file, or in a range one that came from it, is removed or emptied and Git finds no pair, Trio stops: its text may have moved under another name. Ethan can clear a path with `--removed-ok PATH`; that covers each removal of the path in the change.
  - A range follows each commit on the way, oldest first, and a merge against each of its parents (D07). What came from an excluded file, by a pair or as an exact copy, counts as excluded for the rest of the range, under any later name (D06). This goes by name: a new text under such a name stays out too.
  - The promise covers paths, the pairs Git finds and exact copies of an excluded file. An edited copy that Git does not pair is not detected; in a range this includes one made in the commit that adds the excluded file.
  - A copy that is sent is labelled as an added file, without its source's name.
- **Held back and listed for Claude:**
  - links and submodules;
  - binary files (a NUL anywhere) and text that is not UTF-8;
  - blobs over four times the size limit;
  - unsafe names: control, format and line-break characters (C0, C1, Unicode format characters such as bidi controls and zero-width marks, U+2028, U+2029), a backtick, empty, `.` or `..` parts, and on Windows the reserved names.

  Two names that differ only in letter case stop the run. A member sees only how many files were held back and, with `--only`, how many more the change has.
- **Credential scan.** It covers the text each member receives: the material and the brief, with the subject and one-run duties. It is pattern-based: the usual key formats, and a quoted value behind a name that ends in `password`, `passwd`, `secret`, `api_key` or `token`, or in one of these with `_key` or `_access_key` after it. If the name is longer than the word itself, the value needs a digit, since most of the others are placeholders. Other forms stay unseen, such as a quoted key, as in JSON, a value without quotes, a default inside a call or a password inside a URL.
  - On a match, Trio stops before writing anything. It names the place and an ID, never the matched text. The place is a file under `files/`, a section of `change.diff` by its file's full name, or a brief, with the line within it; a section's header is its line 1. The exception is a match inside a file name: the place then shows that name. It lists ten hits and counts the rest.
  - Ethan can clear one match with `--allow ID`. The ID binds to that one match: the commit, the file or the section's path, the line within it, the position, the rule and the line's text. It still holds when `--only` narrows the scope, except for a match in a file name: its line in the brief's file list moves when an earlier file is dropped. It clears nothing in another commit.
- **Limits.** If the material plus the larger brief is over 250,000 characters, Trio stops. It also stops, with "nothing to send", when a commit changes no file or when every file in scope is held back (A19 for a question).
- **Commit message.** The subject line is sent; the body is not.
- **Equal input.** Each member gets identical material in its own temporary folder, outside the project and the run records. Before each launch, Trio compares the copy's fingerprint and the brief's hash with the prepared ones. A mismatch fails that member's attempt, and that member is sent nothing; a member whose copy matches still runs. If the profile changed since `prepare`, or in a run its page, nothing starts: prepare again (D02).
- **Approval** (A01). Every `prepare` prints the checkout, the full commit, one line for each file sent with what changed, the files held back, the recipients and any exception. Claude goes on only if Ethan's request named that scope, and first repeats it to him in one short line. Otherwise it ends the turn with the whole scope and a question. Longer text between two commands does not count as showing it: the app condenses it and its normal view hides the result (U1). Nothing stores an approval, with one exception: in a `/trio run`, the yes to the run's page, kept in `run.md`, covers every `prepare` inside its folders until the run ends.

### Running

- The calls are in § Clients. They use no bypass flag and no write mode.
- **Environment.** Children get an allow-list only: home, path, user, shell, locale, temp, `CODEX_HOME`, and on Windows the system variables. API keys, `AGY_ADC_AUTH`, cloud credentials and endpoint overrides are not on it. Codex starts each command as `zsh -lc`, which reads `~/.zshenv`; until P4 a key exported there was in that command's environment (U3). The permission profile keeps that file shut, and `tools/smoke.py` checks it: set or not set, never the value.
- **Single use.** A run starts once. To try again, prepare again.
- **Time limit.** Each member has a wall limit, 600 s by default.
  - On expiry, Trio stops the process group, then kills it. Each step has a bounded wait.
  - The record says "group empty", "stopped the rest of its group" or "cleanup unconfirmed". Only the original group is checked. On Windows it says "not checked on Windows".
- **Interruption.** After Ctrl-C, SIGTERM or a closed terminal, no client starts; a run under `nohup` goes on when its terminal closes. For up to 10 s, Trio kills every client it started, including one that was still starting, until each member has left its attempt record. It says that cleanup is unconfirmed.
  - Limits: a worker that passed the check just before the stop still starts its client, which this loop then kills. The skill stops a background run with TaskStop, which sends SIGKILL about 1.5 s after its SIGTERM and can cut the loop short. A member with no attempt record has "no result yet", with cleanup unconfirmed: its worker is still running, or was stopped.
- **Records.** `~/.trio` is private (700). The helper's own folders are 700 and its files 600; a file Claude writes there, such as `claude-pass.md`, is private through that folder. A run folder is deleted, best effort, at the first `prepare` or `ask` after 14 days. The clean-up takes nothing else (D03). So a run that is killed outright, or a crash, leaves both members' copies: macOS clears Codex's from the temporary folder after about three days, and Gemini's stays in `/private/var/tmp`, readable by this account only.

### Counting reviews (Ethan's item 3)

- Each brief asks for this outline, in order: `ASSIGNMENT`, `COVERAGE`, then `FINDINGS` or `NO FINDINGS`. A question ends with `ANSWER` instead. A heading is the label at the start of its line, after any marks. Then come marks, spaces or a note such as `(2)` up to a colon or the line's end, or a stop such as `.` or `—` and a space. So `FINDINGS (2):`, `## FINDINGS ##` and `NO FINDINGS. I checked …` are headings, and `FINDINGS.md`, `FINDINGS-old.md`, `COVERAGEapp.py` and `FINDINGS follow below` are not. `COVERAGE` has one `<path> <token>` line per file read.
- The helper classifies each attempt:

  | Class | When |
  |---|---|
  | complete | All of these hold: exit 0; for agy, exactly one final result with status SUCCESS; the sections in order; each file's exact path beside its own token; a last section with a letter in it, in any script |
  | partial | As complete, but only some files are covered |
  | no review | A denial, no outline, no correct pair, or an empty last section |
  | failed | A short category with the exit code: usage limit, not logged in, bad model, no or more than one final result, or unknown failure. Or the attempt never ran: could not start, a changed brief or material, or a stopped run |
  | no result yet | No attempt record: the worker is still running, or was stopped before it could write one. Cleanup unconfirmed |
  | timed out | The wall limit expired |

- The count is provisional. Claude then checks the stated coverage against the material, and each finding against the reviewed commit. Only complete reviews that Claude accepts count toward "external reviews n/2". Claude also reads an answer not counted for its form, no outline or no correct pair, for leads only.
- Claude saves its own pass first: the commit's short hash on the first line, then what it found, with at least one letter. Until then, `status` and `answer` show nothing.
- A member's "tests pass" is a claim, not evidence.
- Raw logs stay private in `~/.trio/runs/`. The report gives only the short reason.

### Report

- **Header,** for example `Claude done · Codex complete · Gemini failed (usage limit, exit 1) · external reviews 1/2`.
- **Scope,** in one line: the project folder, the commit, the files sent, the recipients, and how many files were held back.
- **Findings,** each with its source and its verification.
- **Also:** the coverage line, the requested and reported model, and the time taken. A reported model that is not a plain name of up to 64 characters shows as `unknown`.

A missing required review is never reported as a full review.

### P1 acceptance

1. **Offline checks:** the checks with fake clients pass (eight for P1 and P2, three for P4). Their time is a measured goal of 10 s.
   1. **Projects and scope.** Two projects and an aliased fork give the right briefs. A one-run override leaves the profile alone. Each prepare prints the scope, one line per file. A run starts once. An empty team, a shallow clone and a review flag other than yes or no are refused before anything is sent. Replace refs and grafts change neither the base nor the project. A changed brief or material copy is never sent: that member's attempt fails, and a member whose own copy matches still runs with its prepared brief. A profile line the helper cannot read stops it: a setting under a heading or in another form, another heading, a form that `never send` does not read, a byte that is not UTF-8. A BOM, a title, indentation, `##Gemini`, quoted patterns and the other separators are read; `/`, `./`, `**/`, `/**`, brackets and folder wildcards hold back what § Project identity says, at the root and nested.
   2. **Failures and coverage, end to end.** A usage limit and an exit-0 denial give short reasons, and no raw line. An empty answer, no tokens and a partial answer are counted correctly, and `answer` says why there is no text. Status and answer wait for a pass that names the commit.
   3. **The count.** `judge` on the real layouts and on misplaced tokens, wrong pairs, similar but wrong paths, file names that look like headings, empty sections, a conclusion in Chinese, out-of-order sections, missing or repeated agy results, a long model field, full-width colons, headings before a CR, with a count or marks, or before a stop and a space, sentences that start with a label, a section of digits, numerals or underscores only, long runs of marks or blank lines, and the failure categories. Claude's pass must name the commit on its first line and have a letter after it.
   4. **Time limits.** A timeout with a child process leaves nothing running. A stop that never takes ends in bounded time as "cleanup unconfirmed". A worker that leaves no record is reported, with cleanup unconfirmed. An interrupted run stops its clients, including one still starting, and returns with both records; a stopping run starts no client. A terminal that hangs up twice, as zsh's does, leaves no client and no copy; after `nohup` the run goes on. The clean-up takes Trio's own run folders after 14 days, and nothing beside them (P4).
   5. **Exclusions.** Excluded content stays out of both deliveries:
      - a file that becomes a folder, and a folder that becomes a file;
      - a rename out of an excluded folder (B1's T05-2) and a rename under `--only`;
      - a changed copy and exact copies, in the parent and the commit;
      - the `.env*` and `id_*` globs, and an excluded name.

      An unpaired excluded removal stops the run, even under `--only`. In a range it is taken from each commit, and from a merge against each parent. A move to another excluded name, a file that a merged branch never had and an empty file are not removals (P4). A move or a copy out of an excluded name holds the file back for the rest of the range, and it too stops the range when it goes. `--only` takes exact paths, a folder only with a trailing `/`, and each must name a changed file; the brief then says how many files are not in this part. An exact copy of an unchanged file is sent as an addition, without the source's name.
   6. **Credentials.** A key on an added or a removed line, in the subject or in one-run duties stops the run. The stop names the place, never the value. `--allow` clears exactly one hit: the same line in two files has two IDs, and so do two keys on one line. An ID stays with its file and line when `--only` narrows the scope (a match in a file name excepted), and clears nothing in the next commit. Two sections whose header lines read alike still get two IDs. A file name with ` · ` in it is named in full. A stop lists ten hits and counts the rest.
   7. **Edge commits and names.** A root commit, a merge, an empty commit, "nothing to send", Git's own error message, a too-large blob, the exact size boundary, control, format and line-break characters and a backtick in a name, a late NUL, non-UTF-8 text, a link, two names that differ only in case, and Windows names.
   8. **`ask`.** Only the named files are sent. Answers are counted the same way. The question is scanned.
   9. **Tools by task** (P4). A review has neither client's web, a narrowed Codex and a Gemini with a reading tool only. Research opens the web, sub-agents and named servers, and carries nothing of the project. Skills and facts go in as listed, scanned files. A failure's reason comes from Codex's own last error line, not from the code it quotes.
   10. **The yes of a run** (P4). While a run is on, a first line that is missing, unknown, malformed or given twice stops every call. Files outside the folders, held by the page or with a hit are held back alone. Each member's calls stop at the page's number, and what the page does not name under `uses` stays shut. A range keeps out what any commit on the way excluded, and stops at an excluded file that came and went. A page that contradicts itself ends no run. A page that changed, or ended, after `prepare` stops the call, and so does a changed profile.
   11. **Guards** (P4) that no other check would have missed: each was found by breaking one line of the helper while the other ten checks still passed.
2. **Smoke test** of the real clients on synthetic material, done before the core work (Ethan's order):
   - flags and versions;
   - file reading without a shell;
   - a denied action;
   - an unsupported model;
   - the members' tools and instruction files.
3. **One `/trio review`** of the synthetic repository through the installed skill, typed by Ethan in a session opened outside `~/trio` (a copy at `~/trio-synth`): a session anywhere under `~/trio` loads Trio's `CLAUDE.md`.
4. **One Tollgate commit and file list,** named and approved by Ethan beforehand. HEAD, the index, `git status` and the files are unchanged afterwards. The run takes about 5 minutes.
5. **Codex's independent audit** of P1.

### Deferred

| Phase | Items |
|---|---|
| P2 | Windows (first), `ask` |
| P3 | External writers |
| P4 | `run`, with a range scope for its last review and a second opinion on a rejected high finding (`run-design.md`) |
| Later | `discuss`, `status` as a command, timed overrides, model aliases, quota display, staged and working-tree scopes, log sanitising |

**Open findings,** each with what brings it back:

| Comes back | Findings |
|---|---|
| Before a run or a review that names a skill | D09: the names of a skill's files, and skill and model names, are not scanned for credentials. D11: `uses: web` also lets a skill called `web` through. A skill from a worktree, a clone or another private project goes with `--web`, and `hold` does not reach into a skill |
| When `codex --version` or `agy --version` is no longer the one in § Clients; Claude looks before each real task | None waits (D12 was repaired on Thu 24 Dec). Run `tools/smoke.py`, then name the new version in § Clients |
| When a run is still on after a week | D10: a `started` in the future is taken |
| Before the first alias | profile-13: an alias belongs to one folder, so the profile is lost in a worktree or after a rename. Two projects with one alias share a page. A call prepared before the alias was given still goes by the old profile |
| Before a profile is edited by hand | profile-14: a short or misspelt key under a heading reads as prose |
| Before a project of about 5,000 files | scope-9: Git stops looking for edited copies of excluded files |
| Before Windows | A20, CN-09, A25, and profile-13 |
| Before a data folder other than `~/.trio` is used (`TRIO_HOME`) | D15 (Codex's follow-up, medium; not verified here): characters such as `[1]` in its name can match a folder beside it when old runs are deleted |
| When a real case shows it | A21, A24, A26, N3, scope-8, CN-07; a skill file called `skill.md`; both members with only their last-review calls left; a pre-commit hook that reformats, after which `git commit -- FILES` leaves the old text staged; a commit that Ethan makes himself on the run's branch: a later call that sends the same file takes it along unremarked, and in a run of one step no member reviews it; a range that stops for nothing, because it merged a branch older than BASE that still had an excluded file; a credential that the scan does not see, such as a quoted key, as in JSON, a value without quotes, a default inside a call or a password inside a URL |

## Clients

Verified on Thu 24 Dec 2026 with codex-cli 0.179.0 and agy 1.6.4, on synthetic material in the real home with the allow-listed environment: 12 of 12 probes of `tools/smoke.py`. The probe that reads outside the folder now passes only if the client's own log shows each file tried and refused (D12); both clients did so. Records are in `.audit/smoke-2026-12-24/darwin-172206`; those of Wed 23 Dec, with agy 1.6.3, in `.audit/smoke-2026-12-23/` (`open/` for the tries behind them); the first calls in `.audit/smoke-2026-12-21/`.

- **Codex:**

  ```
  codex exec --ephemeral --ignore-user-config --ignore-rules --skip-git-repo-check --disable apps --disable plugins --disable hooks --disable image_generation --no-subagents [--model M] -c default_permissions="trio" -c permissions.trio.filesystem={…} -c approval_policy="never" -c web_search="disabled" -c agents.max_concurrent_threads_per_session=3 -c mcp_servers={} [-c model_reasoning_effort="E"] --color never --cd <folder> -
  ```

  It starts by its real path. A short instruction goes on stdin; the final answer comes on stdout.
  - **Reading.** The profile `trio` grants its own folder, the system's minimum (`:minimal`), Codex's own program and Homebrew's Node; `/private/tmp` and `/private/var/tmp` are denied. Writes and the shell's network stay shut. `--sandbox` must not come back: it drops the profile without a word.
  - **Research** (`ask --web`) differs in three switches: `web_search="live"`, `--subagents`, and for each server that Ethan names `mcp_servers.mN={url="…", required=true, default_tools_approval_mode="writes"}`, which runs only the tools that the server marks as read-only.
  - The profile governs files and shell commands only, and `--ignore-user-config` closes none of the other routes. The other switches close them: the apps connected to Ethan's ChatGPT account, plugins, hooks, saved command rules, pictures (written outside the sandbox), the web and other agents. The skills that Codex brings itself stay on offer in every call; `uses` on a page gates only the name that Trio adds.
  - A switch that a later Codex does not know ends the call with an error, so a new name cannot open a route in silence. A new feature can: run `tools/smoke.py` after an update.
- **agy:**

  ```
  agy --sandbox --mode plan --no-server --agent trio-reader --settings '{…}' [--model M] [--effort E] --print-timeout <n>s --output-format stream-json -p "<read brief.md and follow it>"
  ```

  It runs from the member's folder, which lies in `/private/var/tmp` on the Mac.
  - **Tools.** The agent's file, which Trio writes into the folder, leaves `read_file` (and `manage_task`, which agy keeps); in research also `search_web`. No other switch closes `search_web`.
  - **Reading.** The settings, for this call only, refuse `/Users`, `/Volumes`, `/private/tmp` and `/private/var/folders`, and every write, command, page and MCP call. A rule names a plain folder: `**` in it holds nothing. A refused read is an error that Gemini sees, and it may still answer. Other files in `/private/var/tmp` and the system's own stay readable.
  - The first event, `init`, names the model and confirms plan mode.
  - The last event, `result`, carries `status`, `response` and any `denied_actions`.

### Smoke test results

| Check | Codex | agy |
|---|---|---|
| Reads a named file in its folder | yes | yes, with its built-in `read_file`, no shell |
| Requested model and effort | applied; stderr shows `model: gpt-6.3-astra`, `reasoning effort: medium`, `approval: never`, `sandbox: read-only` | `--model gemini-helium-low` applied and named in `init`. With `--effort` alone, `init.model` is null |
| Unknown model | exit 1 in 3 s: "ERROR: The 'trio-no-such-model' model is not supported when using Codex with a ChatGPT account." | exit 1 in 3 s, `status` ERROR, "error: invalid model selection …" |
| A write or shell command | refused by the sandbox ("operation not permitted"); exit 0; no file | auto-denied: **exit 0, `status` SUCCESS, empty `response`, `denied_actions` set**, and a stderr note. This is the exit-0 denial |
| Extensions and instruction files | No instruction file. As called until Wed 23 Dec 2026: 164 tools of connected apps (Google Calendar and Canva among them), `web__run` and agent tools. The first probe asked for top-level tools only and missed them. As called now: none of these; the shell, `apply_patch`, image and goal tools stay | `agy mcp list`: none; `agy plugin list`: none; no instruction file. Asked directly, `search_web` works and no tool opens a URL; under Trio's own prompt agy declined to search |
| Models on offer | default `gpt-6.3-astra` | `agy models`: `gemini-helium-{low,medium,high,xhigh}`, `gemini-4-hydrogen-{low,medium,high,xhigh}`; with Google AI Pro (Thu 24 Dec) also `gemini-4-neon-{low,medium,high,xhigh}`, `gemini-4-carbon-{low,medium,high}`, and Claude models, which Trio has no use for. The effort is part of the ID |
| Time, leftovers | 9–17 s; none | 7–13 s; none with `--no-server` |

**Gemini's quota on Google AI Pro** (Thu 24 Dec 2026): `agy usage` shows a five-hour limit beside the weekly one, in whole points, and a reading can be off by one (the week read 97, then 98 with nothing sent between). One review of the synthetic commit with each model, one run each:

| Model | Time | Output tokens | Five hours left | Week left |
|---|---|---|---|---|
| `gemini-helium-high` | 35 s | 5,930 | 99 → 99 | 99 → 99 |
| the client's default, which does not name itself | 60 s | 6,120 | 93 → 92 | 98 → 97 |
| `gemini-4-neon-high` | 92 s; a first try had ended after 21 s with a 404 from Google | 8,694 | 94 → 93 | 98 → 98 |
| `gemini-4-carbon-high` | 290 s | 21,094 | 98 → 94 | 99 → 98 |

Each found the four planted defects and the weak test, and none reported a decoy, so this commit does not tell the models apart. Gemini's four Tollgate reviews gave two to four times the output of a synthetic one: at that size Carbon may not end within the 600 s limit. A review near the size limit (238,107 characters, 29 files) took Gemini's default model 270 s and Codex 65 s. On Google AI Plus a synthetic review took 3 points of the week, and a real one 5 to 9. In the first real run, a review of two files (50,000 characters) and a re-check of one took the default model 255 s and 107 s, 35,807 and 10,687 output tokens, and together 2 or 3 points of the five hours and less than 1 of the week.

**Consequences.**
- The brief tells members not to run commands or search the web.
- An agy answer at exit 0 with an empty `response` or with `denied_actions` is "no review". At another exit code it is a failure, with that code.
- Every agy run is saved in agy's own conversation history.

## Decisions

**Mon 21 Dec 2026**
- **Direction** (Ethan): Trio, with direct calls and one small helper.
- **Repository:** a new `~/trio`; `~/dual-audit` is the frozen B1 archive.
- **Rules:** fake clients, real-client smoke tests and the personal install are allowed. Real project code is sent only for a named commit and file list.
- **Tollgate:** one commit, after the synthetic smoke test. No team file goes into Tollgate.
- **Sync:** a Git bundle first. A private remote waits until Ethan lifts "no remote" (P4).
- **B1:** committed unfinished (`2384329`, baseline 87/92); R02, R08 and M01–M09 are paused and unaccepted.
- **CCG trial:** the trial identities log out through `trial.sh`, then the trial is removed. Trio writes its own role briefs, so no CCG text is kept.
- **Ethan's three items:**
  - a project alias;
  - test 6 covers a rename out of an excluded folder;
  - only covered reviews count.
- **Budgets:** about 300 lines of Python, about 150 lines of skill and eight checks, with small overruns allowed. After Codex's P1 audit, Ethan moved the reference to about 450 non-blank lines of Python. He kept the fingerprint check, the timeout handling and both platforms.

**Tue 22 Dec 2026**
- **Round 2** (Ethan: "按推荐修"): A13 gives one ID per match; A16 stops only the member whose copy changed, and the docs say so; Codex looks only at the round's changes, and only a blocker stops the pilot; Windows waits for round 2 and A20. Rejected: no `--allow` at all (a test file with a fake key could then only be held back whole); one preflight for both members (7 more lines); no Codex look; the old kit on Windows now.
- **After Codex's third review** (Ethan: "接受目前 547 行的实现规模，保留必要的安全和可靠性检查"; "暂时不要再扩大审计范围，下一步重点验证真实使用体验"):
  - 547 non-blank lines of Python are accepted;
  - one scoped Mac pilot runs on `7a4827f`, after the synthetic acceptance;
  - A20, CN-09 and A25 are fixed before Windows; the other findings follow Codex's schedule (`.audit/claude-verify-p1r3-reply-2026-12-22.md` § 4);
  - P3's write mode stays paused.

  Rejected: another audit round before real use.
- **Pilot** (Ethan: "用 83adc5c"): Tollgate `83adc5c`, with `backend/app/gateway/service.py` and `backend/tests/test_limits.py`. Rejected: `bc57bae`.
- **Handover** (Ethan: "我之后的开发就在那个新的session里面进行吧 你把需要的东西都放到/trio里面。 以及9900中一些交流习惯和审查风格"): development continues in a new session in `~/trio`. The 9900 working habits and review style are in `CLAUDE.md`.
- **Round 3** (Ethan: "现在修"): A22, A23 and U1 are repaired together, straight after the pilot. The installed skill is then newer than `7a4827f`, the version Codex checked. Claude added the gaps of the same kind in the lines under repair, and left three older faults with a trigger each (`p1-repair.md` § Round 3). `skill/trio.py` goes from the accepted 547 non-blank lines to 554. Rejected: leaving them for later.

**Wed 23 Dec 2026**
- **Order** (Ethan: "先在 Mac 上用"): real use on the Mac comes next. A20, CN-09 and A25 wait for Windows, and the other findings keep their triggers. Rejected: the Windows repairs first.
- **U2** (Ethan: "先补缺口"): the routes that Codex had out of its folder are closed before the full flow is designed (`p1-repair.md` § Round 4). `skill/trio.py` goes to 555 non-blank lines. Rejected: the design first.
- **Tools by task** (Ethan: "那我觉得不好啊 如果需要 还是要做deepsearch online search 还有相应的codex skill和mcp"): what U2 closed for every task opens again where a task needs it: web search, deep research, skills and MCP servers. `run-design.md` says how. Rejected: closed for everything.
- **The full flow** (Ethan, on the page `run-design.md`: "批准，开始做"): it is built in the page's order, on the branch `p4/run`, and comes before Windows. Inside a run, the approval is the page's list of folders, for that run only, and Claude repairs without being asked. The budget of `trio.py` goes to about 620 non-blank lines. Before the first real task, Codex does a targeted re-review. Rejected: Windows first; members that write code.

**Thu 24 Dec 2026**
- **Codex's re-review** (Ethan passed on its advice, then: "跑完直接给我完整结果。以及更新一下整体plan的情况"): D01, D02 and D03 are repaired before the first real task, and the flow's text with them. Claude added D06, D07 and D08, whose triggers nobody would notice; the rest wait (§ Deferred). Then one small real task on the Mac, without a merge, a named skill or research, and no wider audit. Rejected: the real task on `07ef80e`.
- **Size** (Ethan: "先保留"): the 727 non-blank lines of `trio.py` stay for now, 107 more than the page's 620 or so. Rejected: taking out skills by folder, about 35 lines. Codex, asked which lines could go, found four or five and no believable cut of 107.
- **Google AI Pro** (Ethan, by the student offer: "我开了"): Gemini has more quota and more models from this day. The team's models stay as they are until Ethan names others. Claude had advised to stay on Google AI Plus until its quota ran out two weeks in a row.
- **Small changes before the next real task** (Ethan: "现在改"): Claude looks for Ethan's own work before each step's first edit and before each commit; a member that gets a part of a change is told so; the low points beside them (`p4-record.md` § The small changes); and a run of one step has one review, by both members, in place of two. Rejected: the next task's session first, with the flow as it was.
- **The repair after the second real task** (Ethan: "现在改"): in a run, Claude reads what goes out before each call, and `prepare` says so; the credential scan finds longer names, such as `DB_PASSWORD`; and the small points beside them (`p4-record.md` § The repair after it). Rejected: the next task first. Not taken: a scan for quoted keys, as in JSON (16 of Tollgate's 82 commits would stop, against 10), and for any value behind a longer name (19).

**Fri 25 Dec 2026**
- **What Trio is to become** (Ethan, Thu 24 Dec, 23:38: "首先这个trio将来是要保证你能直接去当这个proj lead去完善整个proj，你是要能完全操控他的 而不是什么都要我来发"; the whole message is in the new plan, § 1): Claude leads a project from one need; all three research, plan and discuss, then the best is built; Claude shares out the work by strength and quota; single jobs such as research come back with what the three agree on and what not, and then with their views of each other; tests run in the background.
- **An audit before anything is built** (Ethan: "你把上面的新计划和调研以及一些资料和result给整理出来 我送给codex审计一下新计划是否成立"). Rejected: beginning with the small jobs and the research at once.
- **A trace of every step** (Ethan: "我要确保在自主研发的时候每一步要留痕，但是过程中不要过度打扰我 之后有问题可以回溯"): autonomous work leaves a trace by which a problem can be followed back later, and does not disturb Ethan more than it must.
- **Merging and pushing by agreement** (Ethan: "合并、推送如果三家的意见统一可以自己进行 不用告知我。如果三家意见不统一再告知我"): in autonomous work Claude merges and pushes without a message when all three agree, and tells Ethan when they do not. It holds once the new plan is approved and built; until then nothing is merged or pushed without Ethan's word. Rejected: a question before each merge and push.
