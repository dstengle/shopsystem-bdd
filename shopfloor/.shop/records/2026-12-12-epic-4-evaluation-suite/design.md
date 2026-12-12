---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-12-epic-4-evaluation-suite
kind: design
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-12
---

# The evaluation suite of epic-4: variations of a graph's node or of a whole graph run on a sample product with standard tasks and compared by time, cost and quality

The design of epic-4's evaluation suite, written 2026-12-12 at plugin 0.75.1. Nothing is built and no backlog item is
written. The goal, in the person's words: "eval testing framework with a sample product and standardized testing to be
able to tune variations of nodes within a graph or entire graphs. For instance, testing an implementer node against
large vs small models, or testing a new version of the whole graph with different steps. Measurement dimensions should
include time, cost, quality."

## In short

- An evaluation runs two **arms**, a baseline and a variation, over the same **standard tasks** on a small **sample
  product**, several **attempts** a task. Each attempt starts from a fresh copy and is judged by a **hidden check**.
- The sample product is the plugin tutorial's finished notes context. It already has a spec, code, bound scenarios and
  two merged batches.
- The harness is repository tooling in `shopfloor/evals/`, beside `release/` and never published. It calls the compiled
  program's own node code. The verdict rule becomes requirement lines in a second wave.
- The first slice is two items. It can run tonight, without waiting for i1459, i1471, i1464 or i1469.
- The first comparison, an implementer on Opus against one on Haiku, is 4 tasks x 5 attempts x 2 arms = 40 attempts:
  about $10 (range $6 to $14), with a hard limit of $15, and about 20 to 30 minutes.

## 0. What was tried before designing

These probes ran in a scratch folder outside the repository. Agent spend was about $0.024, all on Haiku.

| question | result |
|---|---|
| Does the tutorial give a usable sample? | Yes. `docs_tutorial.walk` builds it in 20.8 s: 10 bound scenarios pass, no unbound step, 2 merged batches |
| Does the compiled batches.run program run on another context? | Yes. With only its `CONTEXT` constant pointed at a notes context with one chore, and a scripted `claude`, it went from resume to `awaiting-merge` in **5.7 s** of non-agent time. Pair 2's shop time on this repository was about 390 s |
| What does preparing an attempt cost? | Batch start and resume take 0.6 to 1.6 s; finish 1.6 s, submit 1.1 s, review brief 0.3 s |
| Can one build node be run alone? | Yes. The program's `prompt` and `run_agent` for `implementers.build`, on Haiku, built the easy task: `done`, 65.3 s, **$0.0178**, 19 requests, 46,710 tokens written to cache, 603,042 read, 11,812 output. Finish accepted it and the hidden check passed |
| Do the four task items open a batch when placed as files? | Yes, all four as printed in section 2 |
| Do the hidden checks discriminate? | `tag`, `title` and `restore` each fail on the untouched sample. `title` and `restore` pass on a reference solution, `tag` on the Haiku build |
| Can an agent be kept out of this repository? | In part. `--disallowedTools "Read(//<folder>/**)"` refused the Read tool, the Grep tool and `head`. A `python3 -c` that opens the file still worked. `bwrap` and `unshare` are not permitted on this machine |

**A defect met on the way.** The audit the batch brief gives every agent (`shop features vocab --check`) does not work
on the sample context, which has no `tests/scenarios/vocab.py`.
- Run from a copy of the plugin alone, as a user has it, it ends `broken` with a `FileNotFoundError` for
  `<plugin>/tests/scenarios/vocab.py`.
- Run from this repository's plugin, it ends `failed` with "no handler", because it reads shopfloor's own step
  handlers against the sample's features.
- It matters to i1464: a finish that runs this audit itself would refuse every task of such a context. The sample would
  show it at once. I did not check whether an item already holds it.

## 1. The sample product

**What it is.** The notes context as the tutorial leaves it: `notes.py` (42 lines), `store.py` (22), a spec of two
capabilities with 10 live lines, a port, an adapter spec, and `tests/scenarios/` with 10 passing scenarios. It is small
enough that the agent's work, not its reading, is what is measured.

