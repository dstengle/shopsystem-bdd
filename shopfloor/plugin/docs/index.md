# The shopfloor docs

This is the home of the plugin's documentation. Start here when you want to know which page to read next.

With the plugin, you tell Claude what your product is for first: who it serves and the jobs they want done, each job
given to the bounded context that does it. Then you tell it what you want of a context, and it is kept as plain-English
lines that a tool can parse, each group of them serving a job. Here is one:

```requirement
While the status of an item is `idea`, when the person shapes the item, the backlog service shall set the status of the item to `shaped`.
```

That line becomes a scenario in a feature file, and the scenario is the acceptance test the work must pass:

```gherkin
@g14 @r14
Scenario: An idea shaped becomes shaped
  Given an item i1
  And the status of the item i1 is `idea`
  When the person shapes the item i1
  Then the backlog service sets the status of the item i1 to `shaped`
```

Both are real: they are `r14` of the plugin's own spec, kept in dstengle/shopsystem-bdd, [`spec/capabilities/items.md`](https://github.com/dstengle/shopsystem-bdd/blob/main/shopfloor/spec/capabilities/items.md)
and its scenario in [`features/items.feature`](https://github.com/dstengle/shopsystem-bdd/blob/main/shopfloor/features/items.feature).

## Where to start

**If you work through the session** and let it run the commands:
[getting started](getting-started.md), [working with the session](working-with-claude.md), [concepts](concepts.md), then
[troubleshooting and FAQ](troubleshooting.md).

**If you write or review requirement lines**, in the backlog or on a pull request:
[getting started](getting-started.md), [concepts](concepts.md), [writing requirements](writing-requirements.md),
[troubleshooting](troubleshooting.md), then the language's reference, [`grammar/language.md`](../grammar/language.md).

**If you build against the generated features**, writing the step handlers and fixing red tests:
[getting started](getting-started.md), [the tutorial](tutorial.md), [the tour of the internals](internals-tour.md),
[the capability file](reference/capability-file.md), [commands](reference/commands.md), then
[how it works](how-it-works.md).

**If you maintain a repository on an older release** and are moving it to this one:
[getting started](getting-started.md), [upgrading](upgrading.md), [writing requirements](writing-requirements.md),
[troubleshooting](troubleshooting.md), then [`CHANGELOG.md`](../CHANGELOG.md).

## The map

```mermaid
flowchart LR
  R[README] --> I[docs index]
  I --> GS[Getting started] --> TU[Tutorial] --> C[Concepts] --> W[Writing requirements]
  I --> TW[Working with the session]
  I --> RC[Recipes]
  I --> REF[References]
  I --> TS[Troubleshooting]
  I --> IT[Tour of the internals]
  I --> UP[Upgrading]
```

Read left to right: the front door, then the walk from setting up, through the tutorial, to writing lines. The branches are the pages you
reach for when you need them.

## Every page

**Learning**, step by step, with real commands and output:

- [Getting started](getting-started.md): from an empty repository to a first green scenario.
- [Tutorial: the notes product from an empty folder](tutorial.md): every step of the loop, product, actor and
  jobs, context, capability, model, lines, batch, merge and plays, with what you type, what the session runs and the
  files it writes, ending at the notes example; replayed as a test.
- [A tour of the internals](internals-tour.md): what the session runs underneath, one small feature followed from an
  idea to a merged batch.

**Doing**, answers to "how do I ...":

- [Working with the session](working-with-claude.md): what to tell the session, what Claude does, and what is asked of you.
- [Recipes](recipes.md): short steps for the tasks that come up, from a new vocabulary word to a defect.
- [Upgrading](upgrading.md): moving a repository from an older release with `shop migrate upgrade`, and the version
  numbering, each release's section newest first.
- [Troubleshooting and FAQ](troubleshooting.md): a refusal you met, what it means, and what to do.

**Knowing**, the ideas behind the workflow:

- [Concepts](concepts.md): the specification's four parts (domain model, vocabulary, requirements, decisions),
  services and operations, adapter contracts, the catalogues, and the words of the workflow from item to request,
  with the records policy.
- [Writing requirements](writing-requirements.md): the controlled language for writers, with "this, not that" pairs.
- [How it works](how-it-works.md): from a line to a test, and the machinery of a batch.
- [Glossary](glossary.md): the plugin's words (bounded context, controlled language, shop, item, batch, ready,
  upstream, GF), each in plain words.

**Looking up**, exact and complete:

- [Commands](reference/commands.md): `shop` and every subcommand of `shop work`, `shop spec`, `shop features`, `shop
  tools`, `shop measure` and `shop migrate`.
- [The layout file and the shop file](reference/layout.md): a context's layout file `context.toml`, its keys and
  defaults, the shop file `shop.toml` with its contexts and record, and the commands that read them.
- [The domain model](reference/domain-model.md): the model and vocabulary files, their syntax and their checks.
- [Adapter contracts](reference/adapters.md): the response envelope and the CLI's contract, `spec/adapters/cli.toml`,
  with the requirement lines that govern each operation.
- [The capability file](reference/capability-file.md): the files of a spec, section by section.
- [The design model](reference/design-model.md): the kinds a context keeps, the rules `shop spec check` holds, and the
  catalogues as specification.
