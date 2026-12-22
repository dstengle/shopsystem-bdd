<!-- Outputs on this page are from real runs on 2026-11-10, plugin 0.33.0 (commit 7f60e57de), in a scratch clone of
this repository with a local bare remote and the suite's stand-in gh (tests/scripts/stub_gh.py). Item and batch
numbers (b250-b257, batch-34) are the clone's. Long paths are cut with `...`. The refusals of lines, the L1 clash
and "A line still says runs" are re-run on plugin 0.38.0 (2026-11-19); the ids and names of the batch outputs are
written as 0.38.0 gives them. The gh refusals of "Opening a batch is refused" are re-run on plugin 0.51.0
(2026-12-05); its other outputs are written as 0.51.0's scripts give them, with the clone's ids. -->

# Troubleshooting and FAQ

This page is for anyone who's just been told "no". It's organised by what you see: find the message, read what it
means, then do what it says. Most refusals come from the plugin protecting something on purpose, and each one
names what to fix.

Here's the most common one. You write a line the way you'd say it:

```refused
When an item is readied, the backlog service shall keep the item.
```

```text
refused: the verb ready takes a subject, which a passive leaves out: agent readies item
  parsed up to: When an
  nearest words: item, items, `item`, term, stem
  may follow: (none)
```

The parser read "When an" and stopped. Nothing may follow there, because a When clause starts with *who acts*:
"an item is readied" doesn't say who makes the request. Name the one who acts, and the line parses:

```requirement
When the person readies an item, the backlog service shall keep the item.
```

That's the pattern for the whole page. Read `parsed up to:` for where it stopped, `nearest words:` for words it
knows that look like yours, and `may follow:` for what it would have taken there.

## A line is refused

You'll meet these when you ask the session whether a line reads, when it adds a line to an item and when it readies
the item. They're all the same check. For the rules behind them, see [writing requirements](writing-requirements.md).

### "does not parse at …"

The line uses a word, or an order of words, the grammar doesn't have. Check `nearest words:`: a typo or a plural
shows up there. If your word is missing from the vocabulary, ask the session for the words you have: it lists every
one. Have it add the word (and the model element it names) first (see [recipes](recipes.md)), then write the line.

<a id="the-verb-run-takes-as-its-object-"></a>

### "the verb show takes as its object …"

```refused
When the person shows a batch, the backlog service shall return the batch.
```

```text
refused: the verb show takes as its object item or a kind of it: agent shows item
  parsed up to: When the person shows a
  nearest words: batch, batches, watch, watches, watched
  may follow: item
```

Every verb has frames: who does it, to what, and with which prepositions. A verb that names an operation takes the
operation's object, from the domain model: the backlog service shows an *item*. Pick a frame and fill it:

```requirement
When the person shows an item, the backlog service shall return the item.
```

You'll also meet this one when you put a state into the trigger, as in "shows a shaped item". The state goes in a
While clause instead:

```requirement
While an item is `shaped`, when the person shows the item, the backlog service shall return the status of the item.
```

### "… has no antecedent"

```refused
When the person shows an item, the backlog service shall return the status of the batch.
```

```text
refused: "the batch" has no antecedent: no earlier noun phrase, functional relation or declared indexical gives a batch
```

"The batch" means a batch the line has already mentioned, and this line mentions none. Either introduce it first
("a batch", or a relation that gives one, such as "the batch of the item" when a relation says an item has one
batch), or say "a batch".

### "… reads two ways" (R4)

```refused
While an item does not have a dependency, when the person lists the backlog, the backlog service shall return the item.
```

```text
refused: the While clause says "does not have a dependency", which reads two ways: say "has no dependency" or "a dependency that the item does not have"
```

"Does not have a dependency" could mean "has none at all" or "lacks one particular dependency". The message gives
you both wordings. Pick the one you mean:

```requirement
While an item has no dependency, when the person lists the backlog, the backlog service shall return the item.
```

### "more than one meaning"

```refused
When the person lists the backlog, the backlog service shall return every item that has a dependency and the dependency.
```