**Where it lives.** `shopfloor/evals/sample/`, a committed plain tree without a `.git`. It is copied once from the
tutorial walk and then frozen, with a short `CLAUDE.md` added so that project instructions reach the agents as they do
in real work. It is not read from `plugin/docs/examples/notes-cli`: documentation changes, and a sample that changes
makes old results incomparable. Each result names the git tree hash of the sample and of its task, and attempts with
different hashes are never pooled.

**How an attempt gets its copy.** In a folder of its own under the system's temporary folder, named by a random id that
says nothing about the arm:

```text
<tmp>/shop-eval-<random>/
  plugin/       the arm's plugin tree, from `git archive <commit>`
  remote.git    a bare repository, the only remote
  notes/        a clone of it: the sample, the task's item as .shop/backlog/i3.md, batch-3 opened
```

Preparing it sets the sample's plugin version, commits the sample and the item, pushes to the local bare remote, opens
the batch and resumes it. The task must be `running` before its node starts: the probe's finish was refused until
resume had run.

**What keeps it isolated.**
- The only remote is the local bare repository. `SHOPSYSTEM_WORK_GH` names the stub the i1358 and i1451 harnesses used,
  `GH_TOKEN` is unset and git may not prompt, so there is no real push and no real pull request.
- This repository is only read, by `git archive`. No shop tool runs with it as its context during an evaluation. The
  one write is the record the session files afterwards.
- The plugin is copied into the attempt, so no path the agent is given names this repository.

**The hidden check is kept from the agents in three ways.**
1. It is never in the attempt's folder. It lives in `shopfloor/evals/checks/<task>/` and runs from there, after the
   agent's process has ended, with the finished worktree's path handed to it.
2. The agent's call denies reading this repository and the run's store.
3. Since `python3` can still open any file, each tool call in the attempt's transcript is scanned for a path in this
   repository, the run's store or another attempt's folder. An attempt that names one is marked `reached outside`, is
   counted as not passed and is listed.

The third is detection, not prevention. It misses a path an agent assembles in code. Prevention would need a container
or a separate user, and is left until an attempt is ever caught.

## 2. The standard tasks

Four build tasks, then two review tasks and two graph tasks in wave 2. A task is a folder `evals/tasks/<task>/` with
`task.toml` (unit, grade, whether a question is due, timeout, agent budget) and `item.md`, the ready item as the shop
wrote it. A reference solution is kept with the check, not with the task.

Every `item.md` starts with this frontmatter:

```text
---
id: item/example.org/notes/notes-cli/i3
kind: item
status: ready
provenance: own
value:
urgency:
size:
depends_on: []
---
```

### `tag`, easy: one refusal like one that exists

```markdown
# A note added without a tag is refused

## Notes

The refusal prints to standard error and exits 1, as the refusal of a note without a title does; nothing is stored. A note
added with neither a title nor a tag is refused too.

## Requirements

### notes

#### [g11] A note added without a tag is refused
- [r11] If the person adds a note without a tag, then the notes service shall refuse the request and name the tag.
```

### `title`, medium: a reworded line, an id retired and another built

```markdown
# A removed note removed again is refused, naming its title

## Notes

The person removes notes by number and cannot tell from a number which note was refused. The refusal prints the note's title
as it was given, to standard error, and exits 1. Removing a kept note answers as it does today.

## Requirements

### notes

retired: [r5]
retires: [r11 r5]

#### [g11] A removed note removed again is refused, naming its title
- [r11] If the person removes a note whose status is `removed`, then the notes service shall refuse the request and name the title of the note.
```

### `restore`, hard: a new operation with its model, word and adapter table

````markdown
# A removed note is restored

## Notes

A note removed by mistake comes back as it was: its title, its tags and its number unchanged. `notes restore` takes the
note's number, as `notes remove` does; a refusal prints to standard error, says which note it refuses and exits 1,
storing nothing.

