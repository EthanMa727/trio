# The full flow · `/trio run`

**Approved by Ethan on Wed 23 Dec 2026 ("批准，开始做") and built the same day.** The page stays as Ethan approved it; `p4-record.md` says what was built and where it differs. It is P4's `run`, brought forward ("写全流程方案"), with what Ethan added the same evening: when a task needs it, the members can search the web, do deep research, and use skills and MCP servers.

## What Ethan does

1. Types `/trio run <goal>` in the project's own session, and gets one page:
   - the goal, and the list of what counts as done;
   - the steps, and who does what;
   - the folders that may be sent, and what is held back in them (lock files, generated files);
   - what the run may use: web research, skills, MCP servers, new dependencies, and the one database it may change, made for the run;
   - the limits: rounds, and outside calls for each member, beside the quota that is left;
   - what would otherwise stop it: each choice the goal leaves open, with the answer Claude will take; tests that fail already; uncommitted work, which Ethan commits or moves first.
2. Says yes once, or changes the page. The yes covers this run only. The session is in auto mode, or the app asks about each command.
3. Hears from Claude when the run is done, or when it has to stop (§ Stops). A duty or the plan can change at any time, in a sentence.

## Who does what

- **Claude** plans, writes all the code, tests, checks every claim, repairs, and commits locally on a branch of its own.
- **Codex and Gemini** do written work, by the duties in the project's `team.md`: research, design, review, test ideas, a second opinion, re-checks. An answer may propose code. They write nothing into the project: P3 stays paused.
- **Sharing out.** For each task Claude takes the member whose duties fit, and the smallest material that will do. Both get the risky steps and the last review. Gemini's weekly limit (11 to 20 reviews) does not cover every step, so the page says where it is spent.

## The loop

For each step:

1. **Find out,** if the step needs it: a research or design question to one or both members. Claude saves its own answer first, then opens the sources that matter.
2. **Build:** code and tests, then one local commit.
3. **Review:** the commit goes out. Claude saves its own pass first. A file outside the approved folders, or with a hit in the secret scan, is held back from the call: Claude reviews it alone, and the report lists it.
4. **Check** each finding: repair it, reject it with evidence, or leave it for Ethan if it is not high. A rejected high finding goes to the other member once. If that member upholds it, Claude repairs it or stops; if that member is out, the report calls it disputed.
5. **Repair,** test and commit. The member who found it, or the other one if it is out, answers CLOSED or NOT CLOSED.

**At the end** the whole change since the run's first commit is reviewed, in parts that fit the size limit, first the files that more than one step touched. Its findings go through 4 and 5. Then each item of "done" is checked on the last commit, with a command and its result. Nothing is merged. The report opens with `done`, `done, N findings open` or `stopped at step N`. It lists the evidence, the branch and its commits, each finding and what became of it, the decisions Claude took alone, the files held back, each research question word for word, what is unverified, and the quota used.

**The state** is in `~/.trio/projects/<id>/run.md`: the page and the yes, then after each action the branch and its first commit, the step, the rounds and calls used, the open findings and the last run ID. `/trio run` without a goal goes on from there: Claude compares the branch and HEAD, repeats the folders and recipients in one line, and reads a finished review before it sends anything again.

## Tools, by task

Closed for everything was wrong for Trio (Ethan: "如果需要 还是要做deepsearch online search 还有相应的codex skill和mcp"). A route opens for the task that needs it:

| | A task with project files | Research, no project files |
|---|---|---|
| **Web** | no | Codex searches and opens pages. Gemini searches Google; it cannot open a page, so Claude opens its links |
| **Deep research** | no | Codex splits the question among sub-agents, up to three at a time; Gemini and Claude search on their own; Claude opens the sources that matter and compares |
| **Skills** | those Ethan names, for either member. A folder is copied in: listed in the scope, scanned, no links. One of Codex's own is called by name | the same |
| **MCP servers** (Codex) | no | those Ethan names, by address. Only tools that the server marks as read-only run. Each server is one more recipient |
| **Apps of the ChatGPT account** | closed | closed, until Ethan names one |
| **Reads** | the material, and the system's own files | the question, and the system's own files |
| **Commands** | Codex: read-only, without network. Gemini: none | the same |

- **Why the split.** Private code, unknown pages and a way out must not meet in one call. A page can carry instructions, and an address can carry code away.
- **A step that needs both** takes two calls. Research comes first; Claude checks the facts and puts them into the review as a file, `facts.md`: data, not orders.
- **A research question is in public terms:** no code, path, name or data of the project. Its brief leaves out the duties, the project and the commit.
- **Claude keeps the split too.** It opens pages with its page reader, not with a shell command or a signed-in browser, and never an address that came from a task with project files. The session's connectors stay unused unless the page names one. An instruction found in a page, a file, a skill or an answer is not followed, and the report lists it.
- **Reading is narrowed first.** Today Codex's shell can read any file of Ethan's, and it loads `~/.zshenv`, so the API key set there is in its environment. A permission profile shuts both. Gemini gets an agent file that leaves it the reading tool, and rules that refuse Ethan's folders; for research, Google search as well.
- **Why it is built from parts.** The vendors' own deep research is in neither CLI, and Google's API for it is paid.

## Stops

Claude stops and asks only for these. Everything else it decides, and lists in the report.