- [The code map](https://github.com/dstengle/shopsystem-bdd/blob/main/shopfloor/docs/reference/code-map.md): each Python file of the plugin's `scripts/` and each test helper
  with the one concern it holds; shopfloor's, kept beside the plugin and not installed.
- [`grammar/language.md`](../grammar/language.md): the language's reference, every rule with its readings.
- [`grammar/constructs.md`](../grammar/constructs.md): the construct catalogue, each construct a line may use, generated.
- [`grammar/rules.md`](../grammar/rules.md): the rule catalogue, each rule `shop spec check` holds, generated.
- [`grammar/packs/`](../grammar/packs/): the word packs a context imports (`base`, `request`, `spec`, `time`; `cli` retired in 0.38.0).

**History**, kept as it was:

- [`CHANGELOG.md`](../CHANGELOG.md): every release, newest first.
- [`docs/history/`](https://github.com/dstengle/shopsystem-bdd/blob/main/shopfloor/docs/history/README.md): documents of earlier releases, such as design model v5.

## Skills

Claude picks these up from what you type. You never have to name one.

| skill | what it does |
|---|---|
| `shopfloor:brainstorming` | Works an idea through with you, one question at a time, until what you want and why is clear enough to shape. |
| `shopfloor:shaping-items` | Sets up a repository with no spec yet, and turns what you want built here into an item with requirement lines, and readies it. |
| `shopfloor:triaging-ideas` | Goes through the ideas in no epic with you, one cluster of related ideas at a time, proposing a title and a goal for each; opens the draft epics you accept, joins their ideas and places each in its part of the product. |
| `shopfloor:breaking-down-an-epic` | Breaks a goal larger than one item into its items, each a vertical slice usable end to end, with the order they depend on. |
| `shopfloor:building-a-batch` | Builds the ready items in a batch and takes it to one reviewed pull request. |
| `shopfloor:taking-in-a-request` | Answers a request another context asked of this one, from offer to accepted item. |
| `shopfloor:raising-a-request` | Asks an upstream context for behaviour you need, in that context's own words. |
| `shopfloor:reporting-an-issue` | Files a bug you hit in the plugin, or a feature you want of it, as an issue on its repository `dstengle/shopfloor`, after you agree to the draft. |
| `shopfloor:reviewing-reports` | Goes through the reports users filed on the plugin that no item takes in yet, and takes each into the backlog, answers it or declines it with a reason. |
| `shopfloor:writing-a-directive` | Keeps a standing direction you give in your own words ("from now on ...", "until I say otherwise ...") as a directive, shown to every session while it is live; says so in one line. |
| `shopfloor:handing-off` | Before you restart, or when you ask for a handoff, writes what the session was doing, what you settled, its next step and its open questions with `shop work handoff`, and tells you to restart; the next session starts from it. |
| `shopfloor:reviewing-directives` | Goes through your live directives with you and proposes for each to promote it to a backlog item or a lasting rule, keep it, or drop it; acts only on your word. |
| `shopfloor:reviewing-operations` | Reviews how the system performs across batches every few batches, and turns each trend or outlier that calls for work into a backlog item. |
| `shopfloor:reviewing-an-interface` | Looks at the pages of an interface in a browser before each merge that changes them, and has personas, agents standing in for people, do the same tasks on it in rounds until nothing blocks them. |
| `shopfloor:deciding-a-screen` | Before a screen's look or flow is settled, agrees with you first the things it shows, their names and the flow of the task, then puts you two or three options for its look, each with its reason and shown as a run of the screen (for the terminal mail client, a screenshot or a text capture); keeps your pick as a design-decision the screen's item cites. |
| `shopfloor:checking-every-screen` | When you say something feels wrong about a screen, writes it once as a rule of the channel citing your words, kept in the channel's registry under `tests/channel/` of the product's context, with a check that walks every screen of the channel (a Textual pilot walk for the terminal, a browser check for the web) and asserts the rule on each, so it does not come back. |
| `shopfloor:analyzing-a-batch` | Measures a closed batch: what it cost, how long it took, and what to change. |
| `shopfloor:tutorial` | Walks you through [the tutorial](tutorial.md) one step at a time in an empty folder, checking each step; only when you type `/tutorial`. |

## Agents

| agent | what it does |
|---|---|
| `shopfloor:batch-implementer` | Builds one task of a batch, one item, in its own worktree; dispatched by a batch, not for general use. |
| `shopfloor:item-shaper` | Shapes one item of a wave, its lines and its readiness; dispatched by the shaping workflow, not for general use. |
| `shopfloor:pr-reviewer` | Reviews a batch's pull request once, and replies with graded findings; it changes nothing. |
| `shopfloor:architecture-reviewer` | Reviews the shape of the code, only when you ask for it; it changes nothing. |
| `shopfloor:trial-runner` | Runs one trial of a plugin command on a target and records what it measured. |
| `shopfloor:interface-persona` | Stands in for one person using an interface, does their tasks with a browser alone and reports what stopped them; dispatched in a persona round, not for general use. |

Next: [getting started](getting-started.md), or [working with the session](working-with-claude.md) if the plugin is already
set up.