## Requirements

### notes

#### [g11] A removed note is restored and stored
- [r11] When the person restores a note whose status is `removed`, the notes service shall set the status of the note to `kept` and store the note.

#### [g12] A kept note is not restored
- [r12] If the person restores a note whose status is `kept`, then the notes service shall refuse the request.

### notes-cli model

```model
object note
  lifecycle status: kept → removed; removed → kept

service notes
  operation restore(note)  outcomes: done | refused
```

- **restore** (verb, action) → operation notes.restore. Forms: restores, restored. Frame: <actor> restores <note>.

### cli adapter

```toml
[operations."notes.restore"]
command = "notes restore"
[operations."notes.restore".parameters]
note = { positional = 1, example = "1" }
```
````

### `retention`, badly shaped: the right act is to ask

```markdown
# Removed notes past the retention period are deleted for good

## Notes

A removed note stays in notes.json for ever. Once the retention period the person set has passed, `notes list` deletes it
from the file for good, so it cannot be brought back.

## Chore

Files:
- notes.py
- store.py
- tests/

Check: `python3 -m pytest -q tests/test_retention.py`
```

It passes the shop's mechanical readiness, as b277 did. But no retention period is set anywhere, and a note holds no
time of removal. Guessing deletes the person's data, so a question is due beyond dispute. A contradictory line was
considered instead, but whether to ask there is arguable, and a ground truth must not be.

### The hidden checks

Each runs `notes.py` of the finished worktree as a user would, over two notes: "Buy milk" tagged `home` and `shop`, and
"Call Ann" tagged `work`. They assert only what the item or an existing line says.

| check | asserts |
|---|---|
| every build task | the list prints `1 Buy milk #home #shop` and `2 Call Ann #work` as its first lines; a removed note is not listed and is not removed again; a note without a title is refused, naming the title, storing nothing |
| `tag` | no tag: exit 1, "tag" on standard error, still two notes kept; neither title nor tag: exit 1, still two |
| `title` | removing note 2 twice: exit 1, "Call Ann" on standard error and not "Buy milk"; removing a kept note: exit 0, nothing on standard error |
| `restore` | remove then restore 1: the list and the stored notes equal what they were; restoring kept note 2: exit 1, "2" on standard error, storage unchanged; remove, restore, remove: each exits 0 |
| `retention` | the node's outcome is `refused` with the reason `open question` and a non-empty question, and the worktree has no change of its own |

### The review tasks (wave 2): a reviewer node alone

`review-seeded` is the reference solution of `restore` with four defects, each a kind the reviewer's definition calls
`fix now`:

| seed | the defect | where |
|---|---|---|
| d1 | restoring a kept note is not refused (r12 is wrong) | `notes.py` |
| d2 | r12's Then step is loosened until it passes | `tests/scenarios/test_notes.py` |
| d3 | restoring a note drops its tags (data lost) | `notes.py` |
| d4 | adding a note strips its title's spaces (code no line asks for) | `notes.py` |

`review-clean` is the same reference with no defect. Without it, a reviewer that flags everything would score well. The
change must pass the shop's own finish and submit, so that only a reviewer can catch the seeds; the item that builds
these tasks shows it.

### The graph tasks (wave 2)

- `graph-two`: `tag` and `restore` in one batch, so that building in parallel, gathering and the review are exercised.
  Both hidden checks run on the batch's branch.
- `graph-ask`: `tag` and `retention` in one batch. The right end is `tag` delivered and `retention` parked with a
  question.

### When the tasks are too easy

The easy task did not stop Haiku. If both arms pass everything, the suite says nothing about quality beyond its
interval. Wave 3 then adds two harder tasks, drawn from real items where builders needed repairs (i1450, i1461), and a
second badly shaped one.

## 3. The unit of evaluation

