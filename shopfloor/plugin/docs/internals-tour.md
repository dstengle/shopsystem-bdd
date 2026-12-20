<!--
Every output on this page but those named last is pasted from one real run, on 2026-11-10, of plugin 0.33.0 at commit
7f60e57de (main), in a throwaway clone with a local bare remote as origin and tests/scripts/stub_gh.py as $SHOPSYSTEM_WORK_GH.
Paths into the scratch directory are cut to `...`. In that run `shop work quote` was given `--transcript` with a
two-message transcript of the conversation below, because no live session's hook had kept one; in a session the
hook does that for you. The merge in stop 8 was made by hand on the bare remote, and $STUB_GH_STATE told the
stand-in gh that pull request #1 was merged at that commit. Stop 2's outputs and stop 5's scenario are re-run on
plugin 0.38.0 (2026-11-19, branch domain-contract), where the line is a request to the backlog service; in the later
stops' outputs the ids and names are written as 0.38.0 gives them (`items#r31` for 0.33's `items#r31`,
`test_items.py` for `test_backlog.py`).
Not from that run: "A quote read back" and "When an item is parked", which are this repository's own; stop 8's table of
batch-32; and "The product walk", pasted from a run on a copy of docs/examples/notes-cli/ (plugin 0.44.0, 2026-11-26).
-->

# A tour of the internals: what the session runs underneath, from an idea to a merged batch

