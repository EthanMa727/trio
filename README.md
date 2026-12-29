# ![Trio — Claude assigns a bill splitter's calculation to Codex and its tests to Gemini, builds the interface in parallel, then integrates the work in Git.](docs/images/trio.svg)

**Run Claude, Codex and Gemini as one team in Claude Code.** Give Claude a brief. The Trio skill helps it compare three independent plans, assign work in parallel and bring the results together in Git.

For a whole project, a fresh agent tries the finished app against your original brief. You get one report covering what worked, where the team disagreed and what remains unverified.

[Quick start](#quick-start) · [Commands](#commands) · [Parallel work](#parallel-work) · [A real run](#a-real-run) · [Merge rules](#merge-rules) · [Data and permissions](#data-and-permissions)

## Quick start

Trio is a personal tool tested on **macOS**. Windows is unverified. You'll need Git, Python 3.9+, Claude Code, the Codex CLI (`codex`) and the Antigravity CLI (`agy`) for Gemini. Sign in with your existing subscriptions. Trio needs no API keys.

From the root of this repository, run the installer in a terminal.

```bash
./install.sh
```

This copies the skill to `~/.claude/skills/trio/` without adding hooks, global rules or a background service. Run it again to update. Use `./install.sh --remove` to remove the skill and keep your records.

Open Claude Code in a Git project and inspect the team.

```text
/trio
```

If you can share the latest commit with OpenAI and Google, try a review in the same session.

```text
What could break in the last commit?
Review it with the team.
```

Claude shows the scope, records its own review before reading the others, then checks their findings against the commit. A review leaves your project untouched.

## Commands

Use any of these to start a session. After the first `/trio`, plain language works.

| What you want | What to type in Claude Code |
| --- | --- |
| Inspect the team | `/trio` |
| Review one commit | `/trio review` or `/trio review HEAD~1` |
| Review a range | `/trio review HEAD~2..HEAD` |
| Ask about a file | `/trio ask Which setup steps are missing from README.md?` |
| Research the web | `/trio ask --web How does SQLite handle two simultaneous writers?` |
| Make a change | `/trio Keep the filters selected when I reload the page.` |
| Undo a change | `/trio Take the last Trio merge back.` |

`review` and `ask` never edit, commit or push. Reviews default to the latest commit. For a merge commit, name a range or one of the commits it brought in. A question uses only the files you name, from `HEAD` by default.

With `--web`, the team researches independently, then usually compares answers with the authors' names removed. Claude opens the sources to settle disputed claims. This works outside Git and takes no project files. You can also [name a skill or a research MCP server](skill/SKILL.md#trio-ask-question).

## Parallel work

```text
/trio Build a bill splitter for
three flatmates. Show each share,
account for every cent and keep
the split after a reload.
```

**Who pays the last cent?** Split `$10` three ways and round each share to `$3.33`. You've collected `$9.99`.

Each model writes a plan and judges all three plans with the authors' names hidden. Claude combines the best ideas into one proposal for your approval. It lists the behaviours you can test, who will build each part, the time estimate and the expected calls per milestone.

Suppose you agree that the first person listed pays the extra cent. Claude sets the interface in whole cents. With that shared decision, three tasks can start together.

| Member | What each can do with the agreed interface |
| --- | --- |
| **Claude** | Builds the page using sample results and saves the split in the browser. |
| **Codex** | Drafts the calculation for `split(1000, 3)` using integer division and a remainder. |
| **Gemini** | Writes tests for `[334, 333, 333]` and the sum of the shares, without seeing the implementation. |

**Roles change with the project.** Claude weighs dependencies, model capabilities, past results on similar tasks and remaining quota. Either teammate can research, design, diagnose a fault or draft code and tests. Both return text from read-only clients. Claude checks their work, applies it in a separate Git worktree and runs the project.

**The final check belongs to someone who built none of it.** A fresh Claude sub-agent gets the brief, the agreed checks and the running app. It works out the amounts by hand, enters `$10` and reloads the page. The shares should still read **`$3.34`, `$3.33` and `$3.33`**, in that order.

This example builds on [Trio's flatmate trial](docs/plan.md#5-steps). An independent tester caught all three faults deliberately introduced into a copy of the app, even though its 38 tests passed.

## A real run

One project let users connect a workspace to their own server. The first complete build passed its tests in **26 minutes**. The team still found a case where a server sending one byte at a time could keep everyone waiting.

![Five milestones took 164 minutes against a 120-minute estimate. Ten voting rounds and five follow-up reviews yielded 21 confirmed high-severity findings, four introduced by fixes. All nine acceptance checks passed.](docs/images/project-run.svg)

Of the 21 confirmed high-severity findings, four came from fixes to earlier problems. The [run record](docs/plan.md#5-steps) puts total work at **164 minutes**, including 37 minutes waiting for reviews. All nine acceptance checks passed. In three of the five milestones, only Claude and the tests checked the final repair.

## Merge rules

A single change and each milestone of a larger project follow the same process.

1. **Vote on the change.** Claude and Codex check the whole change against your request. Gemini votes on pages and text where present. This filter applies only to reviews and votes. The first vote normally allows 150,000 characters per reviewer, leaving room for repairs in the second.
2. **Resolve objections.** Missing requirements and faults that cause real harm can block a merge. Smaller findings go on a follow-up list. After two rounds, Claude can finish repairs with evidence and a focused review of the fixes. Missing requirements still need a vote once built. The report identifies final edits checked only by Claude and the tests.
3. **Check the exact commit.** Trio runs the project's checks on the single commit intended for the target branch. Leave `push to` unset for a local merge. Once you approve a remote in the profile, merges can push automatically.
4. **Keep a way back.** The report lists the commit, checks, unresolved findings and how to revert. A `Record:` line in the commit message links the change to its local run. Undoing a change creates a new revert commit.

If Codex or Gemini reaches its usage limit, Claude asks whether the others should stand in. With your yes, two approvals are enough until the limit resets, for a day at most. Each of those merges is marked, and the missing model reviews them once it's back. While Codex is out, Gemini receives the whole change, not only its pages and text.

> **Review limits.** Reviewers who agree can still be wrong, and the last repairs may have been checked only by Claude and the tests. For important changes, keep merges local and read the report before pushing. See the [voting rules](docs/reference.md#voting-and-merging) and [open findings](docs/reference.md#open-findings).

## Data and permissions

Before changing an existing project for the first time, Claude proposes a profile for your approval. Pick a branch that doesn't deploy. Check the effective settings with `/trio` after each edit. Saying **stop** pauses new sends and merges for that project until you lift the stop.

| Setting | What it controls |
| --- | --- |
| `may send` and `never send` | Which project files can go to OpenAI and Google. Use specific repository-relative paths. A single `/` allows the whole project, subject to exclusions. |
| `gemini.sees` | Which names count as pages or text. A custom list replaces the defaults. |
| `ask first` | Extra paths that need your decision before merging, alongside built-in rules for agent and CI files. |
| `merge into`, `checks` and `push to` | The target branch, local check command and optional remote. |
| `without` | A model at its usage limit, and until when the others stand in for it. |

If you edit the profile by hand, save it as UTF-8. Trio stops at a line it can't read, such as one with `..` in a path.

<details>
<summary><strong>What exactly leaves the machine?</strong></summary>

Trio prepares reviews from Git objects. Each review includes the commit subject, a diff and normally the full text of changed files. A vote also includes your request. For a modified file over 90,000 characters, Trio sends the diff alone.

Each client gets its own temporary copy. Trio disables web access for Codex and Gemini calls that carry project files. The Antigravity CLI also keeps its own conversation history.

Trio excludes common secret files, symlinks, submodules, binaries and non-UTF-8 content. Its pattern scan can miss credentials, including passwords inside URLs. Keep sensitive paths excluded and check the scope before sending. Use only public information in web questions.

Read the [material rules](docs/reference.md#material), [client limits](docs/reference.md#clients) and [open findings](docs/reference.md#open-findings) before using Trio on sensitive projects.

</details>

<details>
<summary><strong>Where do settings, progress and evidence live?</strong></summary>

- `~/.trio/projects/<id>/team.md` holds the project profile. [See a complete example](skill/work.md#1-the-settings-once-for-a-project).
- `project.md` and `log.md` beside it track assignments, decisions and the next step across sessions.
- `~/.trio/runs/<id>/<run>/` contains the material, answers, verdicts and check output. Treat these records as private.
- `~/.trio/models.md` holds observations from past tasks. Claude uses these when allocating work.

To see available models and the quota Codex and Gemini report, run the following in a terminal. Check Claude's quota separately.

```bash
python3 -I ~/.claude/skills/trio/quota.py
```

It also says when a model, the default model or an effort level has changed since you last ran it.

</details>

## Inside Trio

| Start here | What you'll find |
| --- | --- |
| [Skill](skill/SKILL.md) · [Single change](skill/work.md) · [Whole project](skill/project.md) | Instructions Claude follows for each kind of work. |
| [Git and client helper](skill/trio.py) · [Quota helper](skill/quota.py) | Python standard library code for preparing material, running clients and checking merges. |
| [Reference](docs/reference.md) · [Plan and trials](docs/plan.md) | Decisions, measured results, tested client versions and open findings. |
| [Offline tests](tests/test_trio.py) · [Live probes](tools/smoke.py) | Fake clients for local tests. Live probes use real subscriptions and synthetic material. |

Run the offline suite from the repository root.

```bash
python3 -I -B -m unittest discover -s tests -q
```

<details>
<summary><strong>Projects that informed Trio</strong></summary>

- Planning and bounded reviews draw on [skyhook-skills](https://github.com/skyhook-io/skyhook-skills), [Superpowers](https://github.com/obra/superpowers) and [adversarial-fix-loop-skill](https://github.com/cambium-earth/adversarial-fix-loop-skill).
- Independent answers and cross-checking draw on [Model Crosscheck](https://github.com/SameerKhan/model-crosscheck), [agent-council](https://github.com/yogirk/agent-council) and [Council Skill](https://github.com/tsenart/council-skill).
- [Orca](https://github.com/stablyai/orca) informed task dependencies and quota awareness, [Gas Town](https://github.com/gastownhall/gastown) the checks on the final commit, and [Entire](https://github.com/entireio/cli) the record in the commit message.

</details>