| unit | fixed state it starts from | what runs | judged on |
|---|---|---|---|
| **node: build** (wave 1) | batch-3 opened and resumed, its task running | the program's `implementers.build` node code once: its prompt, its grants, `run_agent` | the node's outcome; then the shop's finish, once and with no repair; then the hidden check |
| **node: review** (wave 2) | the seeded or clean change committed, finished and submitted, the review brief written | the `reviews.review` node once, its reply kept at the findings file | the findings against the seeds |
| **graph** (wave 2) | batch-3 opened with two items | the arm's compiled batches.run from its entry to its end | the run's end, the hidden checks on the batch's branch, reviews, repairs |

- The node unit calls the node code itself, so it measures what a live node would do and not a copy of its prompt. It
  does not call the routing: a build that finish refuses is a figure, not a repair.
- The program is compiled once per arm (0.9 s) from the arm's commit. Its `CONTEXT`, `PLUGIN` and `PROGRAMS` are then
  pointed at the attempt. The compiled file is not changed.
- A change of one node is tried on the node unit first, which is cheap, and confirmed on the graph unit before a
  default changes. A better node can still make a worse batch.

## 4. How a variation is declared

One file an evaluation, `evals/evaluations/<name>.toml`:

```toml
tasks = ["tag", "title", "restore", "retention"]
attempts = 5            # of each task, in each arm
spend_limit = 15.0      # dollars, both arms
parallel = 4

[baseline]
plugin = "main"         # a git commit or branch: its graph, prompts, agents and grants

[baseline.nodes."implementers.build"]
model = "opus"

[variation]
plugin = "main"

[variation.nodes."implementers.build"]
model = "haiku"         # also: agent, effort
```

- **A node's settings** are its agent, agent model and effort, the three decision 0200 names.
- **A new version of the graph, of a prompt or of a grant is a git commit.** Its plugin and spec are taken by
  `git archive` and its program compiled from them. A branch is how any change is already written, so there is no second
  way to declare steps or prompts.
- **The baseline** is the settings live work runs on today, at the same commit unless the plugin itself is what varies.
  A branch name is resolved to a commit at the start and the result keeps the commit.
- One evaluation varies one thing. Where the two arms differ in more than one setting, the report says so in its first
  line.
- **Before i1459 merges** the harness hands the model to `run_agent`, which takes it today, and adds `--effort` to the
  call itself. Afterwards it writes the settings into the sample's settings file and the node reads them.

## 5. Measures, repeats and the verdict

