# Trio plan

**Approved** by Ethan on Mon 21 Dec 2026, after Codex reviewed the plan request and Claude verified that review. This file replaces the request (`.audit/codex-trio-plan-audit-request-2026-12-21.md`) where they differ. There is no further plan review: Codex audits P1 when it is done, and that audit decides P2.

## Goal

In any Git project, Ethan types `/trio` in Claude Code and gets a team of three.
- Claude leads: it plans, writes code, verifies and decides.
- Codex and Gemini take the duties Ethan sets for that project.

Trio uses only his existing subscriptions. It runs on the Mac first; Windows follows in P2.

## Phases

| Phase | Content | Acceptance |
|---|---|---|
| P0 | `~/trio`, its rules, B1 frozen, the CCG trial removed | One independent repository; nothing depends on the trial |
| P1 | `/trio` (team) and `/trio review` (one commit), on the Mac | § P1 acceptance, then Codex's independent audit |
| P2 | A Windows smoke test first, then `ask` | The same review runs on native Windows, or the gap stays visible |
| P3 | One writer in a worktree, under the P07 rules (review the final commit, never by its writer, stale evidence voids approval) | Stale evidence never permits a merge |
| P4 | `discuss`, `run`; Mac and Windows, two projects each | Comparable runs with the same duties, inputs and rules |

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
| `skill/SKILL.md` | The `/trio`, `/trio review` and (P2) `/trio ask` flows and Claude's rules | about 150 lines |
| `skill/trio.py` | `project`, `alias`, `prepare`, `ask` (P2), `run`, `status`: the mechanical work | about 450 non-blank lines since the P1 audit (was 300), standard library, Python 3.9+ |
| `skill/brief.md`, `skill/ask.md` | The review brief and (P2) the question brief, each with a fixed answer outline | short |
| `install.sh` | Copies `skill/` to `~/.claude/skills/trio/`, or removes it | short |
| `tests/` | Fake clients and eight checks, `ask` included | a measured goal of 10 s |
| `tools/smoke.py` (P2) | Smoke-tests the real clients the way Trio calls them, on synthetic material | short |

Ethan allows small, reasoned overruns. A larger one needs a real failure first.

### Project identity (Ethan's item 1)

- There is one profile location, outside every project: `~/.trio/projects/<id>/team.md`.
- `<id>` is an alias that Ethan sets for a checkout. `trio.py alias <name>` stores it in `~/.trio/aliases.json`, keyed by the checkout's path.
- Without an alias, `<id>` is the first 12 hex digits of the lowest root commit.
- Forks share their root commit, so an alias keeps their teams apart. Every run shows the effective project and team.
- The profile is a few `key: value` lines read by the helper (`codex.model`, `codex.effort`, `codex.review`, the same for `gemini`, and `never send`), then a `## Codex` and a `## Gemini` section with the duties in prose.
- One-run overrides (`--set`, duties included as `SEAT.duties=TEXT`) never change the profile.

### Material

- **Scope.** One committed change. `--only <path>` narrows the file list; a rename is named on both sides or neither. A root commit is compared with the empty tree. A merge and a shallow clone are refused.
- **Source.** Git objects only, never the working tree:
  - `change.diff`: one section per file, headed `#trio-file <path> · <what changed>`. Each section comes from that file's own two blobs, so no path can widen it;
  - `files/`: the post-change text of each file.
  - Each file under `files/`, and the section of a deleted file, ends with a line `trio-file-token: <token>`.