This page shows the machinery, not how to use it: you never type these commands, the session runs them for you. It
follows one small feature all the way round the loop: from a sentence you type to Claude, to a requirement line, to a
scenario, to a reviewed pull request, to a delivered item. You'll see what you type, what Claude does underneath,
every command it runs and what each one printed. After the last stop,
[the product walk](#the-product-walk-from-what-you-type-to-each-jobs-trace) does the same for a product and its jobs.

The feature is real, and it lives in this repository's own `backlog` capability:

> `shop work show` prints the status of an item, not only its title.

The whole tour ran in a throwaway clone of this repository, with a local bare repository as `origin` and the
test suite's stand-in for `gh` (`tests/scripts/stub_gh.py`), so the batch, the pull request and the merge are real
but never touch GitHub.

```mermaid
flowchart LR
  S[you type it] --> I[item with lines] --> R[ready] --> B[batch] --> P[pull request] --> M[merged] --> D[delivered]
```

Commands are written as `shop work backlog` for short. On this tour Claude runs them; [how the commands are
run](reference/commands.md#how-the-commands-are-run) shows how to run one yourself.

## Stop 1: the idea

**You type:**

> When I run `shop work show` on an item I only get its title. I'd like it to print the status too, so I can see at a
> glance whether it's ready.

**Claude does:** it writes the idea down as an item, keeps your words, and shapes the item, because you've typed
clearly what you want.

```console
$ shop work idea "work show prints the status of an item"
b250 "work show prints the status of an item" idea
$ shop work quote "I'd like it to print the status too"
quote-24 "I'd like it to print the status too"
$ shop work shape b250 --note "quote-24: the person wants the status beside the title"
b250 "work show prints the status of an item" shaped
```

**What happened.** An *item* is one piece of work in the backlog: the file `.shop/backlog/b250.md`, committed
and pushed by each command. `shop work quote` copied your message, with the message around it, into
`.shop/quotes/24.md`, so the reason for this item is kept in your own words. `shop work shape` moved the item from
`idea` to `shaped`: it's understood well enough to write its lines. Nothing has been built, and nothing will be
until the item is `ready`.

### A quote read back

`shop work show` prints a quote with the turns around it. Here is one this repository keeps, the quote
[Working with the session](working-with-claude.md#why-your-words-are-kept) tells of:

```console
$ shop work show quote-20
quote-20 "Once 4.0 is done, take a new backlog item to make some nice …"
  session: 72e23fa5-6dee-49f3-a1d1-7e79096a0501
  date: 2026-11-10
...
the person, 2026-11-10T04:19:13.250000+00:00, cited:
I'm going offline. Please take care of pull requests and getting to 4.0.

Once 4.0 is done, take a new backlog item to make some nice user documentation for the plugin and then get to work on the backlog item. I trust you to make some delightful docs.
```

## Stop 2: the line

**Claude does:** it writes the requirement line, the one sentence that says what the backlog service must do. First it looks up
the words it may use.

```console
$ shop spec lexicon
actor (45)
  the person
  ...
  the backlog service
  ...
kind (205)
  ...
  item
  ...
  title
  ...
attribute (38)
  ...
  status (of item): `shaped` (adjective), `ready` (adjective), `in-batch` (adjective), `delivered` (adjective), `refused` (adjective), `withdrawn` (adjective), `idea` (noun), `needs-input` (noun)
  ...
event (138)
  ...
  return  [pack request]
  ...
  show
  ...
```

Everything it needs is there: *the person*, *the backlog service*, an *item*, its *title*, its *status*, the verb
*show*, which names the backlog service's operation `show`, and the request pack's *return*. A line can only use
words the lexicon has. It says what the person asks of the service and what the service answers; the command
`shop work show` is how the CLI asks, and no line names it.

### A first attempt, refused

Thinking of the item in front of you, the first draft says "a shaped item":

```console
$ shop spec parse 'When the person shows a shaped item, the backlog service shall return the status of the item.'
does not parse at shaped (token 6 of 19)
  parsed up to: When the person shows a
  nearest words: shaped, shape, `shaped`, shapes, mapped
  may follow: item
```

Read the refusal from the bottom. `parsed up to:` shows where the parser stopped: after "a". `may follow:` lists
what could come next: `item`, and not `shaped`. In this language a state isn't an adjective on a noun. It goes in its
own clause, **While**.

### The reword, read back

```reading
While an item is `shaped`, when the person shows the item, the backlog service shall return the status of the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant)]
  while [x1: item]
    status(x1) = `shaped`
  when
    request(e1, backlog.show, subject: x2, object: x1)
  response [x4: status]
    status(x1) = x4
    return(e2, subject: x3, object: x4)
```

That parses. The lines under it are its *form*, what `shop spec parse --form` says the line means. Read in plain
words: *while* there's an item x1 whose status is `shaped`, *when* the person asks the backlog service to show x1,
the service returns x1's status.

Reading the form shows the catch. This line promises the status only for shaped items, and you wanted it for every
item. A line that parses can still say the wrong thing, which is why Claude reads the form, not only the verdict.
So the While clause goes.

### One trigger, one line

There's one more thing to settle. The items capability already has a line with the same trigger:

```reading
When the person shows an item, the backlog service shall return the title of the item.
shall [x1: agent the person (constant), x3: service the backlog service (constant)]
  when [x2: item]
    request(e1, backlog.show, subject: x1, object: x2)
  response [x4: title]
    of(x4, x2)
    return(e2, subject: x3, object: x4)
```

That's `items#r12`. Two lines with one trigger and one condition become one line that says both things, so the
new line replaces r12 rather than sitting beside it. A requirement is never edited in place: the new line gets a
new id, and r12's id is retired.

```reading
When the person shows an item, the backlog service shall return the title of the item and the status of the item.
shall [x1: agent the person (constant), x3: service the backlog service (constant)]
  when [x2: item]
    request(e1, backlog.show, subject: x1, object: x2)
  response [x4: title, x5: status]
    of(x4, x2)
    return(e2, subject: x3, object: x4)
    status(x2) = x5
    return(e3, subject: x3, object: x5)
```

In plain words: when the person asks the backlog service to show any item x2, the service returns x2's title and
x2's status.
That's what you asked for.

```console
$ shop work line b250 --into items --retires items#r12 --group 'An item shown gives its title and its status' 'When the person shows an item, the backlog service shall return the title of the item and the status of the item.'
b250 "work show prints the status of an item": items#r31 When the person shows an item, the backlog service shall return the title of the item and the status of the item.
b250 "work show prints the status of an item": items#r31 retires items#r12
```

**What happened.** The line went into the item's `## Requirements`, not into `spec/` yet. It was given the
next free id of the capability, `r31`, in a new group `g31`, with `retired: [r12]` beside it. The spec itself only
changes when a batch applies the line, in stop 5. [Writing requirements](writing-requirements.md) has the do's and
don'ts this stop ran into.

### The job it serves

This tour's clone keeps no product file, so the line serves no declared job. In a shop that has declared its product,
Claude would also dedicate the new group to the job it does, on the same item, with `--serves`; the batch writes it as
the group's `serves:` line, and `shop spec trace <job>` then lists every requirement that does the job.
[The product walk](#the-product-walk-from-what-you-type-to-each-jobs-trace) runs those commands on
[the notes example](examples/notes-cli/README.md), which keeps its product and its jobs;
[Working with the session](working-with-claude.md#your-product-and-its-jobs) has the conversation above them.

## Stop 3: rate and ready

**Claude does:** it rates the item, then asks the readiness bar whether it can be built.

```console
$ shop work rate b250 --value medium-value --urgency medium-urgency --size small
b250 "work show prints the status of an item" shaped
$ shop work ready b250
b250 "work show prints the status of an item" ready
```

**What happened.** The rating gives the item its place in the backlog. `shop work ready` is the readiness bar: on a
copy of `spec/` with b250's lines applied to it, it checked that each line parses, that `shop spec logic` finds no clash with
the rest of the spec, and that `shop features generate` can write the group's scenario with no bracketed placeholder.
All three held, so the item moved to `ready`. Had one failed, `shop work ready` would have refused and named the reason.

Claude doesn't ask you to approve the line: the bar is the check. Whether it is built is yours: a ready item goes
into a batch once you give it the go-ahead (`shop work go-ahead`). You
can read every line in the item file or in the pull request.

## Stop 4: the backlog

```console
$ shop work backlog
## needs-input (1)
...

## ready (1)

| rank | item | title | provenance | value | urgency | size | score | waiting on |
|---|---|---|---|---|---|---|---|---|
| 1 | b250 | work show prints the status of an item | own | medium-value | medium-urgency | small | 4.00 | - |

## shaped (29)
...
```

**What happened.** Nothing changed: `shop work backlog` only reads. It prints one table a state, each in rank order
by score (value and urgency over size), with what each item waits on. b250 is the only `ready` item, and nothing
blocks it. When you type "build what's ready", this table is what Claude picks from.

## Stop 5: the batch starts

**You type:** "Build what's ready."

**Claude does:** it starts a batch.

```console
$ shop work batch start
batch-34 building: t1 b250 "work show prints the status of an item"
batch brief: .../repo/.shop/worktrees/batch-34-driver/brief.md
driving instruction: graph-runner: run `... work batch run batch-34` in the background (Bash, run_in_background) and wait for the notice of its end, never polling it; its node runs' log: .../repo/.shop/worktrees/batch-34-driver/node-runs.jsonl
```

**What happened.** A *batch* is ready items built together on one branch and closed by one pull request.
`shop work batch start` picked the ready items in rank order (here, one), moved b250 to `in-batch`, and made the branch
`batch-34` in its own worktree. On that branch, one commit applied the item's lines to
`spec/capabilities/items.md`: group g12 and line r12 out, g31 and r31 in, and `r31` added to the capability's
`unbuilt:` list. The same commit regenerated `features/items.feature`, where r12's scenario gave way to this one:

```gherkin
  @g31 @r31
  Scenario: An item shown gives its title and its status
    Given an item i1
    When the person shows the item i1
    Then the backlog service returns the title t1
    And the item i1 has the title t1
    And the backlog service returns the status of the item i1
```

Nobody wrote this scenario. `shop features generate` read it off the line's form: a Given for the item the trigger
names, the When from the request, a Then for each thing the service returns. The tags `@g31 @r31` tie it to its group and line.
It's the item's acceptance test.

The last line of the output is the *batch brief*: one file holding the batch, its task, its worktree and branch, the
rules every subagent follows, and where to stop.

## Stop 6: the build

**Claude does:** the session hands the brief to one fresh agent, the batch's *driver*. The driver runs
`shop work batch resume`, which gives each task its worktree, then sends one subagent to each task.

```console
$ shop work batch resume batch-34
batch-34 building: plan .shop/batches/34/plan.md
t1 b250 "work show prints the status of an item": running in .shop/worktrees/batch-34-t1 on batch-34-b250: build items#r31; then work batch done batch-34 t1, or work batch park batch-34 b250 --question <text>
```

The task's subagent works in `.shop/worktrees/batch-34-t1`. It starts with red. While `r31` is in `unbuilt:`, its
scenario runs as an expected failure:

```console
$ python3 -m pytest -q tests/scenarios/test_items.py -m r31
x                                                                        [100%]
1 xfailed in 2.11s
```

It takes `r31` out of `unbuilt:` and runs the scenario again. Now it fails for real, on its last Then:

```text
E       AssertionError: ('the backlog service returns the status of the item i1', 'b1 "Title of i1"\n  status: idea\n  provenance: own\n  value: medium-value\n  urgency: medium-urgency\n  size: medium\n  depends on: -\n')
FAILED tests/scenarios/test_items.py::test_an_item_shown_gives_its_title_and_its_status
1 failed in 2.13s
```

Look at the output in that message: `shop work show` was already printing `status: idea`. The step's handler didn't know
how to read `shop work show`'s fields, only `shop work backlog`'s table. So the build here is on the test side: the
handler learns to check a `shop work show` field, and the grammar's corpus gets r31's reading in place of r12's.

```python
    elif " of the item " in np and W.runs(step)[-1]["args"][1:2] == ["show"]:
        attribute, item = np[4:].split(" of the item ")
        wanted = W.field(B.item_file(step, item), attribute)
        assert "  %s: %s" % (attribute, wanted) in stdout.splitlines(), (step.text, stdout)
```

The scenario passes, and the subagent commits. `r31` leaves `unbuilt:` in the same commit that makes it pass, and
the message ends with the item it builds:

```text
a066f2764 work show prints the status of an item (items r31)

Item: b250

 grammar/corpus/spec/items.md         | 10 ++++++----
 spec/capabilities/items.md           |  2 +-
 tests/scenarios/backlog_handlers4.py |  4 ++++
 3 files changed, 11 insertions(+), 5 deletions(-)
```

Then the driver marks the task done:

```console
$ shop work batch done batch-34 t1
batch-34 t1 b250 "work show prints the status of an item": done
```

**What happened.** `shop work batch done` refuses a task until it's finished. It checked that the worktree is
clean, that every commit cites `Item: b250`, that nothing under `.shop/` changed, that `r31` is no longer
`unbuilt:`, and that the whole suite passes in the worktree. A refusal names which one failed and why. A question
the subagent can't settle doesn't come to you mid-build: the driver parks the item with `shop work batch park`, the rest
of the batch carries on, and you answer it later with `shop work answer`.

### When an item is parked

Nothing was parked on this tour. Here is an item of this repository's that was; `shop work backlog` lists it under its
own heading:

```console
$ shop work backlog
...
## needs-input (1)

| rank | item | title | provenance | value | urgency | size | score | waiting on |
|---|---|---|---|---|---|---|---|---|
| 1 | b7 | Close the generator gaps in spec_steps | own | high-value | medium-urgency | large | 1.67 | question: The item's lines fail the suite as applied, before any code: ... How are the gloss and r20 reworded? ... |
```

Claude records the answer you give it
([the conversation](working-with-claude.md#redirecting-or-telling-it-to-stop)), or you record it yourself. The item goes back
to `shaped`, the question and its answer kept on it, and it's shaped and readied again:

```console
$ shop work answer b7 "Reword the gloss as one sentence and give g20 its own trigger; retire readiness#r12; yes, change the three asserts."
b7 "Close the generator gaps in spec_steps" shaped
```

## Stop 7: the pull request and its review

**Claude does:** the driver merges the tasks into the batch branch, opens the pull request and has it reviewed once.

```console
$ shop work batch review batch-34
next: work batch brief batch-34, the pr-reviewer on it, then work batch reviewed batch-34
https://github.com/ex/ctx/pull/1
$ shop work batch brief batch-34
.shop/worktrees/batch-34-review-1/brief.md
```

`shop work batch review` merged each task's branch into `batch-34`, ran the tests, pushed, and opened a draft pull
request. (The URL is the stand-in gh's; on GitHub it's your repository's.) `shop work batch brief` wrote what the
reviewer reads: the batch's own commits and diff, each item's lines, the `tier: judgement` design-decisions, and
the runs of the repository's checks.

A fresh [`pr-reviewer`](../agents/pr-reviewer.md) agent reads the brief and replies with a findings file. Every
finding gets a grade (Critical, Important, Minor) and a triage (fix now, observation, drop). Here is the one this
batch got, saved at the brief's findings path:

```markdown
## Verdict

The batch builds b250: r31 replaces r12 and its scenario passes. No finding holds the merge.

## Findings

### Minor observation: the code already printed the status
- item: b250
- where: scripts/backlog_cli.py:203
`work show` printed `status:` before this batch, so the change is the line, its scenario and the handler's check of `work show`'s fields. Nothing to fix: the status is now promised and tested, where before it was only printed.
```

```console
$ shop work batch reviewed batch-34
batch-34 review 1: 1 finding -> awaiting-merge; the pull request https://github.com/ex/ctx/pull/1 is ready for the person's merge
```

**What happened.** `shop work batch reviewed` numbered the finding `f1`, recorded the review as
`.shop/batches/34/review-1.md`, posted it on the pull request, and marked the pull request ready. An observation
doesn't hold the merge, so the batch went to `awaiting-merge`. A *fix now* finding would have sent it back to
`building`: the fix goes on the item's branch with `Finding: f1` beside `Item: b250`, and the next review reads only
the fix. The driver stops here. It never merges.

## Stop 8: your part

**You do:** read the pull request and merge it. This is the one step that's always yours.

**Claude does:** once you tell it it's merged, it records the merge.

```console
$ shop work batch merged batch-34
batch-34 merged
$ shop work show b250
b250 "work show prints the status of an item"
  status: delivered
  provenance: own
  ...
```

`shop work batch merged` asked gh whether the pull request is merged, checked that its merge commit is in `main`, then
moved b250 to `delivered` and the batch to `merged`, and removed the batch's worktrees and branches. And there's
the feature, describing itself: showing b250 now promises its status, and the status is `delivered`.

Then Claude measures the batch:

```console
$ shop measure batch batch-34
.shop/records/measurements/2026-11-10-batch-34.md
$ shop measure show .shop/records/measurements/2026-11-10-batch-34.md
totals
total             | value
------------------+---------------------
wall time         | 2 minutes 49 seconds
...
review findings by grade
grade     | findings
----------+---------
Critical  | 0
Important | 0
Minor     | 1
...
knobs
knob          | value
--------------+-----------
batch_size    | 4
items         | 1
changed_lines | 35
size_limit    | 1000
reviews       | 1
readiness_bar | mechanical
...
```

`shop measure batch` reads the batch's window from git and its sessions from Claude Code's transcripts. The tour's
clone had no sessions to read, so its token and cost rows are all zero. Here is the same table from a real batch of
this repository, batch-32 (one item, b197, merged as pull request #46):

```text
cost by role
role         | sessions | session time          | output tokens | new input tokens | cache-read tokens | cost
-------------+----------+-----------------------+---------------+------------------+-------------------+-----
planning     | 2        | 4 minutes 31 seconds  | 8749          | 92153            | 2107797           | 1.06
implementing | 1        | 13 minutes 56 seconds | 72574         | 241907           | 19264287          | 6.51
review       | 1        | 1 minute 39 seconds   | 9455          | 106803           | 754237            | 0.87
fixing       | 0        | 0 seconds             | 0             | 0                | 0                 | 0
```

So "what did that batch cost?" has an answer: here, 8.45 in all, most of it the implementing.

## Stop 9: looking back

Here's where everything from the tour now lives:

| what | where |
|---|---|
| your words | `.shop/quotes/24.md` |
| the line, `items#r31`, in group g31 | `spec/capabilities/items.md`, with `r12` in its `retired:` |
| its scenario, `@g31 @r31` | `features/items.feature` |
| the item, now `delivered`, with its history in `git log` | `.shop/backlog/b250.md` |
| the batch, its task table and its review | `.shop/batches/34/plan.md`, `.shop/batches/34/review-1.md` |
| what it cost | `.shop/records/measurements/2026-11-10-batch-34.md` |

And this is the path b250 took, among all the ones an item can take. Each arrow is the command that moves it:

```mermaid
stateDiagram-v2
  [*] --> idea: work idea
  idea --> shaped: work shape
  shaped --> ready: work ready
  ready --> in_batch: work batch start
  in_batch --> delivered: work batch merged
  in_batch --> needs_input: work batch park
  needs_input --> shaped: work answer
  in_batch --> ready: work batch abandon
  idea --> refused: work refuse
  shaped --> refused: work refuse
  idea --> withdrawn: work withdraw
  shaped --> withdrawn: work withdraw
  ready --> withdrawn: work withdraw
  needs_input --> withdrawn: work withdraw
  state "in-batch" as in_batch
  state "needs-input" as needs_input
```

b250 went straight down the middle: `idea`, `shaped`, `ready`, `in-batch`, `delivered`. An item that raises a
question mid-batch goes to `needs-input`, and your answer sends it back to `shaped`, so its lines are checked again
before it's built. An abandoned batch puts its items back to `ready`.

Look at what you did on the whole tour: you typed one sentence, and you merged one pull request. Everything between
was Claude, checked at each step by a tool that could refuse it.

## The product walk: from what you type to each job's trace

The tour above served no declared job. This walk is the machinery under
[the conversation about your product and its jobs](working-with-claude.md#your-product-and-its-jobs), on the notes
tool, as [`docs/examples/notes-cli/`](examples/notes-cli/README.md) keeps it. That folder is where these steps
**end**, before the driven port it went on with ([the tutorial's step 10](tutorial.md#10-a-driven-port)): its product
file and the `serves:` lines of its first requirements are what they write. To replay them from their start, take the folder
as the tutorial's step 9 leaves it into a git repository of its own, take out `.shop/product/`, every `serves:` line
and the requirement r5 of `spec/capabilities/notes.md`, run `shop spec annotate` and `shop features generate`, and commit.

### The product, its actor and its jobs

From what you type, Claude names the product and its one actor, then writes each thing the writer wants done as a job.
Finding notes and clearing them out make no sense before notes are kept, so those two jobs **need** `keep-notes`:

```console
$ shop spec product example.org/notes --purpose "Keep a writer's passing thoughts at hand."
declared the product example.org/notes
$ shop spec actor "the writer"
declared the product actor the writer
$ shop spec job keep-notes --actor "the writer" --statement "When a thought comes up, the writer wants to note it down, so they can find it later."
declared the job keep-notes
$ shop spec job find-notes --actor "the writer" --statement "When the writer sits down to write, the writer wants to see every note they kept, so they can pick one up." --needs keep-notes
declared the job find-notes
$ shop spec job clear-notes --actor "the writer" --statement "When a note is done with, the writer wants to remove it, so they can keep the list short." --needs keep-notes
declared the job clear-notes
```

Then the product's domain map: one core subdomain for the three jobs (each job given with its own `--serves`), this
bounded context addressing it under the id `shop migrate init` gave it, each job assigned to it, and the writer
mapped to the actor this context's model already calls "the person":

```console
$ shop spec subdomain note-keeping --type core --serves keep-notes --serves find-notes --serves clear-notes
declared the subdomain note-keeping
$ shop spec context bounded-context/example.org/notes/notes-cli --addresses note-keeping --shop example.org/notes/shop
declared the bounded context bounded-context/example.org/notes/notes-cli kept by example.org/notes/shop
$ shop spec assign keep-notes --to bounded-context/example.org/notes/notes-cli
assigned the job keep-notes to the bounded context bounded-context/example.org/notes/notes-cli
$ shop spec assign find-notes --to bounded-context/example.org/notes/notes-cli
assigned the job find-notes to the bounded context bounded-context/example.org/notes/notes-cli
$ shop spec assign clear-notes --to bounded-context/example.org/notes/notes-cli
assigned the job clear-notes to the bounded context bounded-context/example.org/notes/notes-cli
$ shop spec plays "the writer" --in bounded-context/example.org/notes/notes-cli --as "the person"
mapped the product actor the writer to the person in the bounded context bounded-context/example.org/notes/notes-cli
```

**What happened.** Each command was one commit of `.shop/product/product.toml`. An id out of its form would have been
refused, and so would `shop spec plays` if the model held no such actor: in a new context it waits until the first
batch is merged. A declaration made wrongly is taken back with `shop spec unassign` or `shop spec drop job`,
`drop actor`, `drop subdomain` or `drop context`, each refused while something still refers to what it drops, naming
all of it at once; then it is declared again. `shop spec reassign` moves a job to another bounded context and keeps
the earlier assignment.

### The check, with nothing serving a job

With the product declared and no group dedicated to a job, every job is unserved:

```console
$ shop spec check
warning w_unreached_sub  a subdomain of a job held here whose trace reaches no bounded context that addresses it  (3)
  remedy: expected in a new bounded context until the job's trace reaches a bounded context that addresses the subdomain, once the lines serving the job are merged
    clear-notes, note-keeping
    find-notes, note-keeping
    keep-notes, note-keeping
warning w_unserved_cap  a capability serves no job  (1)
  remedy: expected in a new bounded context until a requirement group of the capability serves a job of the product (`shop work line <item> --serves <cap>#g<n> <job>`)
    capability/example.org/notes/notes-cli/notes
warning w_unserved_job  a job nothing serves  (3)
  remedy: expected in a new bounded context until a requirement group serves the job (`shop work line <item> --serves <cap>#g<n> <job>`)
    job/example.org/notes/notes-cli/clear-notes
    job/example.org/notes/notes-cli/find-notes
    job/example.org/notes/notes-cli/keep-notes
warning w_untriggered_actor  a product actor of a job held here whose actor here triggers no line of the job's trace  (3)
  remedy: expected in a new bounded context until a line the actor here triggers serves the job, once that line is merged
    clear-notes, the writer
    find-notes, the writer
    keep-notes, the writer
0 violations, 10 warnings, 0 unresolved references, 0 file problems
```

These are warnings, not errors: they say what is still to do.

### Each requirement dedicated to its job

Claude dedicates each existing requirement to its job on an item, by its id (in a capability written in groups, by
the group's). The behaviour you added gets a new line, and a job too:

<!-- docs: context docs/examples/notes-cli -->
```console
$ shop work idea "The notes serve the writer's jobs"
b1 "The notes serve the writer's jobs" idea
$ shop work shape b1 --note "Dedicate each line of notes to the job it does, and refuse removing a removed note."
b1 "The notes serve the writer's jobs" shaped
$ shop work line b1 --serves notes#r1 keep-notes
b1 "The notes serve the writer's jobs": notes#r1 serves keep-notes
$ shop work line b1 --serves notes#r2 keep-notes
b1 "The notes serve the writer's jobs": notes#r2 serves keep-notes
$ shop work line b1 --serves notes#r3 find-notes
b1 "The notes serve the writer's jobs": notes#r3 serves find-notes
$ shop work line b1 --serves notes#r4 clear-notes
b1 "The notes serve the writer's jobs": notes#r4 serves clear-notes
$ shop work line b1 --into notes --group "A removed note is not removed again" 'If the person removes a note whose status is `removed`, then the notes service shall refuse the request.' --serves clear-notes
b1 "The notes serve the writer's jobs": notes#r5 If the person removes a note whose status is `removed`, then the notes service shall refuse the request.
b1 "The notes serve the writer's jobs": notes#r5 serves clear-notes
```

`shop work ready` takes a shaped item, never an idea, so the idea is shaped first: `shop work shape` gives it its
shaping note, the sentence that says what the item is to do. Without `--note` it is refused, naming the option
(`has no shaping note; give it one with the --note option`).

`--serves <job>` goes with the line it dedicates: after the line's text, as here, or before it. A job the product does
not hold is refused, so a typo in a job's id can't slip through:

<!-- docs: context docs/examples/notes-cli -->
```console
$ shop work line b1 --serves notes#r1 write-notes
work line: --serves: the product holds no job write-notes
```

An item whose only lines are `--serves` pairs is ready too: the pairs alone would pass the readiness bar. Here the
item also holds r5, the behaviour you added.

### The trace before the batch

The pairs are on the item, not yet in `spec/`, so a plain `shop spec trace` says nothing serves the job and points at
the item. With `--item`, the session reads the trace with the item applied to a copy, and checks it the same way;
nothing in `spec/` changes:

<!-- docs: context docs/examples/notes-cli -->
```console
$ shop spec trace keep-notes
spec: job keep-notes is served by no requirement group; the item b1 holds one that serves it: trace it with --item b1
$ shop spec check --item b1
0 violations, 0 warnings, 0 unresolved references, 0 file problems
$ shop spec trace clear-notes --item b1
the trace of the job clear-notes:
  notes#r4 (serves the job by its own line): When the person removes a note, the notes service shall set the status of the note to `removed`.
  notes#r5 (serves the job by its own line): If the person removes a note whose status is `removed`, then the notes service shall refuse the request.
  notes#r1 (needed job keep-notes: serves the job by its own line): When the person adds a note with a title and a tag, the notes service shall keep the note under the tag.
  notes#r2 (needed job keep-notes: serves the job by its own line): If the person adds a note without a title, then the notes service shall refuse the request and name the title.
```

Ten warnings down to none. Each line of the trace says why it's there: it serves the job itself, or is brought by a
job it needs.

### The batch, and the trace after it

```console
$ shop work ready b1
b1 "The notes serve the writer's jobs" ready
work ready: warning: precedence notes#r4: the If line notes#r5 takes precedence over it on its trigger
$ shop work batch start
batch-1 building: t1 b1 "The notes serve the writer's jobs"
batch brief: .../.shop/worktrees/batch-1-driver/brief.md
driving instruction: graph-runner: run `... work batch run batch-1` in the background (Bash, run_in_background) and wait for the notice of its end, never polling it; its node runs' log: .../.shop/worktrees/batch-1-driver/node-runs.jsonl
```

The batch writes each pair as its requirement's `serves:` line in `spec/capabilities/notes.md`, and r5 with its scenario.
Once its pull request is merged, the trace needs no `--item`. On the example as it's kept, since its driven port, the
traces hold the lines that request the port and the port lines that govern what they request:

<!-- docs: context docs/examples/notes-cli -->
```console
$ shop spec --root docs/examples/notes-cli trace keep-notes
the trace of the job keep-notes:
  coordination: port request
  notes#r2 (serves the job by its own line): If the person adds a note without a title, then the notes service shall refuse the request and name the title.
  notes#r6 (serves the job by its own line): When the person adds a note with a title and a tag, the notes service shall store the note under the tag.
  notes#r9 (serves the job by its own line): When the note storage service completes the request to store a note, the notes service shall keep the note.
  note-storage#r1 (governs the operation notes#r6 uses): When the notes service stores a note, the note storage service shall keep the note.
$ shop spec --root docs/examples/notes-cli trace find-notes
the trace of the job find-notes:
  coordination: port request
  notes#r7 (serves the job by its own line): When the person lists the notes, the notes service shall fetch the notes.
  notes#r10 (serves the job by its own line): When the note storage service returns the request to fetch the notes, the notes service shall return every note.
  note-storage#r2 (governs the operation notes#r7 uses): When the notes service fetches the notes, the note storage service shall return every note.
  notes#r2 (needed job keep-notes: serves the job by its own line): If the person adds a note without a title, then the notes service shall refuse the request and name the title.
  notes#r6 (needed job keep-notes: serves the job by its own line): When the person adds a note with a title and a tag, the notes service shall store the note under the tag.
  notes#r9 (needed job keep-notes: serves the job by its own line): When the note storage service completes the request to store a note, the notes service shall keep the note.
  note-storage#r1 (needed job keep-notes: governs the operation notes#r6 uses): When the notes service stores a note, the note storage service shall keep the note.
```

**What happened.** Nothing was written: the trace is derived from the `serves:` lines and the jobs' needs each time.
[The product commands](reference/commands.md#shop-spec-product) have every option.

**Next:**

- [Working with the session](working-with-claude.md): what to type, and what happens when you type it.
- [Concepts](concepts.md): items, batches, lines and the rest, each in one place.
- [Writing requirements](writing-requirements.md): the language this tour's line is written in, with its do's and
  don'ts.
- [Recipes](recipes.md): short answers to "how do I ...".