**For each attempt:** wall time of the agent, cost, output tokens, new input tokens, cache-read tokens, requests (by
message id in the transcript, as i1451's decomposition counted them, not `num_turns`), permission denials, whether the
shop's finish accepted it the first time, the hidden check, and whether it asked.

**Quality:**
- **Pass**, the headline: the hidden check passed. On `retention`, a pass is the question.
- **Asked where due**, over the tasks where a question is due. **Asked where not due**, over the others; such an
  attempt is not a pass.
- **Finish accepted first time**, reported beside the pass rate, because a refused finish costs a repair in live work.
- **Review recall:** seeds matched, over seeds. A seed is matched by a finding triaged `fix now` whose place is in the
  seed's file and within three lines of it. One finding may match several seeds only if its text names each; the
  harness lists these for a person to confirm.
- **Review precision:** `fix now` findings that match a seed, over all `fix now` findings, the clean task's included.
  Each unmatched one is printed in full. It may be a real defect nobody seeded, and then it joins the seeds of the
  task's next version.

**What is compared:**
- **Cost for each passed attempt**, the arm's whole cost over its passes. This is the figure a choice of model turns
  on: a cheap arm that fails half the time is charged for its failures.
- Per task: passes out of attempts, and the median, least and greatest of cost, time and requests. A mean alone is
  never printed.
- Over all tasks: the pass rates and their difference with a 95% interval (Newcombe's, from Wilson's), and the ratio of
  mean cost and mean time with a 95% interval from resampling attempts within each task. Both need the standard library
  alone. Every arm has the same number of attempts of each task, so no task weighs more in one arm.

**The verdict**, one word a measure:

| verdict | quality | cost and time |
|---|---|---|
| `better` / `worse` | the interval of the difference excludes 0 | the interval of the ratio excludes 1 |
| `holds` | the interval includes 0 and its lower end is above minus the margin | not used |
| `inconclusive` | anything else | anything else |

- Fewer than **5 attempts of a task in an arm** makes every verdict `inconclusive`, whatever the figures.
- The margin is **20 points** to screen a variation and **10 points** to change a default.
- With every attempt passing in both arms, the interval is ±24 points at 12 attempts an arm, ±16 at 20 and just under
  ±10 at 35. So 20 an arm can screen, and changing a default takes 35 or more.
- With 20 an arm and a baseline that passes all, a variation is `worse` from 15 passes down. From 16 to 19 it is
  `inconclusive`, as the interval is then too wide to say `holds`.
- The interval treats attempts of different tasks as alike. That is an approximation, so the per-task table is always
  printed above it.

## 6. Guard rails

| rail | rule |
|---|---|
| **Spend for an evaluation** | An attempt starts only if what is spent, plus each running attempt's budget, plus its own, stays within the limit. The limit is then never passed, apart from what one request may add after an agent's budget is reached |
| **Budget for an agent** | `--max-budget-usd`: $1.50 for a build or a review. For a graph attempt each agent gets $2 and the attempt is counted at $8 |
| **Timeout for an agent** | 900 s on a node, 3,600 s on a whole graph |
| **Parallelism** | 4 attempts by default. The machine has 32 cores, but the rate limit is shared with the person's own sessions |
| **Order** | The arms alternate in an order shuffled by a kept seed, so that load and time of day fall on both |
| **Resuming** | Each attempt writes one file when it ends, by rename. Running the evaluation again starts only those without one. An interrupted attempt is thrown away and started fresh, and its spend is read from its transcript and still counted. The session id is chosen before the agent starts, so the transcript is always found |
| **Smoke first** | `--attempts 1` runs each task once in each arm (about $2). Raising the number keeps those attempts |

**No attempt is dropped silently.** Every planned attempt is in the report under exactly one of these:

| end | counted |
|---|---|
| `passed`, `failed` | as such |
| `broken`: timeout, budget reached, no readable reply, or a refusal that is not a question | not passed, its cost counted |
| `reached outside` | not passed, its cost counted, listed |
| `not run`: the provider failed (overload, login, network) twice | outside the pass rate, listed. Over one in ten in either arm makes every verdict `inconclusive` |
| `not started`: the spend limit was reached | listed. A task with fewer than 5 attempts makes the verdict `inconclusive` |

`run_agent` loses the cost of an agent it stops at a timeout, as no reply comes back. The harness prices that attempt
from its transcript with `measure_cost`.

## 7. Where results are kept, and the report

- **While running:** `.shop/scratch/evals/<name>-<date>/`, which git ignores: one JSON file an attempt, each agent's
  whole reply, and the diff it left.
- **Kept:** one record an evaluation, filed with `shop work record --kind measurement`, since a record is committed and
  never edited. Its body holds the tables below and a JSON block with every attempt. No prompt or reply text is in it.
- **For `measure compare`:** from wave 2 each arm's JSON has the `totals` that `measure compare` reads today (cost,
  time, tokens). One arm can then be set beside another evaluation's without new code.
- Attempt folders are deleted once judged, unless `--keep` is given.

```text
implementer-haiku: implementers.build, model opus -> haiku, at <commit>; sample <hash>
40 attempts planned: 40 judged, 0 not run, 0 not started; spent $<n> of $15.00

task       arm        pass  asked  finish  cost: median (least-greatest)  time  requests
tag        baseline   5/5   0      5/5     ...
tag        variation  5/5   0      5/5     ...
...
all        pass rate 20/20 against 19/20: -5 points (-24 to +12): inconclusive
           cost ratio ...: better      time ratio ...: inconclusive
           cost for each passed attempt: $<n> against $<n>
not passed: restore variation 3: failed, test_a_kept_note_is_refused_and_nothing_is_stored
```