```text
refused: more than one meaning: "every item that has a dependency and the dependency" reads 2 ways
```

Does the item have "a dependency and the dependency", or does the service return "every item … and the dependency"? The
quoted words are where the two readings split. Rephrase so only one reading is left:

```requirement
While an item has a dependency, when the person lists the backlog, the backlog service shall return the item and the dependency.
```

### "the line has no trigger" (R12)

```refused
The backlog service shall keep an item.
```

```text
refused: the line has no trigger and neither "always" nor "never": it would oblige its response in every state
```

A "shall" with no When or If would have to hold every moment. Say what sets it off:

```requirement
When the person notes an idea, the backlog service shall keep an item.
```

A "shall not" or "only" line with no trigger is fine: forbidding something in every state is what it means.

### "the verb … is an action, and a While clause takes a state"

```refused
While the person lists the backlog, the backlog service shall return an item.
```

```text
refused: the verb list is an action, and a While clause takes a state
  parsed up to: While the person
  nearest words: lists, list, lints, its, listed
  may follow: `pr-reviewer`, `trial-runner`
```

While is for states (is, has, holds); When and If are for requests and other actions (shows, lists, keeps). A request
is something that happens, so it goes in When:

```requirement
When the person lists the backlog, the backlog service shall return an item.
```

## Readying an item is refused

When the session readies an item (`shop work ready`), it runs the readiness bar on a copy of `spec/` with the item's
lines applied to it. The refusal lists every reason at once, so you can fix them in one go; the session shows it to
you.

### An L1 clash

```text
work ready: b250 "The backlog keeps quiet about an item's title" is not passing:
  L1 items#r12 and #r31 clash: on "the person shows an item", r12 obliges and r31 forbids the backlog service to return a title
```

Your new line (r31) and a delivered one (r12) can't both hold: one says return, the other says don't. If you mean to
change r12, tell the session ("my line replaces items#r12"): the session puts r12 under `retired:` and your line takes its
place. If you didn't mean to contradict it, narrow your line with a While.

### A requirement with no scenario

```text
work ready: b255 "probe steps 3" is not passing:
  items: items#r31: refused: no translation of no there
```

The line parses, but `shop features generate` can't write its scenario, so nothing could test it. The bar names the
line. A requirement whose line translates but that no step can say is named as `<capability>#r<n> has no scenario: <why>`.
Reword it with a construct the step grammar has. The simplest fix is usually to split a negated relative clause
("no dependency that another item has") into a While clause of its own.

### An unsettled request line

```text
work ready: b252 "work show prints the status, asked" is not passing:
  line 1 of request q15 is unanswered, not settled: When the person shows an item, the backlog service shall return the status of the item.
```

The item came in from a request, and the request still has a line with no outcome. Ask Claude to take in the
request: it gives the line its outcome (accepted, a counter-proposal, or another outcome) with you. An item doesn't
get built while its asker is still waiting on an answer.

### A scenario that passes before the item is built

```text
work ready: b258 "work show prints the status" holds a line whose scenario passes before it is built:
  items#r31: its scenario "An item shown gives its status" passes on the lay, before the item is built
```

The item meets the readiness bar, but the behaviour its new line asks for is there already, or the line says too
little to tell it from what is there. The session runs the scenarios of the item's new lines on a scratch copy to find
this out while the item is being shaped, not when its batch opens. Say what is to be different, and the session rewords
the line; if it only says again what a delivered line says, it replaces that line or is taken out.

## Opening a batch is refused

When you ask the session to build what's ready (`shop work batch start`), it checks a few things before it writes
anything: that the batch's change has somewhere to go, and that the laid scenarios can run at all. A refusal here
leaves the backlog as it was, so once the cause is fixed you just ask again.

### "no shared store": the repository has no remote

```text
work batch start: no shared store: this repository has no remote `origin` to push the batch's branch to; add one (`git remote add origin <url>`) before opening a batch
```