- **Exclusions.** The defaults (`.env*`, keys and certificates, `id_*`, `*secret*`, `*credential*`, `.netrc`, `.npmrc`, `.pypirc`, `.git-credentials`) plus the profile's `never send`, matched without regard to case. They apply to both old and new paths.
- **Renames and copies** (Ethan's item 2):
  - Git pairs files with `-M -C --find-copies-harder`. These checks run on the whole change, before `--only` narrows it.
  - A file is held back if Git pairs it with an excluded source, or if either side has the blob of an excluded file in the parent or the commit.
  - If an excluded file is removed and Git finds no pair, Trio stops: its text may have moved under another name. Ethan can clear that one removal with `--removed-ok PATH`.
  - The promise covers paths, the pairs Git finds and exact copies. An edited copy of an excluded file that Git does not pair is not detected.
- **Held back and listed for Claude:**
  - links and submodules;
  - binary files (a NUL anywhere) and text that is not UTF-8;
  - blobs over four times the size limit;
  - unsafe names: control characters, `..`, and on Windows the reserved names.

  Two names that differ only in letter case stop the run. A member sees only how many files were held back.
- **Credential scan.** It covers the text each member receives: the material and the brief, with the subject and one-run duties. It is pattern-based.
  - On a match, Trio stops before writing anything. It names the place and an ID, never the value.
  - Ethan can clear one match with `--allow ID`. The ID binds to that line's place and text.
- **Limits.** If the material plus the larger brief is over 250,000 characters, Trio stops. An empty scope is reported as "nothing to review".
- **Commit message.** The subject line is sent; the body is not.
- **Equal input.** Each member gets identical material in its own temporary folder, outside the project and the run records. Before each launch, Trio compares the copy's fingerprint and the brief's hash with the prepared ones. A mismatch is a failed attempt.
- **Approval** (A01). Every `prepare` prints the checkout, the full commit, the files sent and held back, the recipients and any exception. Claude goes on only if Ethan's request named that scope; otherwise it asks. Nothing stores an approval.

### Running

- The calls are in § Clients. They use no bypass flag and no write mode.
- **Environment.** Children get an allow-list only: home, path, user, shell, locale, temp, `CODEX_HOME`, and on Windows the system variables. API keys, `AGY_ADC_AUTH`, cloud credentials and endpoint overrides never reach them.
- **Single use.** A run starts once. To try again, prepare again.
- **Time limit.** Each member has a wall limit, 600 s by default.
  - On expiry, Trio stops the process group, then kills it. Each step has a bounded wait.
  - The record says "group empty", "stopped the rest of its group" or "cleanup unconfirmed". Only the original group is checked. On Windows it says "not checked on Windows".
- **Interruption.** A stopped run (Ctrl-C or SIGTERM) kills its clients and says that cleanup is unconfirmed.
- **Records.** `~/.trio` is private: folders 700, files 600. A run folder is deleted, best effort, at the first `prepare` or `ask` after 14 days.

### Counting reviews (Ethan's item 3)

- Each brief asks for this outline, in order: `ASSIGNMENT`, `COVERAGE`, then `FINDINGS` or `NO FINDINGS`. A question ends with `ANSWER` instead. `COVERAGE` has one `<path> <token>` line per file read.
- The helper classifies each attempt:

  | Class | When |
  |---|---|
  | complete | All of these hold: exit 0; for agy, exactly one final result with status SUCCESS; the sections in order; each file's path beside its own token; at least three words in the last section |
  | partial | As complete, but only some files are covered |
  | no review | A denial, no outline, no correct pair, or an empty last section |
  | failed | A short category with the exit code: usage limit, not logged in, bad model, no or several final results, could not start, or unknown failure |
  | timed out | The wall limit expired |

- The count is provisional. Claude then checks the stated coverage against the material, and each finding against the reviewed commit. Only complete reviews that Claude accepts count toward "external reviews n/2".
- Claude saves its own pass first, naming the commit. Until then, `status` and `answer` show nothing.
- A member's "tests pass" is a claim, not evidence.
- Raw logs stay private in `~/.trio/runs/`. The report gives only the short reason.

### Report

- **Header,** for example `Claude done · Codex complete · Gemini failed (usage limit) · external reviews 1/2`.
- **Findings,** each with its source and its verification.
- **Also:** the coverage line, the requested and reported model, and the time taken.

A missing required review is never reported as a full review.

### P1 acceptance

1. **Offline checks:** eight checks with fake clients pass. Their time is a measured goal of 10 s.
   1. **Projects and scope.** Two projects and an aliased fork give the right briefs. A one-run override leaves the profile alone. Each prepare prints the scope. A run starts once. An empty team, a shallow clone, and a changed brief or material copy are all refused before anything is sent.
   2. **Failures and coverage, end to end.** A usage limit and an exit-0 denial give short reasons, and no raw line. An empty answer, no tokens and a partial answer are counted correctly. Status and answer wait for a pass that names the commit.
   3. **The count.** `judge` on the real layouts and on misplaced tokens, wrong pairs, empty sections, out-of-order sections, missing or repeated agy results, and the failure categories.
   4. **Time limits.** A timeout with a child process leaves nothing running. A stop that never takes ends in bounded time as "cleanup unconfirmed". A worker that leaves no record is reported. An interrupted run stops its clients.
   5. **Exclusions.** Excluded content stays out of both deliveries:
      - a file that becomes a folder, and a folder that becomes a file;
      - a rename out of an excluded folder (B1's T05-2) and a rename under `--only`;
      - a changed copy and exact copies, in the parent and the commit;
      - the `.env*` and `id_*` globs, and an excluded name.

      An unpaired excluded removal stops the run, even under `--only`.
   6. **Credentials.** A key on an added or a removed line, in the subject or in one-run duties stops the run. The stop names the place, never the value. `--allow` clears exactly one hit.
   7. **Edge commits and names.** A root commit, a merge, "nothing to review", a too-large blob, the exact size boundary, control characters in a name, a late NUL, non-UTF-8 text, a link, two names that differ only in case, and Windows names.
   8. **`ask`.** Only the named files are sent. Answers are counted the same way. The question is scanned.
2. **Smoke test** of the real clients on synthetic material, done before the core work (Ethan's order):
   - flags and versions;
   - file reading without a shell;
   - a denied action;
   - an unsupported model;
   - the members' tools and instruction files.
3. **One `/trio review`** of the synthetic repository through the installed skill.
4. **One Tollgate commit and file list,** named and approved by Ethan beforehand. HEAD, the index, `git status` and the files are unchanged afterwards. The run takes about 5 minutes.
5. **Codex's independent audit** of P1.

### Deferred

| Phase | Items |
|---|---|
| P2 | Windows (first), `ask` |
| P3 | External writers |
| Later | `discuss`, `status` as a command, `run`, timed overrides, model aliases, quota display, staged, working-tree and range scopes, a rebuttal round, log sanitising |

## Clients

Verified on Mon 21 Dec 2026 with codex-cli 0.179.0 and agy 1.6.1, on synthetic material in the real home with the allow-listed environment. Records are in `.audit/smoke-2026-12-21/`.

- **Codex:**

  ```
  codex exec --ephemeral --ignore-user-config --skip-git-repo-check --sandbox read-only [--model M] [-c model_reasoning_effort="E"] -c approval_policy="never" -c mcp_servers={} --color never --cd <folder> -
  ```

  A short instruction goes on stdin; the final answer comes on stdout.
- **agy:**

  ```
  agy --sandbox --mode plan --no-server [--model M] [--effort E] --print-timeout <n>s --output-format stream-json -p "<read brief.md and follow it>"
  ```

  It runs from the member's folder.
  - The first event, `init`, names the model and confirms plan mode.
  - The last event, `result`, carries `status`, `response` and any `denied_actions`.

### Smoke test results

| Check | Codex | agy |
|---|---|---|
| Reads a named file in its folder | yes | yes, with its built-in `read_file`, no shell |
| Requested model and effort | applied; stderr shows `model: gpt-6.3-astra`, `reasoning effort: medium`, `approval: never`, `sandbox: read-only` | `--model gemini-helium-low` applied and named in `init`. With `--effort` alone, `init.model` is null |
| Unknown model | exit 1 in 3 s: "ERROR: The 'trio-no-such-model' model is not supported when using Codex with a ChatGPT account." | exit 1 in 3 s, `status` ERROR, "error: invalid model selection …" |
| A write or shell command | refused by the sandbox ("operation not permitted"); exit 0; no file | auto-denied: **exit 0, `status` SUCCESS, empty `response`, `denied_actions` set**, and a stderr note. This is the exit-0 denial |
| Extensions and instruction files | no MCP tool; built-in agent tools (`spawn_agent` and others); no instruction file | `agy mcp list`: none; `agy plugin list`: none; built-in browser and `search_web` tools; no instruction file |
| Models on offer | default `gpt-6.3-astra` | `agy models`: `gemini-helium-{low,medium,high,xhigh}`, `gemini-4-hydrogen-{low,medium,high,xhigh}`. The effort is part of the ID |
| Time, leftovers | 9–17 s; none | 7–13 s; none with `--no-server` |

**Consequences.**
- The brief tells members not to run commands or search the web.
- An agy answer with an empty `response` or with `denied_actions` is "no review", whatever the exit code.
- Every agy run is saved in agy's own conversation history.

## Decisions

All on Mon 21 Dec 2026:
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