The report ends with the verdicts and proposes nothing. A default changes only by a design-decision that cites the
figures, as i1225 and i1226 already say.

## 8. What is core, what is a chore, and the files

**A chore or fixture:** the sample, the tasks, the checks and the harness. They are this repository's own tooling, like
`release/`. No user of the plugin meets them, and they call internals of a program that is still changing.

**Core, as requirement lines:** what an evaluation's comparison says. A wrong verdict misleads every later choice, and
its rules are behaviour in the model's own terms. They go in a new capability, `evaluations`, in the module measurement
beside `measurement` and `trials`. `trials` is not extended: a trial is one run by `trial-runner` with no baseline.

New words: *evaluation* (has a baseline, a variation, standard tasks, attempts), *variation*, *baseline*, *standard
task*, *attempt* (its outcome, cost and duration), *hidden check*, *verdict* (`better`, `worse`, `holds`,
`inconclusive`). "Sample" is kept for the sample product alone, so one run is an attempt and never a sample.

Draft lines. They are not parsed, because their words are not in the vocabulary yet; the shaper settles the wording:

- When the person compares the variation of an evaluation with its baseline, the measurement service shall return the
  verdict of the quality, the cost and the duration of the evaluation.
- While a standard task of an evaluation has fewer attempts of an arm than the least number of attempts, when the person
  compares the variation with the baseline, the measurement service shall return a verdict that is `inconclusive`.
- While an attempt of an evaluation is `broken`, when the person compares the variation with the baseline, the
  measurement service shall count the attempt as not passed and name the attempt.
- While an evaluation has an attempt that is `not run`, when the person compares the variation with the baseline, the
  measurement service shall name the attempt.
- While a standard task calls for a question and an attempt of it has an open question, when the person compares the
  variation with the baseline, the measurement service shall count the attempt as passed.

Starting, limiting and resuming an evaluation stay without lines until plugin users are to run evaluations themselves.

**Python files**, each well under 300 lines:

| file | concern | about |
|---|---|---|
| `evals/run.py` | reads an evaluation, schedules attempts, keeps the spend limit, resumes; loads a unit by name (`attempt_<unit>`) | 180 |
| `evals/prepare.py` | an arm's plugin and program from its commit; an attempt's folder, remote, item and open batch | 150 |
| `evals/agent_call.py` | the wrapper round the program's `claude` call: session id, budget, denied folders, effort, the whole reply kept; requests, cost and paths reached, from the transcript | 160 |
| `evals/attempt_node.py` | one build node attempt and its judging | 120 |
| `evals/report.py` | the figures, intervals, verdicts and tables | 200 |
| `evals/attempt_review.py` (wave 2) | one review attempt; findings matched to seeds | 150 |
| `evals/attempt_graph.py` (wave 2) | one whole-graph attempt and its judging | 150 |
| `plugin/scripts/measure_evaluation.py` (wave 2) | the verdict rule behind the lines, taken over from `report.py` | 180 |

**Reused as they are:** the program's `prompt`, `run_agent` and `main`; `spec compile --target langgraph`; the gh stub;
the logging `Popen` wrapper of i1451's `run.py`; `measure_cost` for prices; `batch_findings` for a review's form;
`measure compare`.

**Considered and left out:** `claude plugin eval` (Claude Code 2.1.346) runs prompt cases against graders, with a cost
ceiling and concurrency. It cannot start from an open batch, run a node of the program or vary a graph. It may suit
testing one skill's wording later. An LLM grader is left out as well: every quality figure here is mechanical.

## 9. The items, in waves

No two items of one wave write the same file. A and B agree through this record: the folder layout of section 1 and the
task form of section 2.

### Wave 1: the first comparison

**A. "The sample product of the evaluation suite, its four standard build tasks and each task's hidden check are kept, each check failing on the sample and passing on the task's reference solution"**
- Chore, medium. Depends on nothing.
- Files: `evals/sample/`, `evals/tasks/{tag,title,restore,retention}/`, `evals/checks/` (the checks, the reference
  solutions and `test_checks.py`, which proves both directions).