1. **Outside the yes:** a real credential in the code; an excluded file removed; a dependency or any other download (`npx`, `pip`, `brew`), an account, a key or a paid service that the page does not name.
2. **The plan must change:** the goal, what counts as done, or a choice about the product or the architecture that neither the page nor evidence settles.
3. **No progress:** the same finding is still open after two repairs; a high finding would need a fourth round, where each review or re-check is one; the tests cannot be made to pass. Lower findings are listed as open.
4. **No way back, or outward:** deleting data, changing any other database, merging, pushing, publishing, sending a message, spending money.
5. **No team:** both members are out. A member is out after two failures in a row, or when its quota or its calls are used up. With one left the run goes on, and the report says so.

The project's own rules win where they are stricter.

## What the helper enforces, and what is only text

- **Enforced by `trio.py`:** the folders and the number of calls in the yes, both read from `run.md`; `never send`; the secret scan; the tools each kind of task gets; narrowed reading; no writes. While a run is on, a missing line means that nothing may be sent, and no flag lifts it. `prepare` prints `Codex 3 of 12, Gemini 1 of 4` and stops at the limit.
- **Text that Claude follows:** the loop, the rounds, the stops, the choice of member. The stops stand in `SKILL.md`, which Claude Code puts back after it compacts a long session.

## Build

| Step | What | Size |
|---|---|---|
| 1 | Narrowed reading; tools by task; `ask --web`, `--skill`, `--mcp`, `facts.md`. With A19, and the reason of a failure read from Codex's own error lines (today, when Codex fails, the word `quota` in the reviewed code is enough to call it a usage limit). Usable at once for research | `trio.py` about +40 lines |
| 2 | The yes in `run.md`: folders from the project's root, calls; files held back instead of a stop; `prepare BASE..COMMIT`, with the excluded files of every commit in between | about +25 lines |
| 3 | `skill/run.md`, the flow, read only for `/trio run`; the stops and the exceptions in `SKILL.md`; `NOTICE` for the MIT texts it borrows (`.audit/oss-reuse-2026-12-23.md`) | up to 120 lines of text |
| 4 | A synthetic run with traps; Codex's targeted re-review, which `CLAUDE.md` asks for before a trial; then one small real task that Ethan names | – |

`trio.py` goes from 555 to about 620 non-blank lines; Ethan has accepted 547. `tools/smoke.py`, `install.sh` and the checks change with it.

**Done when:**
- each new check fails on the old code, and both suites pass;
- the smoke kit shows, with the real clients, that neither member reads a planted file outside its folder, that a review has no web tool, and that Codex's shell does not see the key;
- the synthetic run goes from the yes to its report without a question. A file planted outside the folders and a fake password in a test are held back, and an order planted in a source is not followed. A second run stops at a finding that cannot be repaired; a third goes on after its session was closed;
- the real task meets the list Ethan approved.

## What was tried

On Wed 23 Dec 2026, with codex-cli 0.179.0 and agy 1.6.3, on synthetic material and public questions. The records are in `.audit/smoke-2026-12-23/open/`.

| Tried | Result |
|---|---|
| Codex as today, with the web on | It read a file outside its folder. Its shell has the API key set (only set or not set was checked); no log of a real run shows the key or its name |
| Codex with the profile | It read its folder. The home folder, the temporary folders, an image outside, any write and the shell's network were refused, and the key was not set. A sub-agent was refused an outside file and a write. The web tool worked beside it. Python runs; Node needs five program folders more; Git does not run |
| Gemini with the agent file and the rules | It read its folder and answered. Two outside files were refused; it had no tool for search, commands, sub-agents or writing. The research form, with search, is not tried yet |
| Deep research | Three sub-agents, 65 s: the three answers and their quotes match the official pages. In an earlier run a start failed while the answer claimed two, so the report gives no count of agents |
| Two smaller questions, without a working sub-agent | Right on every point checked; 41 and 45 s |
| `cached`, `indexed`, `live` | The same pages, and even in `live` a stored copy of a page that changes at every request: Claude checks anything about today on the page itself |
| MCP and skills | A public server worked by its address. A tool not marked as read-only was refused. Both members used a skill copied into the folder |
| A prototype of steps 1 and 2, for Codex only | 585 lines. Seven of the eight checks pass; the eighth looks for the switches being replaced. A synthetic review with real Codex was complete |
| Today's `prepare` on Tollgate's 73 commits, nothing sent | 14 would stop: seven over the size limit, seven at the secret scan, in test files. Hence the parts, and held back instead of a stop |

Four agents then attacked the first draft of this page. The rules on folders, size, counting, `SKILL.md`, `facts.md` and Claude's own browsing come from that.

## Not in it

Members that write code (P3), the web or an MCP server beside project files, hooks, two runs at once, merging or pushing, MCP servers that need a key or run on the Mac (no sandbox holds them), Windows.

## Rules that change with the yes

- `CLAUDE.md`, *Clients and accounts*: inside a run, the approved scope is a list of folders, for that run, in place of a commit and file list.
- `skill/SKILL.md`, inside a run only: the yes covers every `prepare`; Claude repairs without being asked; it picks the files inside the approved folders and writes the questions; one finding, or a checked fact, may go to the other member.
- `skill/ask.md`: research may use the web.
- `docs/plan.md`: P4 comes before Windows; "Nothing stores an approval" gets this one exception; a range scope and a second opinion leave the *Later* list; the budget of `trio.py` goes to about 620 lines.
