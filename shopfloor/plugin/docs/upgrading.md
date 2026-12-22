<!-- Outputs on this page are from real runs on 2026-11-10, plugin 0.33.0 (commit 7f60e57de): a 0.32.1 repository
built from the 0.33.0 upgrade's test fixture (tests/scripts/test_migrate_upgrade_cnl4.py), upgraded and reworded.
The 0.38.0 section's are from 2026-11-19, plugin 0.38.0: the frozen 0.37 notes-cli copy
(tests/scripts/fixtures/upgrade-0.37/), upgraded. The "From 0.44 to 0.45" section's are from 2026-11-26: the plugin's
scripts at batch-169 with plugin.json at 0.45.0, as the release writes it, on a copy of docs/examples/notes-cli/ at
0.44.0 given the entries and the line the section names (r6 parsed with plugin 0.44.0). -->

# Upgrading

This page takes a repository from an older plugin release to this one. You don't run the upgrade yourself: type
"Upgrade this repository to the new plugin." and the session runs it, shows you its report and, with you, rewords
what it names. Each section below says what one release's upgrade does, so you know what the session is about to
change; the newest release comes first, as in the [changelog](../CHANGELOG.md). The commands it runs are in [the command reference](reference/commands.md). Read [Versions](#versions) first
if your `.shop/plugin-version` says a number from 1.0.0 to 4.1.0.

## Versions

The plugin's versions are 0.y.z until 1.0 (design-decision 0092, "Versions are 0.y.z until 1.0"):

- **y** goes up for a large or incompatible change: one that needs `shop migrate upgrade`, or rewording lines, or that
  removes a command, or changes the scenarios `shop features generate` writes so that a repository's handlers must
  change. It counts past .9 to .10 (0.9, 0.10, 0.11).
- **z** goes up for a non-breaking update: a fix, or something new that changes nothing that works.
- **1.0.0** is a decision of its own, taken when the plugin is ready for it, not the next step of y.

A release bumps `version` in `.claude-plugin/plugin.json` by that rule, and its section in the
[changelog](../CHANGELOG.md) is headed with the new number.

The releases made as 1.0.0 to 4.1.0 were renumbered into this series in 0.34.1, continuing the releases 0.1 to 0.29:

| released as | now |
|---|---|
| 1.0.0 codified requirements | 0.30.0 |
| 2.0.0 the workflow simplified | 0.31.0 |
| 2.1.0 requests exchanged through GitHub issues | 0.31.1 |
| 2.2.0 decisions and records written by command | 0.31.2 |
| 2.3.0 work pushes its commits | 0.31.3 |
| 2.3.1 a batch runs in one fresh agent | 0.31.4 |
| 2.4.0 the request watch wakes on GitHub's events | 0.31.5 |
| 3.0.0 verb frames | 0.32.0 |
| 3.0.1 the scenario of a negated response with a recipient | 0.32.1 |
| 4.0.0 the controlled language 4 | 0.33.0 |
| 4.1.0 value kinds | 0.34.0 |

`shop migrate` reads only the new numbers. A repository whose `.shop/plugin-version` holds an old one reads as above
the plugin, and the session is told to update the plugin. Rewrite the file by hand with the table: a repository on
3.0.1 writes `0.32.1`, one on 4.1.0 writes `0.34.0`. Commit it, then reinstall the plugin once: Claude Code keeps
installs by version and may not move from 4.1.0 down to 0.34.1. `shop migrate status` then lists what is pending, if
anything.

## Items given their origin

In the release after 0.88, an item's provenance is worked out from its origin, the one thing it came from, and
`shop migrate upgrade` gives the items you have theirs, their notes unchanged:

- **The origin** of an item without one is the item it derived from; else the request it was taken in from; else the
  one quote its first note names, or the one review finding, or the one batch.
- **An item with none of these** reads `not-known`. Give it one with `shop work link origin` where you know it.
- **`own` and `peer` are gone**: an item kept as `peer` with no origin reads `other-bounded-context`, one kept as
  `product` stays so.

## Batches driven by the graph runner

From the release after 0.78, every batch is driven by the graph runner: the batch workflow no longer drives one, and
the driver setting `[batch] driver` of `.shop/delivery.toml` is gone. You change nothing: `shop work batch start`
prints the request that starts the graph runner, and the session follows it.

- **The graph runner needs LangGraph 1.3.0**, which `shop tools install` installs. While it is missing,
  `shop work batch start` says so, naming the version and the command that installs the toolchain: run it once.
- **A run of the graph that ends refused or broken** holds the batch no more: once what it names is settled, the
  session runs the graph runner on the batch again.
- **A `[batch] driver` your settings still hold** is read by nothing: take it out of `.shop/delivery.toml` when you
  next edit it. `shop work settings set` no longer takes `batch.driver`.

## From 0.89 to 0.90

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**You are told when the plugin has changed (0.90.0).** A session's start says it to you directly, for each context of the shop that is behind: whether an upgrade is needed and how to ask for it.

**An item is not readied when a scenario of a new line passes already (0.90.0).** `shop work ready` names the line; reword it, or take it out.

**The timings of a batch are its own context's (0.90.0).** Those kept before this release name no context, so a batch opened before it is measured without them.

## From 0.88 to 0.89

**Two upgrade steps of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository to the new plugin." The steps give each item its links to the quotes and design-decisions its notes name, and its origin; the notes stay as they are. In a shop of several bounded contexts, run the upgrade in each.

**An item's provenance is worked out, no longer chosen (0.89.0).** It says who raised the item, `human`, `self`, `other-bounded-context`, `product` or `not-known`, from the item's one origin (`shop work idea --origin`, `shop work link origin`). `own` and `peer` are gone, and `--provenance` takes `self` alone.

**The decisions an agent reads are those its item is linked to (0.89.0).** Link them with `shop work link decision`; the batch and review briefs give their whole text, in place of the list of every judgement decision. A decision for whatever code is written is marked with `shop work decision --amend <decision> --audience "any code"`.

**`shop spec list decisions` gives short names (0.89.0).** With `--json`, `short_name` is in place of `id`.

**A read may be declared a query (0.89.0).** Its plain requirements are then derived, and a written requirement that restates one fails `shop spec check`: retire it.

**The page of an item is an app (0.89.0).** Nothing is to be installed; its data is at `/artifact.json`.

## From 0.87 to 0.88

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**The work page is an app (0.88.0).** `shop work open --work` opens a page built with MUI, shipped built in the plugin: nothing is to be installed. What it shows is also at `/work.json`.

**The agents that build and fix a batch may run npm (0.88.0).** They may run `npm ci --ignore-scripts` and `npm run` alone; look at any change of a lock file before you merge a batch. No other agent has npm.

**A question no longer ends an item's part in a batch (0.88.0).** Another agent settles it first, and may change the item's own lines; the question and its answer are kept in the item's notes. An item is parked when the answer is yours to give.

**New warnings of `shop spec check` (0.88.0).** `w_interface_word` names a requirement that uses a word of an interface, and `shop spec logic` warns of a line that relates a thing to itself; neither refuses.

**A context may have its tests run by the batches of others (0.88.0).** `[context_checks]` in `.shop/delivery.toml` says which paths they check.

## From 0.86 to 0.87

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**Requirement groups are gone (0.87.0).** A capability still in groups is refused by `shop spec check`, `shop work ready` and `shop work batch start`, naming it: run `shop migrate upgrade` (its 0.86.0 step writes each group of one requirement as that requirement and moves your tests' group ids), then `shop features generate` and your suite. Every command, page and doc names requirements (`<capability>#r<n>`) where it named groups; `shop work line --serves`, `--graph` and `--given` take a requirement.

## From 0.85 to 0.86

**The requirement groups upgrade step (0.85.0) runs again.** `shop migrate upgrade` writes each requirement group of one requirement as that requirement (its heading, serves line and given block), and rewrites each group id a test module names (a quoted `"g<n>"` key or an `@g<n>` tag) to that requirement's id, so the scenarios pass as before. A capability it cannot write so (an empty group, a group line the form has no place for, an unclosed given block) stays in groups with its tests' ids; a group id no bound capability has, or one of a group of several requirements, is named and kept. Run `shop features generate` and the suite after it. Upgraded with 0.85.0 already: revert that upgrade's commit first.

**The requirement groups step is keyed 0.86.0 (0.86.1).** On 0.86.0 a repository that recorded 0.85.1 or 0.85.2 while the step was withheld was not offered it; from 0.86.1 `shop migrate status` offers it to any repository before 0.86.0 and `shop migrate upgrade` runs it.

## From 0.84 to 0.85

**No upgrade step runs (0.85.1).** The upgrade step 0.85.0 "requirement groups" is withheld: from 0.85.1 to the next minor release, `shop migrate status` does not show it as pending and an upgrade does not run it. An upgrade records the plugin's version alone and leaves each capability's requirement groups as they are. The step as 0.85.0 shipped it rewrote each capability file, and each item's block of one, from requirement groups to requirements under their own heading. It also dropped the `@g<n>` tags that a context's scenario handlers dispatch on, so every scenario of a context it upgraded failed. A later release offers it again once it also moves a context's tests from group ids to requirement ids. If 0.85.0 already ran the step on your repository, put the capability files back from the commit before the upgrade (`git revert` the upgrade's commit), and record 0.85.1 with an upgrade.

**Requirements stand without groups (0.85.0).** A capability's requirement may be written under its own heading with its serves line and given block; the grouped form still reads until a later release removes it.

**Line forms cover the constructs lines use most (0.85.0).** `shop spec compose` and `shop spec slots` take joined and negated conditions, relations, determiners and relative clauses, lists, several parameters, comparisons, order, a second object and a thing acting on its own; a refusal is always composed through the refusal slot to an If line. Write lines as forms first; a sentence is the fallback.

**The requirement groups upgrade step is withheld (0.85.1).** 0.85.0's step dropped the scenario tags a context's test handlers find their worlds by, so its scenarios failed after the upgrade; on 0.85.1 `shop migrate upgrade` neither offers nor runs it, and a repository keeps its requirement groups. A later release offers it again once it also moves the tests. Upgraded with 0.85.0 already: revert the upgrade's commit.

**Withheld whatever release a repository records (0.85.2).** 0.85.1 withheld the requirement groups step only from a repository recorded at 0.84.0 or later; from 0.85.2 `shop migrate upgrade` neither offers nor runs it to any repository.

## From 0.83 to 0.84

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**Lines are written as line forms first (0.84.0).** Shaping now writes each requirement line as a JSON line form checked with `shop spec compose` (`shop spec slots` lists the slots and what each accepts) and given to `shop work line`; a sentence checked with `shop spec parse` is the fallback for what a form cannot yet say (durations, defaults, order, formats, counts, givens).

**A session merges a batch's clean pull request itself (0.84.0).** building-a-batch step 7 no longer waits for the person to merge: on a clean review the session merges, then runs `shop work batch merged`; a batch that changes a page has its browser look first.

**Slice and goal runs are involved by default (0.84.0).** `shop spec mark slice` and `shop spec pursue` with no `--mode` run `involved`, putting each slice's entry use case to the person; give `--mode delegated` for the old behaviour.

## From 0.82 to 0.83

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**A goal run takes a job (0.83.0).** `shop spec order slice --slice <s> --after <earlier>` orders slices, and `shop spec pursue --job <job>` runs every open slice of the job, independent ones at once and later ones once their earlier slices close, delegated.

## From 0.81 to 0.82

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**A task is not done while its spec has a violation (0.82.0).** `shop work batch done` now runs `shop spec check` on the task's workspace and refuses naming each violation and its detail; a batch submit's refusal names the detail too.

## From 0.80 to 0.81

**One upgrade step, in a shop of several bounded contexts.** Move a context's `.shop/product/product.toml` to the
shop's top level, `.shop/product/product.toml` beside `shop.toml`, and commit it; drop its `[features]` tables, which
nothing reads now. A repository of one context has nothing to move. Then update the plugin (`/plugin`), restart the
session and type "Upgrade this repository to the new plugin."

**Product features are retired for slices (0.81.0).** `shop spec feature`, `shop work feature` and `shop spec mark/unmark feature` are gone, with an item's `feature:` field. A job holds slices: `shop spec slice <id> --job <job> --use-case <service.operation> --context <bounded context>`, and `shop spec mark slice <slice>` marks it and runs it, opening a transaction to the context that holds its entry use case.

**The product file moves to the shop's top level (0.81.0).** In a shop whose shop file lists its bounded contexts, the product file is `.shop/product/product.toml` beside `shop.toml`, read from every context folder; move a context's `.shop/product/product.toml` there. A repository of one context keeps it in its own `.shop`.

**An item serving an accepted transaction is built with no go-ahead of its own (0.81.0).** `shop work batch start` lets in a ready item whose `serves:` transaction its context has accepted, as well as one with `shop work go-ahead`; no product mark is read.

## From 0.79 to 0.80

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**A ready item is built only with your go-ahead (0.80.0).** `shop work batch start` now leaves out each ready item that has neither its own go-ahead (`shop work go-ahead <item>`) nor a product feature marked for implementation (`shop spec mark feature <id>`), naming the command that lets it in; starting an epic is no go-ahead.

**An idea is refined before it is shaped (0.80.0).** A new status, `refined`, sits between `idea` and `shaped`: `shop work shape` now takes a refined item, so an idea is refined first with `shop work refine <item> --note "<the context>"`.

## From 0.78 to 0.79

Run `shop tools install` if LangGraph is not installed: without it no batch can be run, since the batch workflow it fell back to is retired. A script or skill of your own that calls `shop work batch advance`, `shop work batch next` or `work batch run --graph-runner` is changed to call `shop work batch run <batch>`.

**The batch workflow is retired (0.79.0).** `workflows/batch.js`, `shop work batch advance` and `shop work batch next` are gone; a batch is run only by `shop work batch run <batch>`, which always runs the graph runner, and its `--graph-runner` option is retired. Where LangGraph is missing, the run is refused naming the version the plugin pins.

**Product features (0.79.0).** The product declares its features under its jobs, an item names the feature it moves forward, and `work backlog` and the pages show upcoming work by epic and feature.

## From 0.77 to 0.78

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**The domain model can hold structural rules (0.78.0).** Declare `aggregate <object>` with the parts it holds and a `use case` line for each operation that adds or removes one, and `shop spec derive <aggregate>` prints the requirements that structure gives: what a part refers to, what it must have, its form, and that it is there to be removed. `shop features generate` writes their scenarios. Nothing changes in a specification that declares no aggregate.

**When you declare an aggregate (0.78.0).** A requirement you wrote that says the same as a derived one now fails `shop spec check` (`v_restates_derived`): retire it. Read what `shop spec derive` prints first, as a relation marked `one` now means one is required: write `(one, optional)` for a thing that may have none, and `(many, derived)` for a relation worked out from others.

## From 0.76 to 0.77

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**The shop's pages answer more (0.77.0).** `shop work open` has a search box on every page (`shop work open --search "<words>"` from the terminal), the front page says what changed recently and what each capability is for, and the page of a requirement gives its scenario, its test module, the job it serves and the item, quotes, decisions and review behind it.

**A skill for interfaces (0.77.0).** `shopfloor:reviewing-an-interface` looks at each changed page in a real browser, which needs docker, and has agents standing in for people try the same tasks in rounds.

## From 0.75 to 0.76

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**The graph runner drives a batch by default (0.76.0).** Where no `[batch] driver` is set in `.shop/delivery.toml`, a batch is now driven by the graph runner, which needs LangGraph: run `shop tools install` once, and it is installed in a folder of its own, outside your project. Until then a batch runs by the batch workflow, as before, and `shop work batch start` says so. To stay with the batch workflow, set `batch.driver` to `batch-workflow`.

**The shop opens in a browser (0.76.0).** `shop work open` serves the product, its capabilities and the work in flight as linked pages, on your machine alone.

**Apple silicon (0.76.0).** The grammar tools install on a Mac with Apple silicon with no devcontainer: run `shop tools install`. An Intel Mac, Linux on arm64 and Windows still need an x86_64 Linux devcontainer.

## From 0.74 to 0.75

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

## From 0.73 to 0.74

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

## From 0.72 to 0.73

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

## From 0.71 to 0.72

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

## From 0.70 to 0.71

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

## From 0.69 to 0.70

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**work ready refuses an operation added with no table (0.70.0).** An item whose model lines add an operation is ready only once it gives the operation its CLI table (`shop work line <item> --expose <service>.<operation>`) or withholds it (`--withhold`); before, the batch laid a default table naming a command that might not exist.

## From 0.68 to 0.69

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**work ready refuses a group missing its graph (0.69.0).** An item whose requirement group acts on a node of an operation's graph, or reaches an outcome of one, and joins no graph is refused by `shop work ready`, naming the group and the graph; add it with `shop work line <item> --graph <cap>#g<n> <service>.<operation>`.

## From 0.67 to 0.68

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

## From 0.66 to 0.67

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

## From 0.65 to 0.66

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**The graph adapter contract is checked in and checked (0.66.0).** `spec/adapters/graph.toml` binds each node of an operation's graph to its command or plugin agent with the agent's grants; `shop spec check` fails an operation a graph's lines request with no node binding, and a node binding of an operation no model holds or no graph requests. A context with graph declarations needs the file before its check passes.

## From 0.64 to 0.65

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**A compiled LangGraph graph is wiring only (0.65.0).** `spec compile --target langgraph` writes a node per operation, each routed by the service's route command (`work batch route` for batches.run); the graph embeds no condition evaluator, and `graph.toml`'s `[reads]` table is no longer read. Compile the graph again; a `[reads]` table can be removed.

**spec compile reports unrouted lines (0.65.0).** Compiled with `--operation`, the graph target names each member line no routing decision takes and each outcome no member line handles, and the langgraph target refuses a graph whose lines have no routing decision.

## From 0.63 to 0.64

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**Changelog entries that never conflict (0.64.0).** A batch's task writes its changelog line as a file of its own,
`plugin/changelog.d/batch-<n>-t<k>.md`, and `work batch review` writes every entry under `## Unreleased` and removes
them, so the tasks of one batch no longer conflict on the changelog.

## From 0.62 to 0.63

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**Batches that stop instead of looping (0.63.0).** The batch workflow parks an item whose implementer asks a question
in its own words, and parks an item whose task's finish is refused a third time in a row for one reason, instead of
dispatching it again.

## From 0.61 to 0.62

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**An overlap on one trigger is no longer silent (0.62.0).** `shop spec logic` reports two lines on one trigger, neither
an If line over the other, that keep a thing and refuse or fail the request in a state both hold, as an L1; it also
names each line an If line takes precedence over. A spec that passed before may now report such an L1.

## From 0.60 to 0.61

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**Batches that load the machine less (0.61.0).** A batch's agents run only their own scenarios and the tests their
change reaches, leaving the whole suite to `work batch review`, and a conflict between two tasks' branches or a commit
that cites no item goes to the task's own implementer as a `fix task` step instead of a judge.

## From 0.59 to 0.60

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**Handoffs and agent models (0.60.0).** Before you restart, ask the session for a handoff: it writes one with `shop work
handoff`, and the next session is shown it at start until it takes it up. The model each agent role runs on is now a
setting, `[agents]` in `.shop/delivery.toml`; with none, every role runs as before.

## From 0.58 to 0.59

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**Epics and item ids (0.59.0).** You can now state an epic (`shop work epic open`), give it the go-ahead (`shop work epic
start`) and rank it (`shop work epic rank`); the items of a started epic flow to delivery without the session asking
(decision 0185). Nothing changes until you open one. A new item's id is `i<n>`, its number above every item id; every
`b<n>` item keeps its id, and every command takes both forms.

## From 0.57 to 0.58

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is.

**The plugin's rules for its own code apply only where you name them (0.58.0).** `shop work batch done` no longer
refuses a change that adds a layout path to a Python file, and a review with no `[review] checks` of its own no longer
runs `shop tools check` or `shop tools size --limit 300`, unless `[code] rules` of `.shop/delivery.toml` names them
(decision 0183). Your tests may now locate your program by `__file__`. To keep either rule, run
`shop work settings set code.rules '["layout", "size"]'` (or name only the one you want).

## From 0.56 to 0.57

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is. `shop`'s own exit is
unchanged: every command still exits 0 but on a crash, so nothing that works today breaks.

**`shop-ci` gates a CI step on its exit (0.57.0).** `scripts/shop-ci`, beside `shop`, runs a `shop` command with the
same arguments and its output unchanged, and exits 0 when the command said done, returned or passed, 1 when it said
refused or failed and 2 when it broke or said no outcome (decision 0181). The [CI recipe](recipes.md#run-the-checks-in-ci)
now runs each `shop` step through it. A CI job or script that gates on `outcome: passed` keeps working; to gate on the
exit instead, replace `python3 "$SHOP/scripts/shop" <arguments> 2>&1 | grep -qx 'outcome: passed'` with
`python3 "$SHOP/scripts/shop-ci" <arguments>`.

## From 0.55 to 0.56

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is. A repository still on 0.52
runs the 0.53.0 "status gates" step first (below): if your CI or a script reads the exit of a `shop` command, it
passes on a failed check until you rewrite each line that step names.

**A decision rests only on universal conditions (0.56.0).** `shop spec check` now fails a design-decision whose
`rests_on:` names anything but a live universal condition (`U<n>` or its id), naming the decision and the name
(`v_d10`); `shop work decision --rests-on` refuses one. If it names one of your decisions, move that name (another
decision, a record, a request) to the decision's `source:`, which says where it came from.

**`shop spec check` may warn of a relation no line can say (0.56.0).** In a context with a domain model, a relation
whose phrase is neither `has`, `holds` nor a preposition and that no vocabulary entry means is named by the warning
`w_unnamed_relation`; give it a verb entry (`→ relation <object>.<phrase>`) to clear it. `shop spec logic` now reads a
count of zero and a may line's count, so it can find a clash it passed over before.

**CI, pushes and copied commands (0.56.0).** The [recipes](recipes.md#run-the-checks-in-ci) give a copyable CI job
that runs the checks with the plugin at your pinned release, gated on `outcome: passed`. A refused push gives git's
own reason, and `shop work batch start` refuses a remote it cannot reach. A command shown in a code span or block is
given no titles, so it runs as copied. A counter-proposal keeps the turn with the upstream until `shop work turn`.
Nothing to change.

## From 0.54 to 0.55

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is. A repository still on 0.52
runs the 0.53.0 "status gates" step first (below): if your CI or a script reads the exit of a `shop` command, it
passes on a failed check until you rewrite each line that step names.

**A capability can be retired (0.55.0).** `shop work retire capability` keeps a capability's retirement on an item,
and its batch marks the capability's file `status: retired` with the design-decision that retired it; `shop spec
check` now fails on a retired capability that names no design-decision or still holds a live requirement. Nothing to
change in a specification that retires no capability.

**Taken-in items rank first, and requests show their titles (0.55.0).** An item taken in from another context that is
not fully rated ranks ahead of your own in `shop work backlog`; a session names open context requests at its start,
and a request or requirement id shows its title at its first mention. Nothing to change.

**`shop spec logic` may say more (0.55.0).** It now names a line of "always" or "never" it reads no premise of
(`unread <id>`), reads a `many` relation as relating a thing to any number of things and keeps an "at most" count in a
While clause, so it can find a clash, or an unread line, it passed over before.

## From 0.53 to 0.54

**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository
to the new plugin." The upgrade records the release; your repository is read as it is. A repository still on 0.52
runs the 0.53.0 "status gates" step first (below): if your CI or a script reads the exit of a `shop` command, it
passes on a failed check until you rewrite each line that step names.

**Your directives are counted at a session's start (0.54.0).** The session tells you how many directives are live
and, past ten or for one older than seven days, offers to review them with you; say "Review my directives" at any
time. Nothing to change.

**Titles beside ids are shorter (0.54.0).** An item's title shows only at its id's first mention in a message, and a
batch id shows its item count and ids. Nothing to change.

**A shared vocabulary term goes on its item (0.54.0).** `shop work line <item> --shared --term "<entry>"` keeps an
entry for `spec/vocabulary/shared.md` on the item, and its batch writes it; write no entry into that file by hand.

## From 0.52 to 0.53

**One upgrade step, 0.53.0 "status gates".** From 0.53.0 every `shop` command exits 0 when it ran to its response, a
refusal, a failed check and bad usage included, and 1 only when it crashed (design-decision 0156). A line that reads
the exit of a `shop` command, as `shop spec check && echo ok`, `if shop tools check`, or a CI step `run: shop spec
check`, passes on a refusal and a failed check from then on. The step changes no file: it names each such line of a
tracked file (a CI workflow, a Makefile, a shell script, `.shop/delivery.toml`'s `[batch] tests` and `[review]
checks`, the check of a chore not yet delivered) by its path and line, with the gate on the outcome to write in its
place:

```bash
shop spec check 2>&1 | grep -qx 'outcome: passed'
```

`outcome: done` is the word of a command that is no check, and `outcome: refused` of a refusal a check expects. Rewrite
each line named, then commit.

**If your CI reads shop's exit, rewrite it before you rely on it again.** Until each named line reads the outcome, a
CI job that ran `shop spec check` or `shop tools check` stays green when the check fails. Update the plugin
(`/plugin`), restart the session and type "Upgrade this repository to the new plugin."; the upgrade lists the lines.

**Titles beside ids (0.53.0).** A message the session shows names each item and batch id with its title, by a hook of
the plugin; there is nothing to do.

## From 0.51 to 0.52

**No upgrade step.** Update the plugin (`/plugin`), restart the session and type "Upgrade this repository to the new
plugin." The upgrade records the release; your repository is read as it is.

**A batch runs as a workflow (0.52.4).** Once the plugin is updated and the session restarted, a batch you ask for
runs as a workflow with Claude Code's Workflow tool instead of a driver agent: it costs less and does not stall
waiting on a driver. There is nothing else to do; without the Workflow tool, the session uses a driver agent as before.

**The session sets itself up.** When a session starts with a grammar tool missing or off its pin, it installs or mends
the tool itself, without asking you; on a platform the tools do not support, it tells you so once. You no longer
install GF or run a command yourself.

**A shorter list at the start of a session.** The session is told the names of at most 50 open items, in the backlog's
rank order, and of the open batches. Ask "What else is in the backlog?" for the rest.

## From 0.50 to 0.51

**The plugin is named shopfloor.** It is published from its own repository, `dstengle/shopfloor`, whose root is the
plugin, and it installs as `shopfloor@shopfloor`. Remove the old marketplace and plugin, then add the new ones:

```text
/plugin uninstall shopsystem-bdd@shopsystem-bdd
/plugin marketplace remove shopsystem-bdd
/plugin marketplace add dstengle/shopfloor
/plugin install shopfloor@shopfloor
```

Restart the session, then type "Upgrade this repository to the new plugin." The upgrade records the release and rewrites a
`tests/scenarios/conftest.py` of the form 0.41 to 0.50 wrote so that it finds the plugin cached as shopfloor. The ids of your items, contexts and
requirements are unchanged, and your repository is read as it is.

**Agents and skills are named `shopfloor:<name>`.** A subagent type or a skill the plugin names is `shopfloor:<name>`
(`shopfloor:pr-reviewer`, `shopfloor:building-a-batch`), no more `shopsystem-bdd:<name>`. A script or an instruction of
your own that names the old one names the new one. `shop measure batch` reads both names, so a batch built before the
rename is measured as before.

## From 0.49 to 0.50

**No upgrade step.** Update the plugin (`/plugin`), restart the session and ask the session for the upgrade, which
records the release. Your repository is read as it is.

**What is installed changed.** The plugin's marketplace now installs only the folder that runs: skills, agents, hooks,
scripts, grammar and these docs (decision 0170). The plugin's own spec, tests and backlog are not in the install any
more. A session's skills find the scripts as before, `<the skill's base directory>/../../scripts`. If a script of yours
reached into the installed plugin's `tests/`, `spec/` or `grammar/corpus/`, it finds them in the plugin's repository
on GitHub instead.

**A project folder below the top of its repository builds batches.** A shop that keeps a bounded context in a project
folder (`shop work context keep --project`) can start and build batches there, run from that folder.

## From 0.48 to 0.49

**No upgrade step.** 0.49 adds no step to `shop migrate upgrade`: a repository on 0.48 is read as it is. One with no
layout file `context.toml` keeps the default layout, `spec`, `features`, `tests`, `scripts` as its code and `.shop`,
and nothing needs to be written. Add a layout file only to keep a folder somewhere else; a shop that keeps several
bounded contexts, each in a project folder of its own, lists them in a shop file `shop.toml`
(`shop work context keep --project` writes both). Both files, the context folder search that stops at the top level of
the git repository, and the commands that read them are in [the layout reference](reference/layout.md).

**A batch is driven by `shop work batch advance`.** The batch brief and the building-a-batch skill no longer poll
`shop work batch next` and run each step's command by hand: `shop work batch advance` takes every step that needs no
subagent and no judgement (`prepare task`, `finish task`, `submit batch`, writing a review's brief and taking its
reply) and prints the first step that does. A script or a runner of your own that loops over `shop work batch next`
still works; `shop work batch next` is unchanged and writes nothing.

**The layout rule of `shop tools check`.** `shop tools check`, run with `--base` or with no paths, fails a change that
adds a layout path to a Python file under `scripts`, `hooks` or `tests`: a layout folder's name used as a path segment,
a path text opening with one (`"spec/index.md"`), `__file__`, `Path.cwd()`, `os.getcwd()` or `--show-toplevel`. Only
the lines the change adds are read, so the code you have passes until you change it. A script or a test of yours that
imports the plugin's Python files gets a context's paths from `plumbing.layout` (`layout.located(root)`), as
[the layout reference](reference/layout.md#the-layout-rule-of-shop-tools-check) says.

## From 0.47 to 0.48

**Close open batches first.** In a repository before 0.47.0, `shop migrate upgrade` is refused while a batch is open,
naming the batch and its status, and changes nothing: after the upgrade its branches would still hold `spec/model/`, and
it could not be finished. Before the upgrade, by the batch's status:

- **`building` or `in-review`**: finish it with the plugin release the repository is on (`.shop/plugin-version`), or
  ask the session to abandon it (`shop work batch abandon`) and start it again after the upgrade;
- **`awaiting-merge`**: merge its pull request and tell the session it is merged.

A batch opened at 0.47.0 goes on across the upgrade.

**The adapter specs.** An adapter spec, `adapters/<name>/spec/` with `kind: adapter` in its `spec/index.md`, is a
context of its own (design-decision 0135), which the steps 0.46.0 "modules", 0.47.0 "kinds" and 0.47.0 "the modules
folder" left as it was. Three steps at 0.48.0 bring each tracked one to the same forms, each from the tree the one
before left, in the upgrade's one commit:

- **"adapter specs: modules"** does in it what [From 0.45 to 0.46](#from-045-to-046) says of `spec/`;
- **"adapter specs: kinds"** writes the `kind:` of each design-decision, capability and vocabulary file of it that says
  none; its `spec/index.md` keeps `kind: adapter`;
- **"adapter specs: the modules folder"** moves its `spec/model/` to its `spec/modules/`, and names each other file
  under `adapters/<name>/` that mentions the old folder, for a session to reword. A file outside that folder is not
  looked at: reword one that names `adapters/<name>/spec/model/` yourself.

Nothing under an adapter spec's `provider/` (the providers' contracts) or `adr/` (the adapter decisions) is written or
named. A file in its form already is kept, and a repository with no adapter spec is left alone. Then ask the session
to check each adapter spec (`shop spec --root adapters/<name> check`).

**The file forms.** `shop spec check` names, as a file problem, each file with frontmatter whose `kind:`, id type or
required fields are not as its file form says (`shop spec forms --json`), a record apart. The upgrade brings the
kind of each file of `spec/`. Where no upgrade step is pending, or a file is named still after it, write its
`kind:`, or its id in its type, by hand, as the problem says; add a field it names by hand too, as a `title:` of a
capability. A file under `.shop/` is of a numbered form only when its name has the number (`b1.md`, `review-1.md`), so
a `.shop/quotes/README.md` is of none; a file of `spec/modules/`, `spec/vocabulary/` or `spec/capabilities/` is checked
whatever its name, a page with no frontmatter apart.

**The old layout is refused.** A repository whose `spec/model/` holds a model file, with `spec/modules/` beside it or
not, is read by no command of the domain model: each refuses it (`spec/model/ is the modules folder of a release before
0.47.0: run shop migrate upgrade`, and what to do when that does not mend it), and `shop spec check` fails with that as
its one file problem. An adapter spec's is refused the same way, named by its path from the top folder
(`adapters/<name>/spec/model/`). Run the upgrade before a batch. Where no upgrade step is pending (an older branch
merged in), or a model file is still there after the upgrade (an untracked or ignored one), move the file to the
`spec/modules/` beside it by hand, merging it into a file of its name there. `shop work list`, `show` and `backlog`, the
session hooks and `shop migrate` go on. `module:` alone names a file's module, and `shop spec coupling` refuses a table
of `.shop/modules.toml` that says `modules` and no `files`: rename its `modules` to `files`, which the upgrade does in a
repository before 0.46.0. An open item keeps its old word, as [From 0.45 to 0.46](#from-045-to-046) says.

## From 0.46 to 0.47

**The kinds.** The step 0.47.0 "kinds" writes the `kind:` of each design-decision, capability, vocabulary file and
index file that says none. A decision that `shop migrate run` of 0.47 made of a ledger after the upgrade has no
`kind:`; from 0.48 it writes one, and that of the index file and of each design-decision and capability it leaves.

**The modules folder.** The step 0.47.0 "the modules folder" (design-decision 0155, "The modules folder is
spec/modules") moves the domain model's module files, a driven port's too, from `spec/model/` to `spec/modules/`, in
the upgrade's one commit:

- **every file of `spec/model/`**, its `.gitkeep` too, moves with git to the same name under `spec/modules/`, and the
  old folder goes;
- **`spec/index.md`** and **the comments of the contracts under `spec/adapters/`** say `spec/modules/`;
- **every other tracked file that mentions `spec/model/`**, by a relative link too, is named with its lines, unchanged, for a session to reword:
  a script or a test that reads the folder, a page, a term's definition. `.shop/`, `CHANGELOG.md`, `spec/decisions/`,
  `spec/capabilities/` and `features/` are left out: a record and a requirement are never edited in place.

In 0.47 a repository not upgraded yet is read and written in the folder it has; from 0.48 it is refused
([From 0.47 to 0.48](#from-047-to-048)). A script of yours that imports the plugin's Python files gets the folder from `spec_modules.folder(root)`. The
upgrade is refused, with nothing changed, where a file of the same name is in both folders.

**The code map.** The module map is renamed the code map, so *module* means only a part of the domain model
(design-decision 0153). The review brief, the agents and the skills now name `docs/reference/code-map.md`: a
repository that keeps its own `docs/reference/modules.md` moves it there, `git mv docs/reference/modules.md
docs/reference/code-map.md`, and changes what its `CLAUDE.md` says of it.

## From 0.45 to 0.46

A y release with one upgrade step, 0.46.0 "modules" (design-decision 0153, "A part of the domain model is a module").
A named part of one bounded context's domain model is a **module**, the word of domain-driven design; a driven port
the context calls is a **port**; core, supporting and generic are the product's subdomain types (design-decision
0128), never a module's kind. The step rewrites each file into its form in one commit and leaves a file already in it
as it is:

- **each model file** `spec/model/<module>.md`: its id `module/<context path>/<module>` in place of `model/...`, the
  old `area:` line out, its kind `module` (where it said core, supporting, generic or nothing) or `port`, and its
  `imports:` (`[]` when it had none);
- **each vocabulary file** but `shared.md`: `module: <module>` in place of the old `area:`;
- **each capability in a module**: `module:` in place of the old `area:`, a `specifies:` (the service its module
  declares, else its guarantees) and no empty section but `## Behaviour`, which every capability keeps, empty or not
  (an empty `## Terms` or `## Purpose` goes); a capability in no module is left alone;
- **the Composition** of `spec/index.md`: the table `| module | kind | capabilities |`, each kind its model file's;
- **`.shop/modules.toml`**: each table's key `modules = [...]` renamed `files = [...]`.

It rewords no line. The commands say module too: `shop work line --capability <name> --module <module> [--port]`
places a new capability, and `--retire-module <module>` takes a module that holds nothing out.

**Stored items.** An item's `### <capability>` block of a new capability placed with `--module` names the module in a
`module:` line, where 0.45 wrote `area:`, and a module's retirement in the item's `### retirements` block is the bullet
``- module `<module>` ``. An open item that still says `area: <module>`, or the bullet ``- area `<module>` `` the
plugin's `main` wrote between 0.45.0 and 0.46.0, reads the same, and the next `shop work line` that writes the item
writes it with module; nothing of it needs a hand edit. One block with both lines, `area:` and `module:`, is refused.

**The contract form.** A contract `shop spec prepare --contract <version>` prints or `shop spec publish` keeps names
the module of each of its objects `module = "<module>"`, where 0.45 wrote `area = "<module>"`. A contract published
before still reads: it is fetched and obtained as it was written, its `status` alone changed when a later one
supersedes it, and `shop spec check` reads a provider's contract without that key. A script of yours that reads the
key reads `module` from a contract of 0.46.

**The refusal reasons.** `--retire-module` refuses a module with the reason `module not in the domain model`,
`module holding a model line`, `module holding a term` or `module holding a requirement`. 0.45.0 has no such
option; the plugin's `main` between the two releases had it as `--retire-area`, with `area` in place of `module` in
each reason.

**The old command lines.** An upgrade rewrites a line that runs `work`, `spec` and the rest by its old name
([From 0.44 to 0.45](#from-044-to-045)), only of a repository before 0.45.0: an upgrade from 0.45.0 or later leaves
every page as it is, one that tells history too. A repository before 0.45.0 has its history pages rewritten once, by
name in the one commit; what you put back stays. From 0.46 it rewrites only what runs a command of `shop`:

- in a console block that has a `$ ` prompt, only the prompt lines and the lines their backslash continues are
  commands; the others are what a command printed, and stay;
- a name followed by no subcommand of `shop <name>` (`work run`) runs no command, and stays wherever it is.

## From 0.44 to 0.45

A y release with one upgrade step, 0.45.0 "the stricter rules". It rewords no line and no entry: it writes what is
mechanical and names, by term and by id, what rules made stricter since 0.38.0 now refuse, for a session to reword.
Here it is on a 0.44.0 copy of the notes example given an entry `pin` with the frame `<actor> pins <memo>.`, an entry
`label` that calls the object tag an adjective, a CLAUDE.md that runs `work backlog` and `spec check`, the
Composition written as a list under `### Capabilities`, and `remove`'s frame written for the person alone, `Frame: the
person removes <note>.`, beside a line r6, "When the editor removes a note, ...":

Asked what is pending, the session replies:

```text
the repository's plugin version: 0.44.0
the plugin's version: 0.45.0
pending upgrade step 0.45.0 "the stricter rules": write the index file's Composition in the index form, and name each term whose Frame: v_t13 refuses, each vocabulary entry v_t22 refuses and each lifecycle transition v_m9 refuses, for a session to reword
```

and, asked for the upgrade, shows its report:

```text
upgraded to 0.45.0: the stricter rules
the stricter rules: v_t13 pin: the Frame: "<actor> pins <memo>." names the slot <memo>, which refers to no kind, no actor and no parameter: a frame names its slots in angle brackets, each a kind, an actor or a parameter of its operation
the stricter rules: v_t22 label: spec/vocabulary/notes-cli.md: the entry is an adjective, which names a value, not object tag
the stricter rules: notes#r6: refused: no translation of the editor as the subject of the frame "the person removes note", whose subject is the person
CLAUDE.md: its old command lines rewritten to shop <name>
```

The upgrade commits `.shop/plugin-version`, `spec/index.md` and the rewritten instructions files in one commit, and
names in it what it reports:

- **`v_t13`**: a `Frame:` the language reads no more. A frame is the last thing of its entry and names its slots in
  angle brackets, each a kind, an actor or a parameter of its operation; text after it, a frame with no slot in angle
  brackets, or a slot that names nothing (`<memo>`) is refused. Ask the session to reword the entry on an item
  (`shop work line --reword-term`).
- **`v_t22`**: a vocabulary entry whose part of speech does not fit the element it names: a noun names an object or a
  value, a proper noun a service, an actor or an object, an adjective a value, an attribute an attribute, a
  `verb, action` an operation and a `verb, state` a relation. Ask the session to reword it the same way.
- **`v_m9`**: a lifecycle transition that a line sets on the request of an operation of another module than the
  object's. The transition is the object's module's own: have the line request an operation of that module, or place
  the operation there.
- **A requirement grammar 4 refuses** on the upgraded tree, by id with its refusal. **An actor named as a frame's
  subject now takes only that actor**: `Frame: the person removes <note>.` reads "the person removes a note" and no
  other agent's, where 0.44 let any agent stand there (it is what lets a pack's verb such as `return` name your own
  operation, [A word a pack already has](recipes.md#add-a-word-to-the-vocabulary)). r6 above parsed in 0.44.0; now
  give the verb a frame the editor's line reads by (`Frame: <actor> removes <note>.`, or a second entry
  `Frame: the editor removes <note>.`), or ask the session to reword the line on an item (`shop work line --retires`).
- **The Composition** of `spec/index.md` is written in the index form, one table of the modules, their kinds
  and capabilities (`| module | kind | capabilities |` since 0.46.0), as every `shop work batch start` now writes it, so the first batch after the upgrade does not drop its old
  subsections unseen.

Then the session checks the spec, regenerates the features and runs the suite.

**The old command names.** `work`, `spec`, `measure`, `migrate`, `tools` and `features` are `shop work`, `shop spec`
and the rest. `shop migrate upgrade` rewrites them in the instructions files (`CLAUDE.md`, the hook commands of
`.claude/settings.json`, `[batch] tests` and `[review] checks` of `.shop/delivery.toml`, the tracked `docs/**/*.md`),
naming each file, and leaves a mention in prose alone. The old names still run, as aliases for this release, each
printing a notice on stderr first:

```text
work: now `shop work`; `work` goes in the next release
```

**`[batch] rules` are only the context's.** The batch brief gives every subagent the plugin's own rules, then each of
`[batch] rules` in `.shop/delivery.toml`. The plugin's code no longer keeps two rules of a session's setup that it gave
before, that worktrees of older work are never reference material and not to chain `cp` and `rm` in one shell
command. A context that wants them, or rules of its own, sets them, in one commit: tell the session the rule ("Give
every batch the rule: never chain cp and rm in one shell command, and keep shell variables few.") and it answers:

```text
.shop/delivery.toml: batch.rules = ["Never chain cp and rm in one shell command, and keep shell variables few."]
```

**The base pack.** `grammar/packs/base.md` holds the kinds most contexts name and none owns: *text*, *file*,
*version*, *repository*, *bounded context*. A context `shop migrate init` founds imports it, `imports: [base,
request]`; the upgrade leaves an existing context's imports as they are. To adopt it, ask the session to import the
base pack on an item (`shop work line <item> --import base`); a word of your own spelled as one of its kinds then needs `Redefines: base.` on its entry
(`v_t16`, [Vocabulary and packs](concepts.md#vocabulary-and-packs)).

**The plugin's Python modules moved into packages.** The shared plumbing is the package `scripts/plumbing/`
(`shop_files`, `shop_refused`, `domain_envelope`, `transcripts`, `batch_gh`, `migrate_write`, `migrate_layout`, and
the new `frontmatter` and `toml_edit`), and the upgrade steps the package `scripts/upgrades/` (`migrate_init`,
`migrate_upgrade` and its steps, `migrate_spec`, `migrate_ledger`). A test or handler of yours that imports one by
its old flat name (`import shop_files`, `import domain_envelope`) fails with `ModuleNotFoundError`: import it from its
package, `from plumbing import shop_files`, `from upgrades import migrate_upgrade`.

## 0.38.0: the domain contract

0.38.0 separates what a context does from how it is asked. The specification has four parts now: a **domain model**
(`spec/model/<module>.md`: objects, lifecycles, relations, services and their operations), a **vocabulary**
(`spec/vocabulary/<module>.md`, each word naming one element of the model), the **requirements** and the **decisions**.
A requirement says a request in the domain's words, "When the person adds a note with a title, the notes service shall
keep the note", never a command, an option, an exit code or a printed layout: those are the CLI adapter's, written in
`spec/adapters/cli.toml` ([adapter contracts](reference/adapters.md)). The `cli` pack is retired; every context
imports the `request` pack. `model` is now `spec` (the old name still works for one release, with a notice). The full
note is [0.38.0 in the changelog](../CHANGELOG.md#0380-the-domain-contract).

### What the upgrade does

Type "Upgrade this repository to the new plugin." The upgrade (`shop migrate upgrade`) scaffolds what is mechanical, in
one commit, and names by file and id what a session rewords. Here is the report the session shows on the 0.37 copy of
the notes example (`tests/scripts/fixtures/upgrade-0.37/notes-cli/`):

```text
upgraded to 0.38.0: the domain contract
the domain contract: spec/capabilities/notes.md r1 requests notes.add(title, tag) through `notes add`: reword it in the request's words, "When the person <verb>s ... with the <parameter> ...", and its response in the service's ("the notes service shall ...")
the domain contract: spec/capabilities/notes.md r2 requests notes.add(title) through `notes add`: reword it in the request's words, "When the person <verb>s ... with the <parameter> ...", and its response in the service's ("the notes service shall ...")
...
the domain contract: spec/capabilities/notes.md r3 says print: a response is the outcome and the content of the service's response now (return, complete, refuse and name, keep)
the domain contract: `notes`, spec/index.md: Kind of: tool: the tool is the service notes now, said "the notes service"; its program is the CLI adapter's
the domain contract: delete, spec/index.md: a tool's act: name an operation of a service (→ operation <service>.<name>) or say it in the request pack's words (keep, return, complete)
the domain contract: spec/adapters/cli.toml: name the program of each tool under [programs]: notes
the domain contract: until each line above is reworded, `spec check` refuses it (v_p, v_m1): the CLI pack's words (run, option, print, exit) are no longer read
```

What it wrote:

- **`spec/model/<context>.md`**, one module named after the context: each noun of the glossary an object, each
  attribute with its values (and its `Transitions:` a lifecycle), each relation row and each state verb a relation,
  each `Kind of: agent` actor an actor, and one **service** per tool the lines run with one **operation** per command
  (`notes add` becomes `add`), its parameters the options the lines give it (`--title` becomes `title`) and the thing
  it is run on.
- **`spec/vocabulary/<context>.md`** and **`shared.md`**: every entry moved, with its `→ element` where the scaffold
  made one; a tool `` `notes` `` became `the notes service`; an operation with no verb got one (`list`, `remove`).
- **`spec/adapters/cli.toml`**: each operation with the command and the options it was scaffolded from. Name each
  tool's program under `[programs]`; `shop spec check` reads its argparse.
- **`imports: [cli]`** became `imports: [request]`; `## Glossary`, `## Terms` and `## Relations` left
  `spec/index.md` and the capabilities, each capability got `area:` naming the context (`module:`
  since 0.46.0), and `spec/moves.json` was written empty.

It rewords no line and gives no new id: rewording is a session's work, as an item.

### What a session rewords

Each line the step named. Until it is reworded, `shop spec check` refuses it: it no longer parses (`v_p1`), or a word of
it names no element (`v_m1`). In the reworded context, the old line is refused:

<!-- docs: context docs/examples/notes-cli -->
```refused
If the person runs `notes add` without the `--title` option, then `notes` shall refuse the command and name `--title`.
```

and its reword reads:

<!-- docs: context docs/examples/notes-cli -->
```requirement
If the person adds a note without a title, then the notes service shall refuse the request and name the title.
```

The rewordings, one kind at a time:

| 0.37 says | 0.38 says |
|---|---|
| the person runs `` `notes add` `` with the `` `--title` `` option | the person adds a note with a title |
| the person runs `` `notes add` `` without the `` `--title` `` option | the person adds a note without a title |
| the person runs `` `notes remove` `` on a note | the person removes a note |
| `` `notes` `` shall print X | the notes service shall return X |
| `` `notes` `` shall refuse the command and name `` `--title` `` | the notes service shall refuse the request and name the title |
| `` `notes` `` shall exit successfully | (nothing: a done or returned request exits 0, the adapter's business) |
| ... with the `` `--json` `` option ... shall print one JSON object | (nothing: `--json` renders every response) |
| `` `work` `` shall commit X and push the commit | the backlog service shall keep X (to keep is to commit; to share, to push: design-decisions) |

Then tidy the model the scaffold wrote: a noun that is no thing of the domain (a file on disk) goes, an attribute's
type is set (`title (text)`), each operation's outcomes and refusal reasons are written (`refused: no title`). `spec
check` holds the two to each other: an operation no line requests is `v_m7`, a refusal reason no line states `v_m4`.
The whole worked result is [`docs/examples/notes-cli/`](examples/notes-cli/README.md); the test of the step checks
that the reworded copy passes `shop spec check`, `shop features generate --check` and `shop spec logic`.

Then the session regenerates the features: every scenario's When is now a request ("When the person adds a note n1 without a
title") and its Thens the response ("Then the notes service refuses this request"). Re-key the step handlers on
the operations, and drive the program through its adapter.

### What else changed

- **`model` is `spec`.** `scripts/model` still works in 0.38 and prints a notice; change your aliases and scripts.
- **The response envelope.** Every command takes `--json`, printing `{"outcome", "content", "errors", "notices"}`.
  A command that printed its own JSON object before prints it under `content` now: read `content` where you read
  the object.
- **Records are never cited.** A new item's `source:` naming a record is refused (`v_r1`); an older one is a warning.
- **Each operation carries its lines.** `spec/adapters/cli.toml` lists under each operation the requirement lines
  that govern it, refusals included. Once your lines are reworded, the session annotates the contract
  (`shop spec annotate`); `shop spec check` fails an operation that misses a governing line or keeps one that no
  longer governs it (`v_a5`, `v_a6`).
- **The catalogues are the language's specification.** The plugin's construct catalogue and rule catalogue are part
  of its specification, each entry with its purpose, `Since:` and `Changed:` (an item, or for the oldest entries the release `0.38.0`) and its example as its test; a
  line that uses a construct the construct catalogue has no entry of is refused naming it. Nothing to do in your
  context; a refusal names the construct when a line strays outside the language.

## From 0.36.0 to 0.37.0

A y release: no upgrade step. Ask for the upgrade once to record the release.

`shop work ready` and `shop work batch start` now run every rule of `shop spec check` on the item's lines laid over a
copy of `spec/`, and refuse each violation the lay brings that names one of the item's groups or requirements, naming the
group and the rule (v15k, v15l, v15n and the rest; 0.36.0 ran v15n alone). An item already `ready` may be refused at
its next `shop work ready` or `shop work batch start`: fix the group it names. Where a repository keeps a spec corpus
(`grammar/corpus/spec/`) or the catalogues `grammar/rules.md` and `grammar/constructs.md`, `shop work batch start` now
writes the laid lines' corpus blocks and regenerates the catalogues itself.

`shop work line --remove` now reads which id a line retires from the `retires:` pairs `shop work line --retires` writes
into the item. An item shaped before 0.37.0 has no such pairs: removing its `--retires` line keeps the retired id under
`retired:`, which would retire the live line with nothing in its place. After the removal, take that id out of the
block's `retired:` by hand.

Have the session regenerate the features. A count on a thing a response writes ("write a file that holds at most three notes") gets
a Given of one thing past the bound, and holds-exactly whose restriction reaches a second thing gets a scenario
where it had none: write the handlers of their new steps.

New for the session to use, when you ask for it: `shop work chore` for an item with no requirement line, `shop work line --capability` for a new capability
in place of writing its file, `shop spec forms --check`, and the directives (`shop work directive`, `shop work
directives`, `shop work promote`, `shop work drop`), which a new SessionStart hook shows. A repository's tests pin
`pytest==9.1.1` and `pytest-bdd==8.1.0` ([Getting started](getting-started.md)).

## From 0.35.1 to 0.36.0

A y release: no upgrade step, but regenerated features change for lines that read the same, and step
handlers may need a Given (below). Ask for the upgrade once: where 0.35.1 printed `no upgrade step is pending`
and left `.shop/plugin-version` behind, it now writes the release, commits and pushes it.

Have the session regenerate the features. A line with "every K is not `v`" in a While clause, or "every K, ordered by ..." after a
verb whose frame names K, no longer crashes or goes without a scenario: write the handlers of their new scenarios.
"Every K in the Y, ordered by T" after such a verb reads one way, with the order on the Ks (0.35.1 put it on
the Y). A scenario of
a printed thing that holds another ("print a worktree that holds a file"), or of an order on a collection, now
brings both things in by a Given before the When ("a file f1", "a worktree w1"), and an order's first member is the
thing the line names: a repository whose handlers have no Given of those kinds writes one.

An item already `ready` whose group shares another group's condition and trigger (v15n) is refused at its next
`shop work ready` or `shop work batch start`: join the two groups' lines into one line, `shall A and B`. `shop work
batch merged` resolves only a request whose item `shop work accept` wrote from 0.36.0 on; ask the session to resolve a
request accepted before (`shop work resolve`).

Two commands ask for more. `shop work shape` on an idea with no shaping note under `## Notes` refuses without `--note`;
`shop work backlog` names `--note` beside such an idea. `shop work offer` with no `--capability` posts no glossary; with
one, it quotes the capability's requirements and only the terms they mention, so name each capability the asker needs.

## From 0.35.0 to 0.35.1

No upgrade step, and no scenario `shop features generate` wrote in 0.35.0 changes. On a response's object, of `print` or
any other act, holds-exactly with a relative clause or a negated value as its restriction and "holds nothing" are now read by
`shop spec logic`, and they, "holds no K" and an order on the object of a verb whose frame names the collection's kind
now get scenarios. `shop features generate` only warned of the last two in 0.35.0 (`no scenario: ...`) and exited 0, so
a repository may hold such lines: after the upgrade `shop features generate --check` finds its features stale until it
is run. Have the session regenerate them and write the
handlers of the new scenarios. `shop work ready` now refuses an item a requirement of which `shop spec logic` names
`unread`, naming the requirement.

## From 0.34.1 to 0.35.0

No upgrade step, and no line that parsed before is refused.
It is a y release because the scenarios `shop features generate` writes change in ways a consuming repository's step
handlers must meet. Ask the session to regenerate the features, run the suite and update the handlers it fails on:

- **A Then after the act that brings its thing in.** The Thens that restrict a thing a response brings in now come
  after the act that brings it in, not before. A handler that read the thing before that act reads it after.
- **Counter-examples.** An every or only line's scenario now gives a thing that fails the restriction, and a
  negated Then of it:

  ```gherkin
  @g3 @r3
  Scenario: A quote read gives the messages it cites
    Given a quote q1
    And a message m1
    And the quote q1 cites the message m1
    And a message m2
    And the quote q1 cites the message m2
    And a message m3
    And the quote q1 does not cite the message m3
    When the person reads the quote q1
    Then the conversation service returns the message m1
    And the conversation service returns the message m2
    And the conversation service does not return the message m3
  ```

  Each negated Then needs a handler that brings its thing into the world (here a message the quote does not cite)
  and checks that the output does not hold it. A handler that passes whatever the output is lets the scenario pass
  a program that ignores the restriction. The Givens of a counter-example are negated too: a Given handler must
  accept "X does not V Y" (here "the quote q1 does not cite the message m3") and "the T of X is not `v`" ("the
  colour of the note n4 is not `red`").
- **A count's Then.** A count on what a response prints, with an upper bound, now gives one thing past the bound,
  and its Then states the count ("the notes service returns at most three notes"). Its handler counts the Ks in the output.
  A count that restricts a written thing ("write a batch that holds at most three items") gets no counter-example.
- **An order's Then.** A `ThenPrints` whose `step.order` is set, a (term, direction) pair, states an order. Its
  handler checks the output's order against the values the Givens set, not strictly, so that members with one value
  pass in either order.
- **`unread <id>`.** `shop spec logic` now names each requirement it has no translation of, `unread <id>: ...`, with
  a count after the findings, where it printed `no findings` before over lines it skipped. Each one it names is a
  line `shop spec logic` does not check; reword it if a construct it has a translation of says the same.

Two things are new to write. An attribute entry may say `Type: number.`, `Type: time.` or `Type: text.`: any
literal of the type is a value of it, and the type orders them, with no `Values:` or `Order:`. And a line may
compare two things' values ("the release of this repository is after the release of `migrate`") or print a
collection in an order (", ordered by release, in ascending order"). An order, or an after/before comparison, on
an attribute whose entry gives no value order, neither `Order:` nor `Type:`, is refused, naming the attribute;
"is the same as" takes any attribute. See
[Writing requirements](writing-requirements.md#3-collections-counts-comparisons-and-orders).

## From 0.34.0 to 0.34.1

No upgrade step. If `.shop/plugin-version` holds an old number, rewrite it first (see [Versions](#versions)). Then
the session regenerates the features: a scenario now has a Given for each thing its When names that no earlier Given brought in.

## From 0.33 to 0.34

0.34 changes no line that parses: `shop migrate upgrade` applies the step 0.34.0 "value kinds", which writes no file and
names each attribute whose `Values:` declares neither kind and each line that says one of its values the short way
("an item is `idea`"), by file and id. Declare each attribute's values in the glossary, `Values (adjective):` for
those that read after "is" as an adjective (`shaped`, `in-batch`) and `Values (noun):` for the rest (`idea`,
`needs-input`, a release), then reword each named line whose value is a noun to the full form, "the status of an
item is `idea`": ask the session to reword them on an item (`shop work line --retires`). Until you declare them, `shop spec check` warns
`w_value_kind` and every line parses as before.

`shop features generate` now writes every value step the full way, "the status of the item i1 is `idea`" (and "no item
whose status is `idea` exists" for "no K"). Regenerate your features; a handler keyed by `GivenK_A` or `ThenK_A`
keeps its key, and one that read the thing out of the step's text reads `step.subject` instead.

## From 0.32 to 0.33

This page's walk-through is for the maintainer of a repository on plugin 0.32. It takes you from `shop migrate status`
to a green suite on 0.33, one step at a time. Most of the work is rewording lines, and Claude can do that with you.

Here is the whole job in one picture. Asked for the upgrade, the session changes what is mechanical and its report
names, by file and id, every line to reword:

```text
upgraded to 0.33.0: the controlled language 4
...
the controlled language 4: spec/capabilities/buy.md r4 says a negated indefinite in a While clause: refused: the While clause says "does not own a cart", which reads two ways: say "owns no cart" or "a cart that the shopper does not own"
...
```

You then write a new line under a new id, and the old id is retired:

<!-- docs: context tests/scripts/fixtures/docs-shop -->
```refused
While a shopper does not own a cart, when the shopper picks a cart, the shopper shall watch a till.
```

becomes r9:

<!-- docs: context tests/scripts/fixtures/docs-shop -->
```requirement
While a shopper owns no cart, when the shopper picks a cart, the shopper shall watch a till.
```

(These lines use the fixture's glossary, a toy shop with shoppers, carts and tills, so they are read there, not in
this repository.)

## What changed in 0.33

The full note is [0.33.0 in the changelog](../CHANGELOG.md#0330-released-as-400-the-controlled-language-4). What it means for you:

- **One grammar.** Lines are read by grammar 4, built from your glossary. A line has one meaning or is refused.
- **A new marker.** Spec files say `language: codified-2`. Every tool refuses a `codified-1` file and names
  `shop migrate upgrade`.
- **Verbs say their aspect.** `(verb, action)` goes in a trigger or a response; `(verb, state)` in a While clause.
- **Packs of words.** `spec/index.md` imports `cli`, `time` or `spec`. A word of yours that a pack also has carries
  `Redefines: <pack>`.
- **No adjectives.** A coined condition like "full" is gone. Say the state with a structure, such as an attribute
  and its value.
- **Reading rules.** "the", "no", "every" and "only" mean one thing each. "The till" needs a till said before it.
- **Example data moves out.** A sample value in a line goes into its group's given block.
- **New constructs.** Counts, "two", "another", "is one of", "has no", a command's options in the trigger, time.
- **New checks.** `shop spec parse --form` shows a line's meaning, `shop spec explain` what other lines force with it,
  and `shop spec logic` gains L8: a Then that other lines already say.
- **Known limits.** Some things the language cannot say yet. They're listed in
  [the language reference](../grammar/language.md).

## Before you start

Start from a clean checkout of your default branch, with no batch building. The upgrade commits, and a batch started
on 0.32 lays lines in the old language.

## Step 1: update the plugin and the grammar tools

Update the plugin (`/plugin` in a session) and restart the session, then type "Set up the grammar tools." The session
installs them and shows you its probe of them:

```text
...
grammar:
  gf 3.12.0 (/home/vscode/.local/share/shopsystem-bdd/gf-3.12/bin/gf)
  pgf 1.1
  clingo 5.8.2
  gf-rgl 20250812 (/home/vscode/.local/share/shopsystem-bdd/gf-rgl-20250812)
```

Ask for them again even if 0.32 had them working. Grammar 4 is built on GF's resource grammar library, the
`gf-rgl` line, which 0.32 never installed. Grammar 4 is compiled against it.

Then ask "What upgrade is pending?" The session replies:

```text
the repository's plugin version: 0.32.1
the plugin's version: 0.33.0
pending upgrade step 0.33.0 "the controlled language 4": write each file's marker codified-2, import the CLI pack and give each verb its aspect where its lines decide it, and name by file and id each line that no longer parses and what else a session rewords
```

A new session tells Claude the same thing, and Claude offers you the upgrade. It runs it only when you type yes.

## Step 2: ask for the upgrade

Type "Upgrade this repository to the new plugin." The upgrade applies every pending step and commits it all as one
commit. It rewords no line. It writes three
kinds of change:

- each spec file's marker, `codified-1` to `codified-2`;
- `imports: [cli]` in `spec/index.md`, when a line uses the pack's words (run, print, refuse, name, ...);
- each verb's aspect, where its lines decide it: a verb used only in triggers and responses is an action, one used
  only in While clauses a state.

Here is the change it made to the fixture's glossary:

```diff
-- **pick** (verb): a shopper puts goods in a cart. Forms: picks, picked. Frame: shopper picks cart.
-- **own** (verb): a shopper has a cart. Forms: owns, owned. Frame: shopper owns cart.
-- **watch** (verb): a shopper looks at a till. Forms: watches, watched. Frame: shopper watches till.
+- **pick** (verb, action): a shopper puts goods in a cart. Forms: picks, picked. Frame: shopper picks cart.
+- **own** (verb, state): a shopper has a cart. Forms: owns, owned. Frame: shopper owns cart.
+- **watch** (verb, action): a shopper looks at a till. Forms: watches, watched. Frame: shopper watches till.
  - **guard** (verb): a shopper keeps a cart. Forms: guards, guarded. Frame: shopper guards cart.
```

`guard` was left alone: one line uses it as a state and another as an action, so a person decides.

Everything it cannot decide, it reports. This is the fixture's full report, which the session shows you and which
also goes into the commit message:

```text
upgraded to 0.33.0: the controlled language 4
the controlled language 4: v_t14 guard, spec/index.md: a state in r7 and an action in r8; write (verb, state) or (verb, action)
the controlled language 4: spec/capabilities/buy.md r3 says "the" with no antecedent: refused: "the till" has no antecedent: no earlier noun phrase, functional relation or declared indexical gives a till
the controlled language 4: spec/capabilities/buy.md r4 says a negated indefinite in a While clause: refused: the While clause says "does not own a cart", which reads two ways: say "owns no cart" or "a cart that the shopper does not own"
the controlled language 4: spec/capabilities/buy.md r5 no longer parses: does not parse at quickly (token 7 of 15)
the controlled language 4: spec/capabilities/buy.md r6 no longer parses: does not parse at is (token 4 of 20)
the controlled language 4: spec/capabilities/buy.md r7 no longer parses: does not parse at guards (token 4 of 21)
the controlled language 4: spec/capabilities/buy.md r8 no longer parses: does not parse at guards (token 4 of 14)
the controlled language 4: spec/index.md full is a condition (adjective) grammar 4 reads no definition of; say it with a structure in each line using it: spec/capabilities/buy.md r6
the controlled language 4: spec/capabilities/buy.md r2 holds example data: `apples`; give it in its group's given block
the controlled language 4: spec/capabilities/buy.md r2 says "exit with an error naming": "refuse the command and name" says it shorter
the controlled language 4: spec/index.md the row till | for | shopper has no cardinality, which the old check read as one: write `one` where one is meant
the controlled language 4: v_t16 command, spec/index.md: the pack cli defines it too; mark the entry Redefines: cli
```

Each kind of note, and what to do about it:

| the report says | what you do |
|---|---|
| `v_t14 <verb> ...: a state in ... and an action in ...` | write `(verb, state)` or `(verb, action)` in the glossary |
| `<line> says "the" with no antecedent` | say the thing with "a" first, or reach it through a relation |
| `<line> says a negated indefinite in a While clause` | "owns no cart", or "a cart that the shopper does not own" |
| `<line> no longer parses: does not parse at <word>` | reword the line; `shop spec parse` shows where it stops |
| `<term> is a condition (adjective) ...: <lines>` | replace the adjective with a structure, then reword each line named |
| `<line> holds example data: <value>` | move the value into the group's given block |
| `<line> says "exit with an error naming"` | "shall refuse the command and name X" |
| `the row <row> has no cardinality` | write `one` in the row where one is meant |
| `v_t16 <term> ...: the pack cli defines it too` | add `Redefines: cli.` to the entry |

## Step 3: fix the glossary, then reword the lines as an item

**The glossary first, by hand.** `spec/index.md`'s glossary entries and relation rows have no command yet, so edit
them and commit. For the fixture that was four edits: `Redefines: cli.` on `command`, `(verb, state)` on `guard`,
`one` in the `till | for | shopper` row, and the adjective `full` replaced by an attribute:

```text
- **load** (attribute of cart): how much a cart holds. Values: `empty`, `full`.
```

Some lines parse again once the glossary is right. The fixture's r7 did, after `guard` became a state. A line that
parses unchanged and means the same keeps its id.

**Then the lines, as one item.** A line in `spec/` is never edited in place. Each named line gets a new line with a
new id, and its old id goes to the capability's `retired:`. Type "Reword the lines the upgrade named." The session
notes an item, b1 "Reword buy for grammar 4", and adds each new line to it with the id it retires: r9 retires r4 and
r10 retires r3:

<!-- docs: context tests/scripts/fixtures/docs-shop -->
```requirement
While a shopper owns no cart, when the shopper picks a cart, the shopper shall watch a till.
When a shopper picks a cart, the shopper shall watch a till for the shopper.
```

Every named line of a capability goes into the one item. The readiness bar checks the whole capability with the
item's lines laid in, so a line left behind stops it. Readying b1 with r3 left behind, the session is told:

```text
work ready: b1 "Reword buy for grammar 4" is not passing:
  buy: buy#r3: refused: "the till" has no antecedent: no earlier noun phrase, functional relation or declared indexical gives a till
```

With r2, r3, r5, r6 and r8 reworded too, the item is ready, and the batch the session starts lays the lines into
`spec/`. The old ids land in `retired:`, the new ones in `unbuilt:` until the batch builds them.

Two pairs from this repository's own spec show the most common rewordings, in today's words. A check that fails and
a request that is refused are two outcomes, each said as one act:

```requirement
While an analysis tool is `missing`, when the person probes the toolchain, the toolchain service shall fail the check and name the analysis tool.
While an analysis tool is `missing`, if the person probes the toolchain, then the toolchain service shall refuse the request and name the analysis tool.
```

"The item" with nothing before it is refused:

```refused
When the person shapes the item, the backlog service shall set the status of the item to `shaped`.
```

```requirement
When the person shapes an item, the backlog service shall set the status of the item to `shaped`.
```

[Writing requirements](writing-requirements.md) has the full set of pairs, and how to read a refusal. Claude knows
them too: the [shaping-items](../skills/shaping-items/SKILL.md) skill writes the item with you when you type "Reword
the lines the upgrade named."

## Step 4: check, generate, and bind the new steps

The batch's agent runs the checks in the batch's worktree, where the lines are laid. In the fixture they found:

```text
...
warning w_example  a requirement holds example data: a code or quoted string that names no declared constant  (1)
    capability/example.org/acme/shop/buy#r14, apples
...
L8 buy#r1 says nothing other requirements do not: Then 1 by buy#r10 and buy#r11
...
```

Read the findings as a list of small jobs. `w_example` is the reworded r2 still holding `apples`: its group gets a
given block (see [the given block](reference/capability-file.md)). L8 says r1 is now said
by r10 and r11 together, so retire r1 or narrow the new lines.

Regenerating the features rewrites each one from grammar 4's reading, so expect new step wording. The reworded r4 is
now a Given of its own. Here is the scenario of r9:

<!-- docs: context tests/scripts/fixtures/docs-shop -->
```gherkin
  @r9
  Scenario: Reword buy for grammar 4
    Given a shopper s1
    And the shopper s1 owns no cart
    And a cart c1
    When the shopper s1 picks the cart c1
    Then the shopper s1 watches the till t1
```

If your handlers are registered with the plugin's `handler` (`from vocab import handler`, in `world_*.py` and
`*_handlers*.py` files under `tests/scenarios`), the check of the steps (`shop features vocab --check`) lists each step
no handler matches. The batch's agent writes a handler for each, then runs the suite. If you bind steps with plain
pytest-bdd, as [getting started](getting-started.md) does, the check cannot see your steps and reports every one: the
suite alone is run, whose missing steps fail by name.

```text
.../features/buy.feature:7: the shopper s1 picks the cart c1 | no handler for WhenHappens pick
.../features/buy.feature:8: the shopper s1 watches the till t1 | no handler for ThenDoes watch
...
```

A new id in `unbuilt:` runs as an expected failure until it is built. A reworded line whose behaviour already exists
may pass at once: check its steps test the line as now worded, then take its id out of `unbuilt:`. The handlers of a
retired line's steps that no scenario reaches any more can go.

## Older than 0.32?

The upgrade applies every pending step in order, oldest first, in one commit. Ask "What upgrade is pending?" and
the session lists them:

```text
the repository's plugin version: 0.30.0
the plugin's version: 0.33.0
pending upgrade step 0.31.0 "the workflow simplified": freeze .shop/work/, move the live requests to .shop/requests/ and write the decisions index
pending upgrade step 0.32.0 "verb frames": write each glossary entry's category as its part of speech and name each verb with no Frame:, each relational condition and each requirement that no longer parses
pending upgrade step 0.33.0 "the controlled language 4": write each file's marker codified-2, import the CLI pack and give each verb its aspect where its lines decide it, and name by file and id each line that no longer parses and what else a session rewords
```

**From 0.31**, the 0.32.0 step runs first. It writes each glossary term's part of speech and names each verb with no
`Frame:` and each condition that relates two kinds. Give each verb its frame by hand before you read the 0.33 notes:
a verb with no frame can't be given an aspect. See [0.32.0](../CHANGELOG.md#0320-released-as-300-verb-frames-parts-of-speech-in-the-glossary-and-verbs-typed-by-kind).

**From 0.30**, the 0.31.0 step runs before that. It freezes plugin 0.30's `.shop/work/`, moves the live requests to
`.shop/requests/` and writes the decisions index. Nothing there needs rewording. See
[0.31.0](../CHANGELOG.md#0310-released-as-200-the-workflow-simplified).

## On the old system?

A repository from before 0.21, with no `spec/` and `.shop/` layout, moves first: type "Move this repository from the old
system," and give the context's id (`<owner/product/context>`) when the session asks. The move (`shop migrate run`)
makes every mechanical change in one run, or none, and commits nothing.

From 0.48 it writes the `kind:` of the index file and of each design-decision and capability. It writes no `language:`:
of a relocated repository `shop spec check` names the missing `language:` of `spec/index.md` and of each capability
until a session codifies those files.

Review what it did and have the session commit it. Then the upgrade takes the repository from there through every
step to 0.33.

Next: [writing requirements](writing-requirements.md) for the language you're rewording into,
[troubleshooting](troubleshooting.md) when a line keeps being refused, or the [changelog](../CHANGELOG.md).
