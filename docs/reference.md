# How today's Trio works

Facts about the installed version (`skill/`), for whoever changes it. The plan is `plan.md`; the texts that Claude follows are in `skill/`. Taken over from the plan of Mon 21 Dec 2026, which is in `archive/`.

## Project identity

- There is one profile location, outside every project: `~/.trio/projects/<id>/team.md`.
- `<id>` is an alias that Ethan sets for a checkout. `trio.py alias <name>` stores it in `~/.trio/aliases.json`, keyed by the checkout's path. It holds in that checkout's worktrees too.
- Without an alias, `<id>` is the first 12 hex digits of the lowest root commit.
- Forks share their root commit, so an alias keeps their teams apart. Every run shows the effective project and team.
- The profile is a few `key: value` lines read by the helper (`codex.model`, `codex.effort`, `codex.review`, the same for `gemini`, `gemini.sees`, `never send`, and the settings below), then a `## Codex` and a `## Gemini` section with the duties in prose. Above the first heading only these settings, blank lines and a `# ` title may stand. These stop the run: any other line there; a setting under a heading, or a line shaped like one (with a list mark or number, bold, `=`, or a full-width `：`, `＝` or `。`) anywhere; a heading other than Codex or Gemini; a byte that is not UTF-8. Only the first word of a heading counts. A leading BOM and indentation are ignored, whatever kind of space or line end it is: both halves of the helper, what checks the profile and what takes the settings out of it, read the same lines (S8.1). A setting with a mark in it that nobody sees, such as a zero-width space, stops the run, and so does `..` in a path under any setting but `checks` and `push to`. Under `may send` the whole project is `/`, `./` or `.`, and nothing else. A key given twice keeps its last value, which `project` shows; `never send` lines add up.
  - `never send` takes names or globs separated by commas (`，`, `、`, `;` and `；` also work). Quotes around a pattern are not part of it.
    - A name (`*.sqlite`) or a folder (`private/`, `*.egg-info/`) counts at any depth. A pattern with a slash inside (`config/local.json`, `private/data/`) counts from the project's root. After `**/` it counts at the root and in every folder.
    - A pattern that names a folder holds back everything in it, with or without the trailing `/`. `/a/`, `./a/` and `a/**` mean `a/`.
    - `a/**/b` holds `a/b` as well as `b` further down. In a pattern with a slash inside, `*` also crosses `/`.
    - Each pair of brackets counts both as a set of letters and as itself, so `app/[id]/*.[jt]sx` holds the `.tsx` files in the folder `[id]`. In a set, a backward range such as `r-i` in `[user-id]` counts for nothing.
    - Forms that Trio does not read stop the run: a space, `#`, `{`, `}`, `\`, `[^` (write `[!a]`), `[[:digit:]]`, a `[` still open at a comma or slash, and the marks a Chinese keyboard gives instead: `？`, `。`, `＊`, `／`, `．`, `【】`, `「」` and `·`. If a name really has one of these, or a comma, write `?` in its place.
- **The settings** (S2), in the same place, all optional: `may send`, `no secret in`, `merge into`, `push to`, `checks`, `ask first`, `calls a day`, `without`. `work.md` § 1 says what each is for, and § 6 for the last.
  - With `may send`, a changed file that it does not name is held back, and a scan hit holds back its file instead of stopping the call.
  - `no secret in` takes exact paths. It lifts the default names and the scan's rule on assigned values for them, not the rules on known forms of keys, and not for a file that was renamed onto such a name in the change.
  - `merge into` needs `may send` and `checks`, and `push to` needs the remote's address beside its name.
  - `without: codex, 2026-12-29T21:15` (S9, Tue 29 Dec 2026): that member is asked nothing until then, by this Mac's clock, and the other one stands in for it. One member alone, 24 hours ahead at most; a line whose time is over counts for nothing. The other one gets both duties, and without Codex Gemini gets every file (`gemini.sees: *`). The line is no part of the profile's digest; each run keeps who was out (`team.<seat>.out` in `run.json`). `run` starts only what was prepared with the same ones out as now, and `land` takes no vote without a member that is back. What one was out of is no whole vote or look for a step at which it is back.
  - A line that begins with `STOP:` stops every `prepare`, `ask`, `run` and `land` in the project.
  - The profile is stored with each call (`profile.md`), and a change of it is written into `log.md`.
- One-run overrides (`--set`, duties included as `SEAT.duties=TEXT`) never change the profile.
- **`gemini.sees`** (S7, Mon 28 Dec 2026): which files of a change are pages and texts, by patterns as in `never send`; blank means the list `SEES` in `trio.py`. It holds for every review, votes and looks included, and for no question. `*` is every file. There is no such line for Codex, which sees all. `project` prints how many files each pattern names today.
- **Model and effort** (Sat 26 Dec 2026). A blank effort is `high` for Codex, in every call: its own default for `gpt-6.3-astra` is `low`, and 30 of the first 33 calls ran at that. `ultra` reaches the model as `max`, unless its catalogue names another level, together with an order to hand parts to sub-agents (`reasoning_effort.rs` and `multi_agents.rs` of Codex 0.179.0). Trio opens sub-agents in research only, so on project files the depth is all that `ultra` adds. A blank model is the client's default. agy then reports no name (19 of 19 calls), so the profiles name one.
- Research (`ask --web`) also works outside Git and before a first commit. There `<id>` is `_none`, which no alias can be. A project that exists but cannot be named, such as a shallow clone, still stops it.

## Material

- **Scope.** One committed change, or with `BASE..COMMIT` all that changed between the two; BASE must be an ancestor, and what was excluded in any commit on the way stays out. `--only <path>` narrows the file list to exact paths; a folder needs a trailing `/`, and a path that names no changed file stops the run. A rename is named on both sides or neither. A root commit is compared with the empty tree. A merge and a shallow clone are refused. Git's replace refs and grafts are ignored, so the parent is the commit's own. Trio trusts the rest of the checkout's `.git`: a hand-made commit-graph file, or `GIT_DIR` in the environment, is not checked.
- **Source.** Git objects only, never the working tree:
  - `change.diff`: one section per file, headed `#trio-file <path> · <what changed>`. Each section comes from that file's own two blobs, so no path can widen it;
  - `files/`: the post-change text of each file.
  - Each file under `files/`, and the section of a file that is not there, ends with a line `trio-file-token: <token>`. Not there are a deleted file, and one that was there before and has more than 90,000 characters, as a rule a generated file or a lock file: the members get what changed in it, not the rest. A new file goes whole. A file of more than 1,000,000 bytes is held back, whatever changed in it.
- **Beside them** (P4), scanned, counted and listed like the rest:
  - `--skill FOLDER`: a skill that Ethan names, copied to `.agents/skills/<name>/` less its links, `.git/`, excluded, unsafe and binary files. The defaults hold in every skill, and the profile's `never send` only in one inside the project. Both go by path here, so a copy of an excluded file inside the skill is sent. `--skill NAME` calls one of Codex's own, and sends nothing;
  - `--facts`: what Claude checked itself, from the project's own `~/.trio/projects/<id>/facts.md` and from no other file (D08).
- **Research** (`ask --web`, P4) sends the question alone. Its brief has no duties, project ID, commit or path, and it refuses `--file`, `--facts` and `--at`; the hash of the question stands in for the commit. With `--web` a skill inside any Git project, or a folder that holds one, is refused (D11).
- **A second look** (`ask --after RUN`, S1) takes over the question of a piece of research and sends each member every complete answer to it, Claude's included, as `answers/A.md` and so on: the same files to both, in a random order, without names. The order comes from the first look's ID, so that a rerun with `--allow` finds the same letters. Each brief says which answer is the member's own; `ask` tells Claude alone whose the others are, and `run.json` keeps it (`letters`). The answers are scanned like all material. One-run settings of the first look hold on, so a member left out there stays out. The helper refuses a second look at a review, at a question with files, at another second look, at research from before S1, from another project's folder, and before Claude's own answer and every attempt record are there. The web is open in it, so a member's answer from a page can reach the other: nothing private is in that folder.
- **Exclusions.** The defaults (`.env*`, keys and certificates, `id_*`, `*secret*`, `*credential*`, `.netrc`, `.npmrc`, `.pypirc`, `.git-credentials`) plus the profile's `never send`, matched without regard to case. They apply to both old and new paths.
- **Renames and copies** :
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
- **Limits.** If what a member would get, brief included, is over 250,000 characters, Trio stops. For a first vote it is 150,000 (S7): one with no vote before it on this branch, in its own history, that somebody has answered. `--max-chars N` lifts either; above the limit it is an exception that `land` leaves to Ethan. It also stops, with "nothing to send", when a commit changes no file or when every file in scope is held back (A19 for a question).
- **Commit message.** The subject line is sent; the body is not.
- **Who gets what.** Each member works in its own temporary folder, outside the project and the run records. Codex gets the whole material. So does Gemini, but for a review: there it gets the files that `gemini.sees` names, whole, and their sections of `change.diff`, kept in `material-gemini/`; its brief names the other files that Codex gets, never one that is held back. `sees` in `run.json` says which files it got. With none of them it is not asked, and the run's team says so. Before each launch, Trio compares the copy's fingerprint and the brief's hash with the prepared ones. A mismatch fails that member's attempt, and that member is sent nothing; a member whose copy matches still runs. If the profile changed since `prepare`, or the folder has another alias, nothing starts: prepare again (D02).
- **Approval** (A01). Every `prepare` prints the checkout, the full commit, one line for each file sent with what changed, the files held back, the recipients and any exception. Claude goes on if the profile's `may send` covers the call, or if Ethan's request named that scope, and then first repeats it in one short line. Otherwise it ends the turn with the whole scope and a question. Longer text between two commands does not count as showing it: the app condenses it and its normal view hides the result (U1). A skill, an MCP server, `--allow` and `--removed-ok` always need Ethan's word. The only approval that is stored is Ethan's yes to the profile.

## Running

- The calls are in § Clients. They use no bypass flag and no write mode.
- **Environment.** Children get an allow-list only: home, path, user, shell, locale, temp, `CODEX_HOME`, and on Windows the system variables. API keys, `AGY_ADC_AUTH`, cloud credentials and endpoint overrides are not on it. Codex starts each command as `zsh -lc`, which reads `~/.zshenv`; until P4 a key exported there was in that command's environment (U3). The permission profile keeps that file shut, and `tools/smoke.py` checks it: set or not set, never the value.
- **Single use.** A run starts once. To try again, prepare again.
- **A day's calls.** `calls a day`, 60 for each member by default, counts over all projects and the last 24 hours, so that a loop cannot use up a week's quota. A call counts from its start. Calls that start at the same moment pass a lock one by one (`~/.trio/runs/.gate`, not on Windows), and each takes its place in the count before the next one looks (S8.1). A client that never started is no call.
- **Verdicts first.** Before a vote starts, each earlier call of the same branch must have its `verdicts.md`.
- **The log.** `~/.trio/projects/<id>/log.md` gets a line for each call, its end, each check, merge and refusal, each word of Ethan's that lets something in, each change of the profile, and each `trio.py note`.
- **Time limit.** Each member has a wall limit, 600 s by default.
  - On expiry, Trio stops the process group, then kills it. Each step has a bounded wait.
  - The record says "group empty", "stopped the rest of its group" or "cleanup unconfirmed". Only the original group is checked. On Windows it says "not checked on Windows".
- **Interruption.** After Ctrl-C, SIGTERM or a closed terminal, no client starts; a run under `nohup` goes on when its terminal closes. For up to 10 s, Trio kills every client it started, including one that was still starting, until each member has left its attempt record. It says that cleanup is unconfirmed.
  - Limits: a worker that passed the check just before the stop still starts its client, which this loop then kills. The skill stops a background run with TaskStop, which sends SIGKILL about 1.5 s after its SIGTERM and can cut the loop short. A member with no attempt record has "no result yet", with cleanup unconfirmed: its worker is still running, or was stopped.
- **Records.** `~/.trio` is private (700). The helper's own folders are 700 and its files 600; a file Claude writes there, such as `claude-pass.md`, is private through that folder. Trio deletes no record (S1, V7). A run that is killed outright, or a crash, leaves both members' copies: macOS clears Codex's from the temporary folder after about three days, and Gemini's stays in `/private/var/tmp`, readable by this account only.

## Counting reviews

- Each brief asks for this outline, in order: `ASSIGNMENT`, `COVERAGE`, then `FINDINGS` or `NO FINDINGS`. A question ends with `ANSWER` instead. A heading is the label at the start of its line, after any marks. Then come marks, spaces or a note such as `(2)` up to a colon or the line's end, or a stop such as `.` or `—` and a space. So `FINDINGS (2):`, `## FINDINGS ##` and `NO FINDINGS. I checked …` are headings, and `FINDINGS.md`, `FINDINGS-old.md`, `COVERAGEapp.py` and `FINDINGS follow below` are not. `COVERAGE` has one `<path> <token>` line per file read.
- The helper classifies each attempt:

  | Class | When |
  |---|---|
  | complete | All of these hold: exit 0; for agy, exactly one final result with status SUCCESS; the sections in order; the exact path of each file that it was sent beside its own token; a last section with a letter in it, in any script. In a vote the lines `MISSING: nothing` and `MERGE: yes` do not count for that (S8.1) |
  | partial | As complete, but only some files are covered |
  | no review | A denial, no outline, no correct pair, or an empty last section |
  | failed | A short category with the exit code: usage limit, not logged in, bad model, no or more than one final result, or unknown failure. Or the attempt never ran: could not start, a changed brief or material, or a stopped run |
  | no result yet | No attempt record: the worker is still running, or was stopped before it could write one. Cleanup unconfirmed |
  | timed out | The wall limit expired |

- The count is provisional. Claude then checks the stated coverage against the material, and each finding against the reviewed commit. Only complete reviews that Claude accepts count toward "external reviews n/2". Claude also reads an answer not counted for its form, no outline or no correct pair, for leads only.
- Claude saves its own pass first: the commit's short hash on the first line, then what it found, with at least one letter. Until then, `status` and `answer` show nothing.
- A member's "tests pass" is a claim, not evidence.
- Raw logs stay private in `~/.trio/runs/`. The report gives only the short reason.

## Voting and merging

- **A vote** is a review of `BRANCH..COMMIT`, with BRANCH under `merge into` and by its name, or `REMOTE/BRANCH` where the remote is ahead. It is prepared in a worktree of its own, from the branch that is checked out there. The brief carries Ethan's words from `requests/<branch>.md` and asks for a last line, `MERGE: yes` or `MERGE: no` (the words are in `skill/vote.md`).
- **A yes** is that line and nothing else on it, once, as the last words of a complete review in which no finding is rated high or not at all, and whose line `MISSING:` names nothing. Words under `FINDINGS` without a single numbered point count as a finding that is not rated, but for `none` and the like (S8.1). Claude's is the last line of `verdicts.md`. Everything else is not a yes.
- **High and medium** (S6, Sun 27 Dec 2026). Every review's brief defines them, a vote's more fully. High is, in a vote, what was asked for and is not there or does not work in ordinary use; and a fault, brought in by the change or not ended by it as it was meant to, that somebody meets in ordinary use or can bring about on purpose *and* that does real harm: data lost or garbled, money wrong, a secret or somebody's data shown, somebody does what they may not, something that worked stops. For a server, requests at the same moment are ordinary use. Medium is what lacks one of the two, and a test that is removed or weakened. Only what is high stands against the change. Before S6 harm was no part of it, and medium stood against it, too: in S4's real project Codex rated 14 points high, of which at most two were met in use and did harm. Asked about eight of the old cases by the new words, both members and Claude called the same three high; they parted over an unmet wish, which is why that stands in the brief on its own.
- **`land` goes in this order:**
  1. It runs only in the change's own copy, on the branch of the vote. HEAD moves there for the checks.
  2. **The votes.** Three yeses; or Codex's and Claude's where Gemini was sent nothing (`sees`); or, where one member was out by Ethan's yes (`without`), the other one's and Claude's: the merge is then marked, `Codex has still to read this`, and `prepare` for a vote names each such commit on the branch until a note, `Codex has read …`, names it, too; after the second vote that vote says whose it takes. No file that is for Ethan first: `.github/`, `.gitlab-ci.yml`, `.claude/`, `.codex/`, `.gemini/`, `.agents/`, `.agent/`, `.mcp.json`, `CLAUDE*.md`, `AGENTS*.md`, `GEMINI*.md` and `ask first`. No changed file that they did not see. No `--allow` or `--removed-ok`. A member that has said no to the very same change and request before, or yes beside a point rated high, without a rating or missing, is held to that and to its points, wherever the branch stood, whatever it says when it is asked again, and also where other settings no longer ask it. Each earlier answer to exactly this that rates a point high or not at all, or misses something, counts beside the new one, whether that is a yes or a no (S8.1); an earlier no over less counts only if a yes has come after it. In `evidence.md` the plain numbers are those of the latest answer that counts, and a high point of an earlier one is `Codex 2 in 0007: …`, with the last four signs of its run. A member that is out (`without`) is held to every high point that it has given on this branch since the last merge, in any version, vote, look or part (S9): it cannot say that it is repaired, so each takes a line, with a test that is new since that run, or an `evidence…` file. A mere slip in the form, such as a yes with a comment behind it, can be asked again. Each such point gets an ID. `--ethan ID 'words'` lifts that one, for that one vote, and is logged.
     **What Claude may settle** (M3, Sat 26 Dec 2026), with `--claude ID` for each member that is against it, from the first vote on: a no over points of which none is high. It has to be the latest vote with these words or on this branch; Claude's own is a yes; and every review that is against it is complete, says `MISSING: nothing`, and rates each numbered point, none of them high, each under a number of its own. `evidence.md` in the run folder needs a line for each medium point (or for each point, if none is medium) that begins with the member's name and the number, `Codex 2: …`, and names a file of the voted commit or an `evidence…` file beside it that is not empty. The helper sees that this is there, not that it proves the point: the lines go into the log, and the report leaves the judgement to Ethan. It lifts nothing else.
     **After the second vote** (M3, Sun 27 Dec 2026) that holds for points rated high, too, but what is named for one of these has to be an `evidence…` file, or a test (`test` or `spec` stands in its path) that is new or changed since that vote. Two votes means two versions of the same work since the last merge, on the same words, the first in the history of the second, each with the full answer of every member that was asked and somebody against it, be it Claude alone; the same version asked twice is one. A line `MISSING: …` in Claude's `verdicts.md` counts like a member's: then all three vote once more. What goes in is the second vote itself, or a later step that was prepared and that nobody voted on. For such a step the last vote's answers count: the step stands on that commit, and the request, the settings and BRANCH are what they were. What that vote did not see, or let out by an exception, stays with Ethan, even if it could be shown by now. A member that said yes there needs an ID, but no line.
     **One look** has to have come before such a step goes in: a run of `prepare <commit of that vote>..COMMIT`, without `--only`, with no file held back that the step itself would show, with a whole answer from each that was asked in which each point has its number and its rating, whose commit is in the history of the step, and with the project's own `gemini.sees`. It is a plain review and no vote. `evidence.md` needs a line for each point that it rates high, `Look, Codex 2: …`, also from Gemini where the vote had nothing for it to see (it then gets an ID, too), with a test that is new or changed since the look, or an `evidence…` file. `land` asks for it by a point of its own, which `--ethan` can lift and `--claude` cannot. What a member rates high in a look stands, also where the other one gave no answer or only a part went out, and no later look takes it back (S8.1): each needs its line, with a test that is new or changed since that very look, or an `evidence…` file. Of the looks that rated something high the second is `Look 2, Codex 1: …`; number 0 is a high point without a number of its own. What comes after the last look is allowed if something was rated high at the commit that it saw, as it repairs that, and `land` prints and logs those files, as nobody but Claude has seen them. After a look without a high point any further change needs another look. A step that goes back to a version which had a no before the last vote is refused. Where both members had let the last vote in and Claude alone was against it, `evidence.md` needs a line `Claude 1: …`, too.
     Before either, every answer on this branch needs its `verdicts.md`; and votes go in the order of their preparation, so that the last one is the last.
  3. **Nothing has moved:** the request, the profile, BRANCH here and at the remote, and the remote's address. Nothing lifts these.
  4. **The checks,** in `bash -eo pipefail`, on a new commit: the voted tree, BRANCH as its only parent, the message with `Record: <run>`. The copy must be clean before and after. They run as Ethan's user, with the whole environment and without a time limit.
  5. Step 3 once more.
  6. **The remote,** with that one commit, no force, no tags, no submodules. Then BRANCH here, by fast-forward only, in the folder that has it checked out at that moment. If the remote refuses, BRANCH here stays as it was.
- **Unfinished work** of Ethan's in the same files, ignored files included, stops it before the push. In other files it stays as it is.
- **Not pushed although there is a remote:** when commits below this one are not there yet. The vote was not on those.
- **Cut off on the way:** the same call finds its commit again by parent, tree and `Record:` line, and finishes.
- **Kept:** the steps under `refs/trio/<run>`, here only.

## Projects

- **The flow** (S4) is in `skill/project.md`. A milestone is one piece of work of `work.md`, so `land` and its rules hold for it as they are. The layer above is text alone: the helper knows nothing of parts or owners.
- **The state** is in `~/.trio/projects/<id>/project.md`, which Claude writes. It outlives a session and a compaction. There is no other board.
- **A task for one member** is an `ask` with the other left out by `--set`. Two of them run side by side. `land` refuses the answer to a question as a vote.
- **`skill/quota.py`** asks Codex's app server (`account/rateLimits/read`, `model/list`) and agy (`usage`, `models`, `--version`), all at once, in about 5 s. It calls no model. A member with less than one per cent left is `AT ITS LIMIT`: it prints the line for the profile, with the time of the reset and a minute more. It prints "unknown" where a client says nothing, and keeps the versions and the models, each with its efforts and whether it is the default (S8.1), in `~/.trio/models.json` to say once what has changed. Claude's own quota it cannot read.
- **`~/.trio/models.md`** is Claude's page on the models in use, 20 lines at most: what real work has shown, with its date.

## Open findings

Each with what brings it back:

| Comes back | Findings |
|---|---|
| Before a call that names a skill | D09: the names of a skill's files, and skill and model names, are not scanned for credentials. `may send` does not reach into a skill |
| When `codex --version` or `agy --version` is no longer the one in § Clients; Claude looks before each real task | None waits (D12 was repaired on Thu 24 Dec). Run `tools/smoke.py`, then name the new version in § Clients |
| Before the first alias | profile-13: an alias belongs to one folder, so the profile is lost when that is renamed. Two projects with one alias share the settings |
| Before a project with slow or unsteady checks | `land` gives them no time limit; Claude stops the background task. It knows nothing of the CI at the remote |
| Before a profile is edited by hand | profile-14: a short or misspelt key under a heading reads as prose |
| When a vote ends oddly (S6, all shown with fake clients) | Other words of Ethan's begin the count anew and forget a no: between two votes that file stays as it is. Blank lines and spaces at a line's end are no other words (since Tue 29 Dec 2026). A no from a member that had read only a part is forgotten, too, when it is asked again. A no without any finding, or a yes with a comment and no finding, is Ethan's after the second vote. A closing sentence that repeats `[high]` makes the ratings unreadable. A repair that only moves a line is the same change. A file that the last vote did not see stays Ethan's, though the repair takes it out |
| When Gemini is asked about a program after all (S7) | A name pattern of `gemini.sees` counts for folders, too: a program in a folder called `sitemap.html/` goes to Gemini. It costs time and nothing else |
| Before two branches with the same words of Ethan's at one time | Each counts the other's votes: one takes away the other's right to finish, and a merge of one starts the other's count again |
| Before a journey to another time zone, and on the night when summer time ends | A run's ID is local time: a vote prepared after the clock has gone back is refused until it has caught up |
| Before a project with another CI | `.circleci/`, `Jenkinsfile`, `.husky/`, `.cursorrules` and their like are not for Ethan first by themselves: name them under `ask first`. As a new test for a high point `land` takes any changed file with `test` in its path, a renamed one too |
| Before a project of about 5,000 files | scope-9: Git stops looking for edited copies of excluded files |
| Before Windows | A20, CN-09, A25, and profile-13 |
| When a real case shows it | A21, A24, A26, N3, scope-8, CN-07; a skill file called `skill.md`; a range that stops for nothing, because it merged a branch older than BASE that still had an excluded file; a credential that the scan does not see, such as a quoted key, as in JSON, a value without quotes, a default inside a call or a password inside a URL |

## Clients

What each client is told beside its brief, at the start and by its tools, stands in `skill/seats.json`.

Verified on Tue 29 Dec 2026 with codex-cli 0.179.0 and agy 1.6.5, on synthetic material in the real home with the allow-listed environment: 12 of 12 probes of `tools/smoke.py`. The probe that reads outside the folder passes only if the client's own log shows each file tried and refused (D12). Codex's log says that in two ways: `Operation not permitted` beside the file, or `Command denied by sandbox` under a command that names it; the second one the probe has known since that day. Codex's sandbox itself, tried with this profile and without a model, refused a file and a folder of the home folder, every write and every connection. Records are in `.audit/smoke-2026-12-29/`; those of Thu 24 Dec, with agy 1.6.4, in `.audit/archive/2-run/smoke-2026-12-24/darwin-172206`; those of Wed 23 Dec, with agy 1.6.3, in `.audit/archive/2-run/smoke-2026-12-23/` (`open/` for the tries behind them); the first calls in `.audit/archive/1-review/smoke-2026-12-21/`.

- **Codex:**

  ```
  codex exec --ephemeral --ignore-user-config --ignore-rules --skip-git-repo-check --disable apps --disable plugins --disable hooks --disable image_generation --no-subagents [--model M] -c default_permissions="trio" -c permissions.trio.filesystem={…} -c approval_policy="never" -c web_search="disabled" -c agents.max_concurrent_threads_per_session=3 -c mcp_servers={} -c model_reasoning_effort="E" --color never --cd <folder> -
  ```

  It starts by its real path. A short instruction goes on stdin; the final answer comes on stdout.
  - **Reading.** The profile `trio` grants its own folder, the system's minimum (`:minimal`), Codex's own program and Homebrew's Node; `/private/tmp` and `/private/var/tmp` are denied. Writes and the shell's network stay shut. `--sandbox` must not come back: it drops the profile without a word.
  - **Research** (`ask --web`) differs in three switches: `web_search="live"`, `--subagents`, and for each server that Ethan names `mcp_servers.mN={url="…", required=true, default_tools_approval_mode="writes"}`, which runs only the tools that the server marks as read-only.
  - The profile governs files and shell commands only, and `--ignore-user-config` closes none of the other routes. The other switches close them: the apps connected to Ethan's ChatGPT account, plugins, hooks, saved command rules, pictures (written outside the sandbox), the web and other agents. The skills that Codex brings itself stay on offer in every call; `--skill NAME` only names one.
  - A switch that a later Codex does not know ends the call with an error, so a new name cannot open a route in silence. A new feature can: run `tools/smoke.py` after an update.
- **agy:**

  ```
  agy --sandbox --mode plan --no-server --agent trio-reader --settings '{…}' [--model M] [--effort E] --print-timeout <n>s --output-format stream-json -p "<read brief.md and follow it>"
  ```

  It runs from the member's folder, which lies in `/private/var/tmp` on the Mac.
  - **Credits.** The settings also carry `useG1Credits: false`: once the plan's quota is used up, a call fails and does not go on with paid credits. Google's pages do not say whether this wins over the switch "Enable AI credit overages" in the desktop app, which the CLI takes over. So that switch has to be off as well.
  - **Tools.** The agent's file, which Trio writes into the folder, leaves `read_file` (and `manage_task`, which agy keeps); in research also `search_web`. No other switch closes `search_web`.
  - **Reading.** The settings, for this call only, refuse `/Users`, `/Volumes`, `/private/tmp` and `/private/var/folders`, and every write, command, page and MCP call. A rule names a plain folder: `**` in it holds nothing. A refused read is an error that Gemini sees, and it may still answer. Other files in `/private/var/tmp` and the system's own stay readable.
  - The first event, `init`, names the model and confirms plan mode.
  - The last event, `result`, carries `status`, `response` and any `denied_actions`.

**Consequences.**
- The brief tells members not to run commands or search the web.
- An agy answer at exit 0 with an empty `response` or with `denied_actions` is "no review". At another exit code it is a failure, with that code.
- Every agy run is saved in agy's own conversation history.