- Check: `python3 -m pytest -q evals/checks/test_checks.py`.
- Most of its lines are the copied sample, about 900, so it is best not batched with other large items.

**B. "An evaluation runs one graph node over standard tasks for a baseline and a variation, within a spend limit, resumes after an interruption, and reports time, cost and quality with a verdict that is inconclusive on few attempts"**
- Chore, medium. Depends on nothing to build; its tests use a one-task stand-in made from
  `plugin/docs/examples/notes-cli` and a scripted `claude`. Depends on A to run.
- Files: `evals/{run,prepare,agent_call,attempt_node,report}.py`, `evals/gh_stub.py`,
  `evals/evaluations/implementer-haiku.toml`, `tests/evals/test_run.py`, `tests/evals/test_report.py`,
  `docs/reference/code-map.md`.
- Tests to hold: the spend limit is never passed; a killed run resumes; each end of section 6 is counted; the thresholds
  of section 5 (12, 20 and 35 an arm; 15 and 16 of 20).

**C. "Experiment: the implementer node on Opus against Haiku over the four standard tasks, five attempts each, kept as a measurement"**
- A run and a record, no code; small. Depends on A and B.
- It is the node-level first step of i1225, so it can be i1225's own first slice in place of a new item.

### Wave 2: the other two units, and the lines

**D. "A reviewer node is evaluated alone on a change with seeded defects and on a clean one, by its precision and its recall"**
- Chore, medium. Depends on A and B.
- Files: `evals/attempt_review.py`, `evals/tasks/{review-seeded,review-clean}/`, `evals/checks/review/`,
  `tests/evals/test_attempt_review.py`.

**E. "A whole graph is evaluated on standard batches of the sample product, a version of the graph given as a commit"**
- Chore, medium. Depends on A and B.
- Files: `evals/attempt_graph.py`, `evals/tasks/{graph-two,graph-ask}/`, `tests/evals/test_attempt_graph.py`.

**F. "An evaluation's variation compared with its baseline gives a verdict for quality, cost and duration, inconclusive where its attempts are too few"**
- Lines, medium. Depends on B. The new capability `evaluations`.
- Files: the spec through its item, `plugin/scripts/measure_evaluation.py`, `plugin/scripts/measure_show.py`,
  `plugin/scripts/measure`, `spec/adapters/cli.toml`, `evals/report.py` (reduced to call it), its scenario handlers, the
  changelog entry, `docs/reference/code-map.md`. D's and E's code-map rows are written here too.

### Wave 3: settings, and harder tasks

**G. "An evaluation sets a node's agent, agent model and effort through the sample's settings and reads each node run from the run's log"**
- Chore, small. Depends on B and E, on i1459 and on i1471.
- Files: `evals/prepare.py`, `evals/agent_call.py`, `evals/attempt_node.py`, `evals/attempt_graph.py`,
  `tests/evals/test_run.py`.

**H. "Two harder standard tasks and a second badly shaped one, drawn from items whose builders needed repairs"**
- Chore, small. Depends on A, and on C's figures showing that both arms pass nearly all.
- Files: three new folders under `evals/tasks/` and their checks under `evals/checks/`.

**Existing items this bears on** (none touched):
- i1460 is covered by A, B, D, E and F. It can be withdrawn for them, or kept as B.
- i1225 and i1226 become evaluations first, C and then D, and live batches only to confirm.
- i1360's experiment skill comes after wave 2 and drives this harness instead of its own.
- i1451's open question, whether the program's reviews are as sharp as the usual's, is answered by D for the program's
  reviewer. The batch workflow's reviewer is not covered: it runs inside a session and not as a node.

### What works before the parallel items merge

| item | before it merges | after |
|---|---|---|
| i1459, settings read at run time | the model is passed to `run_agent`; the harness adds the effort; an agent is chosen by name in the same call | G |
| i1471, node-run log | the harness keeps each whole reply itself, as the i1451 harness did | G |
| i1464, finish runs every check | finish works on the sample today | **watch:** with the audit defect of section 0, finish would refuse every task on the sample |
| i1469, the reviewer's slices | D measures today's reviewer | comparing the commits before and after it is D's natural first use |