A batch ends in a pull request, and that needs a remote to push the batch's branch to. The session looks for the
remote your base branch pushes to (its upstream's, else `origin`), and this repository has none, which is usual
for a repository that was only ever made on your machine. Make the repository on GitHub, then ask the session to
add a remote: "Add `https://github.com/you/notes.git` as origin and push main." Then ask for the batch again.

### "issue host denying access": gh is missing or not logged in

When gh isn't logged in, the session says:

```text
work batch start: issue host denying access: the issue host the batch's pull request is opened on cannot be reached from this session (gh auth status failed: You are not logged into any GitHub hosts. To log in, run: gh auth login); log in to it (`gh auth login`) before opening a batch
```

When gh isn't installed at all, the words in brackets are the system's instead:

```text
work batch start: issue host denying access: the issue host the batch's pull request is opened on cannot be reached from this session (gh auth status failed: [Errno 2] No such file or directory: 'gh'); log in to it (`gh auth login`) before opening a batch
```

The pull request is opened through GitHub's `gh` command, so the session runs `gh auth status` first. The part
in brackets is what gh (or the system) said. If gh is missing, install it ([cli.github.com](https://cli.github.com))
or ask the session to. Then log it in yourself with `gh auth login` in a terminal: it asks for your browser or a
token, so the session can't answer it for you. If you use another tool in gh's place, `$SHOPSYSTEM_WORK_GH`
names it.

### "its laid scenarios could not be run"

This one isn't a refusal: the batch opens, and among its lines the session reports something like:

```text
batch-34 building: t1 b251 "work show prints the status"
batch brief: .../.shop/worktrees/batch-34-driver/brief.md
driving instruction: graph-runner: run `... work batch run batch-34` in the background (Bash, run_in_background) and wait for the notice of its end, never polling it; its node runs' log: .../.shop/worktrees/batch-34-driver/node-runs.jsonl
b251 "work show prints the status": its laid scenarios could not be run, so they neither passed nor failed (`.../python3 -m pytest -q -p work_items` exited 2: E   ModuleNotFoundError: No module named 'notes'): "An item shown gives its status"
```

Before it opens a batch, the session lays the item's lines and runs their new scenarios once, to catch a scenario
that already passes before anything is built. Here the test run stopped before it reached any scenario: a test
file that can't be imported, a missing `conftest.py`, the step bindings not written yet. The part in brackets is
the command and pytest's first error line. The item is kept in the batch, but its tests will fail the same way
in the task. Ask the session to set up the tests ("Set up the tests so the scenarios run: pytest says No module
named 'notes'"), and see [adapters](reference/adapters.md) for what the tests run against.

## A batch stops

These come from the commands the batch's driver runs, and the driver fixes most of them itself. You'll see them in
Claude's report, if at all, never in your terminal.

### `shop work batch done`: uncommitted changes

```text
work batch done: t1 b251 "work show prints the status" has uncommitted changes in .shop/worktrees/batch-34-t1: scripts/backlog_cli.py
```

A task is done only when everything in its worktree is committed. Commit the file or throw the change away.

### `shop work batch done`: a commit cites no item

```text
work batch done: t1 b251 "work show prints the status": a commit on batch-34-b251 cites no item (an `Item: b251` line): b5c6deced "work show: print the status"
```

Every commit on a task's branch ends with a last paragraph `Item: b251`, so the history says why it was made. Amend
the commit's message (or reword it during a rebase) to add that line.

### `shop work batch done`: still in `unbuilt:`

```text
work batch done: t1 b251 "work show prints the status": still in unbuilt: items#r31
```

`shop work batch start` put the item's ids into the capability's `unbuilt:`, so their scenarios run as expected
failures. The commit that makes a scenario pass takes its id out of `unbuilt:`. Until then, the task isn't built.

### `shop work batch done`: the tests failed

```text
work batch done: t1 b251 "work show prints the status": the tests `python3 -m pytest -q -p work_items tests/scenarios/test_items.py` failed in .shop/worktrees/batch-34-t1 (exit 1):
...
E       AssertionError: ('the backlog service returns the status of the item i1', 'b1 "Title of i1"\n  status: idea\n ...')
...
FAILED tests/scenarios/test_items.py::test_an_item_shown_gives_its_status - As...
1 failed, 21 passed in 4.80s
```

The last twenty lines of the run come with the refusal. The command is `[batch] tests` of `.shop/delivery.toml`
(default `python3 -m pytest -q -p work_items`), less the tests the task's change does not reach. The task's agent fixes
the code and commits, and the driver tries `done` again.

### `shop work batch review`: a branch does not merge

```text
work batch review: t1 b251 "work show prints the status": batch-34-b251 does not merge: CONFLICT (content): Merge conflict in README.md into batch-34
```

Two branches changed the same lines. `review` puts everything back as it was, so nothing is half-merged. Resolve
it on the task's branch (rebase it onto `batch-34`, or change the file so it merges); the driver then tries `review`
again.

### `shop work batch review`: a fix cites no finding

```text
work batch review: batch-34: f1 b251 "work show prints the status" (fix now) has no commit citing it; fix it on batch-34-b251 with Finding: f1, or park b251
```

After a review with "fix now" findings, each fix commit carries `Finding: f1` beside its `Item:` line, and each open
finding needs a commit that cites it. The opposite case is refused too:

```text
work batch review: batch-34: 669c007c0 "README: the task edit taken out" on batch-34-b251 cites no open finding (a Finding: f<m> line); the open findings are f1 (b251)
```

The driver reads where to fix each finding from `shop work batch resume batch-34`.

### "not pushed: <remote>: <reason>"

Note an idea while the remote is away, and the session tells you:

```text
not pushed: origin: fatal: '.../gone.git' does not appear to be a git repository
b257 "an idea while the remote is away" idea
```

This one isn't a refusal. The command did its work and committed it; only the push failed, and the reason is git's
own. Fix the remote (network, credentials, a renamed repository), then ask the session to push again. A push that hangs gives up after
`$SHOPSYSTEM_PUSH_TIMEOUT` seconds (default 60).

## A file says `codified-1`

The session's commands refuse the file, generating the features and checking the spec alike:

```text
features: spec/capabilities/notes.md says `language: codified-1`: run `migrate upgrade`
v_p0  a spec file is not codified (no `language: codified-2`, or a capability in `codified-1`): recodify a capability in an item (`work line <item> --recodify <capability>`), else run `migrate upgrade`  (1)
    spec/capabilities/notes.md
```

Plugin 0.33 and later read only `codified-2`. Type "Upgrade this repository to the new plugin": the session shows the
pending steps and applies them once you type yes. [Upgrading](upgrading.md) walks through the lines it asks you to
reword.

A capability that the 1.0.0 upgrade left with no `language:` line, its headings `### [g<n>] r<n>@0.29` with a
`Restates:` line and no requirement, has no step pending. Recodify it in an item, `shop work line <item> --recodify
notes`, then draft each old line as a requirement with its own title, `shop work line <item> --into notes --group
"<title>" "<line>"`. Take the empty `[g<n>]` headings out of the file by hand, each 0.29 id listed under its
`## Dropped` with why (`- r<n>@0.29: <why>`): while the capability holds one, the item is not readied.

## A line still says "runs" (0.38.0)

The session's check of the spec says:

```text
v_p1  a requirement does not parse  (4)
    capability/example.org/notes/notes-cli/notes#r1, does not parse at runs (token 4 of 26)
    ...
v_t21  a context with a domain model imports the retired pack cli: run `migrate upgrade`  (1)
    bounded-context/example.org/notes/notes-cli, cli
```

Since 0.38.0 a line says a request in the domain's words, not a command: "When the person adds a note with a title",
not "When the person runs `notes add` with the `--title` option". `shop migrate upgrade` scaffolds the domain model, the
vocabulary and the CLI contract, imports the request pack in place of `cli`, and names each line to reword by file
and id; it rewords none. [Upgrading](upgrading.md#0380-the-domain-contract) walks through it.

## The tools

### `shop tools probe` says a grammar tool is missing

The session's probe of the tools says:

```text
...
grammar:
  gf missing: requirements cannot be parsed: `work request` and `spec check` refuse
  pgf 1.1
  clingo 5.8.2
  gf-rgl missing: the grammar over GF's RGL cannot be compiled
```

Start a new session: at its start it is told what is missing and mends it itself, without asking you. If a tool is
still missing after that, ask the session to install the grammar tools. The session installs GF 3.12 and the resource grammar library under `~/.local/share/shopsystem-bdd/`,
and the pinned `pgf` and `clingo` wheels into your project's interpreter. The tools it downloads are for Linux
x86_64 and macOS on Apple silicon: on an Intel Mac or Windows, open your project in an x86_64 Linux devcontainer and
start a session there.

### The first parse after a vocabulary change is slow

The grammar is built from your vocabulary and the model it names. Change an entry and the next parse compiles it
again.
In this repository that took 34 seconds, and the parse after it took 0.3 seconds. So write your terms first, then
your lines, and you'll wait once rather than after every word.

## FAQ

**Why can't I edit a line in `spec/`?** Scenarios, commits, reviews and requests cite a line by its id. If the
words under `items#r12` changed, every one of those would quietly point at something else. So a changed line
gets a new id and the old id goes under `retired:`. Tell the session which line yours replaces, and it does both.

**Why does every line name who acts?** Every scenario needs a When step, and a When step needs someone doing
something: the person, a session, a service. "When an item is readied" leaves a test with no one to call.

**Why aren't sample values in lines?** A line says what holds for every item, not one. The example data a scenario
runs with goes in the requirement's given block, which the session writes under its line.

**Why one review per batch, not per task?** One reviewer reads the whole pull request, so it sees how the tasks fit
together, and every task has already passed its tests at `shop work batch done`. It's also cheaper: in batch-32 the
review was 0.87 of 8.45 dollars.

**Do I have to use GitHub?** Not for the backlog, the lines, `shop spec` or `shop features`: those work in any git
repository, with or without a remote. A batch ends in a pull request and a request is an issue, both through `gh`
(or whatever `$SHOPSYSTEM_WORK_GH` names).

**What does the plugin keep outside my repository?** The grammar tools and LangGraph in `~/.local/share/shopsystem-bdd/` (or
`$XDG_DATA_HOME`) and the grammar wheels in your interpreter; compiled grammars and parses in `~/.cache/shopsystem-bdd/`;
and, in your git directory, the hooks' small state (the session `shop work quote` reads, what `shop work watch` printed)
and the batch lock. Batch worktrees sit in `.shop/worktrees/`, which is ignored.

**Can two sessions work at once?** Yes, with two limits. Batch commands take a lock, so several `done`s land one
after another. One batch is built at a time: a batch that awaits its merge holds no other back, but ask for a second
while one is building or in review and the session is told:

```text
work batch start: batch being built: batch-34 is building; one batch is built at a time, beside those awaiting their merge
```

And `shop work` commits nothing from a task's branch, so the backlog only moves on the base branch:

```text
work: batch-34-b251 is the branch of task t1 of batch-34; work commits nothing on a task's branch: run it in the base branch's checkout
```

**What does a batch cost, and how do I find out?** Ask Claude "what did that batch cost?". The session measures each
batch after its merge and keeps the measurement as a record; it reads that record back to you:

```text
totals
total             | value
------------------+----------------------
wall time         | 18 minutes 41 seconds
session time      | 20 minutes 6 seconds
...
cost              | 8.45
...
```

Cost is in US dollars at the dated price table in `scripts/measure_cost.py`. You can set your own prices under
`[prices]` in `.shop/delivery.toml`. A model with no price is listed as unpriced and left out of the cost. A `cost
difference` line says the cost measured of the agents' sessions is over 5 percent from the cost Claude Code gave for
them, with both figures: check the price of the model they ran on.

Next: [writing requirements](writing-requirements.md) for the rules behind these refusals,
[recipes](recipes.md) for the everyday fixes, or the [command reference](reference/commands.md).