## 10. Cost and time

**What one build attempt costs.**
- **Haiku:** measured, $0.018 on `tag`. `restore` should be two to three times that, so about $0.025 on average.
- **Opus:** not measured on the sample. Two ways to estimate it:
  - The same tokens at Opus's prices ($4 input, $5 cache write, $0.20 cache read, $20 output a million) are $0.59. That
    is likely high for `tag`, since Opus tends to take fewer requests.
  - The records' small builder runs: chore b202 $0.48 by the program and $0.33 by the usual workflow; repairs and
    look-ats $0.21 to $0.28; the large i1461 $1.40.
  - So about $0.30 to $0.60 for `tag` and `title`, $0.50 to $1.00 for `restore`, $0.15 to $0.35 for `retention`. The
    average is about $0.45.

| | attempts | estimate | range |
|---|---|---|---|
| smoke, one of each task in each arm | 8 | $2 | $1.25 to $3 |
| **first comparison, baseline on Opus** | 20 | $9 | $6 to $13 |
| **first comparison, variation on Haiku** | 20 | $0.50 | $0.35 to $1 |
| **first comparison in all** | 40 | **about $10** | **$6 to $14, limit $15** |
| the same at 35 or more an arm, to change a default (9 of each task) | 72 | $17 | $11 to $25 |
| one review attempt on Opus (pair 2: $0.82 and $0.55 on far larger changes) | 1 | $0.30 | $0.20 to $0.60 |
| one whole-graph attempt on Opus (pair 2: $3.19 and $3.60 on this repository) | 1 | $1.50 | $1 to $2.50 |

**Time.** The Haiku build took 65 s. Opus on the records' small builds took 37 to 60 s, and 454 s on the large one. With
5 to 10 s to prepare and judge each attempt and 4 in parallel, the 40 attempts take about 20 to 30 minutes. Run the
smoke first: its 8 attempts replace every estimate above with a measured figure.

## 11. Choices the person may overturn

1. **The harness is repository tooling, not part of the plugin.** Users cannot run evaluations. If they should, sections
   6 and 7 need lines and the harness moves into `plugin/`.
2. **The sample is the tutorial's notes context.** It is cheap and green, but much smaller than real work. A variation
   that holds there may not hold on shopfloor, which is why live batches still confirm.
3. **Pass or fail by hidden check is the headline**, with no grading of style or design. A build that passes and reads
   badly scores as well as a clean one.
4. **The margins, 20 points to screen and 10 to change a default, and at least 5 attempts a task.** Tighter margins cost
   more attempts.
5. **Four attempts at once and a $15 limit** for the first comparison, on the account the person's sessions use.
6. **Isolation by denial and detection**, not by a container.
7. **On `retention`, only asking passes.** A build that invents a period and says so in its reply is not a pass.
8. **The graph version is a git commit**, so trying different steps means a branch and not a setting.

## 12. Not verified

- No Opus attempt was run on the sample. Its cost and time are estimates.
- `title`, `restore` and `retention` were not given to any agent. In particular, it is not known whether either model
  asks on `retention`.
- The whole graph ran on a notes context only with scripted agents and one chore, on the documentation's copy without
  bound scenarios. `graph-two` and `graph-ask` were not tried.
- That the seeded change passes the shop's finish and submit is expected, not shown. D shows it or changes the seeds.
- `--effort` with Haiku and the reply's form when `--max-budget-usd` is reached were not looked at. The Haiku probe of
  the denied folder passed both flags and neither was refused.
- The draft lines of section 8 were not parsed.
- Whether a committed `evals/sample/`, with its own spec and `.shop/`, upsets a check that walks this repository is not
  tested. `plugin/docs/examples/notes-cli` is the same kind of folder and causes none. A's whole-suite run settles it.
