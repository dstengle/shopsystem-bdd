# shopfloor

Specs drift from the tests, and Claude guesses at what you meant. With shopfloor, every requirement means one thing
and becomes a test that the code has to pass.

It is for developers who build software with Claude Code and want what they asked for written down, checked and
tested, not left in a chat. Your first session ends with a small product built from an empty folder: its first
requirement lines, their scenarios passing, and the code merged from a reviewed pull request.

It runs on Linux x86_64 and on macOS on Apple silicon; on an Intel Mac or Windows, run it in an x86_64 Linux
devcontainer. In an empty folder, start Claude Code and type:

```text
/plugin marketplace add dstengle/shopfloor
/plugin install shopfloor@shopfloor
```

then restart the session and type `/tutorial` to be walked through that first session one step at a time.
[Install](#install) has what else you need.

shopfloor is a Claude Code plugin that keeps what you want of your software as requirement lines in a controlled
language: plain English with a strict grammar, so every line has exactly one meaning, which a logic check holds
against every other line. Each line becomes a Gherkin scenario, the acceptance test the code must pass, and nobody
writes the feature file by hand.

## A requirement and its scenario

Here is a line from the notes example ([`docs/examples/notes-cli/`](docs/examples/notes-cli/)), a small notes tool
kept whole in this repository:

<!-- docs: context docs/examples/notes-cli -->
```markdown
- [r4] When the person removes a note, the notes service shall set the status of the note to `removed`.
```

And here is the scenario `shop features generate` wrote from it:

<!-- docs: context docs/examples/notes-cli -->
```gherkin
Feature: Notes
  Narrator: the person

  @r4
  Scenario: Removing a note sets its status to removed
    Given a note n1
    When the person removes the note n1
    Then the notes service sets the status of the note n1 to `removed`
```

The when clause became the When (a request: the person asks the notes service for its operation `remove`), the
shall clause the Then (the service's response). The line says nothing of a command or a screen, so it holds behind
any interface. A developer binds the steps once in pytest-bdd, and the scenario runs in the suite from then on.

## What it will not let you write

A line the grammar cannot read to one meaning is refused before anyone builds it. In the notes example
([`docs/examples/notes-cli/`](docs/examples/notes-cli/)), ask the session whether this line reads:

<!-- docs: context docs/examples/notes-cli -->
```refused
When the person adds a note with a title and a tag, the notes service shall keep it.
```

and it answers with what the parser says of it:

```text
does not parse at it (token 19 of 20)
  parsed up to: When the person adds a note with a title and a tag, the notes service shall keep
  nearest words: its, list
  may follow: agent, artifact, check, note, parameter, reason, request, response, service, tag, thing
outcome: refused
```

Without it, "it" could be the note, the title or the tag, and whoever built the line would pick one. Name the one
you mean:

<!-- docs: context docs/examples/notes-cli -->
```requirement
When the person adds a note with a title and a tag, the notes service shall keep the note.
```

and the session answers with the line's one meaning, the note it keeps the note added (`x2` in both):

```text
shall [x1: agent the person (constant), x4: service the notes service (constant)]
  when [x2: note, x3: tag]
    request(e1, notes.add, subject: x1, object: x2)
    param(e1, title, some)
    param(e1, tag, x3)
  response
    keep(e2, subject: x4, object: x2)
outcome: done
```

Two lines can each parse and still contradict. The example's domain model
([`spec/modules/notes-cli.md`](docs/examples/notes-cli/spec/modules/notes-cli.md)) gives the note its status and the
one way that status may change:

```model
object note
  attributes: title (text); status: kept | removed
  lifecycle status: kept → removed
  relations: under → tag (many)
```

The model says what may happen, the lines what shall, and the logic check holds them together. Laid in a copy of the
notes example, beside its r4, this second line of what removing a note does:

<!-- docs: context docs/examples/notes-cli -->
```markdown
- [r4] When the person removes a note, the notes service shall set the status of the note to `removed`.
- [r11] While the status of a note is `kept`, when the person removes the note, the notes service shall set the status of the note to `kept`.
```

is caught by the logic check the session runs on every line:

```text
L1 notes#r4 and #r11 clash: on "the person removes a note" with a note that is `kept`, r4 sets the status of a note to `removed` and r11 to `kept`
precedence notes#r4: the If line notes#r5 takes precedence over it on its trigger
precedence notes#r8: the If line notes#r5 takes precedence over it on its trigger
precedence notes#r11: the If line notes#r5 takes precedence over it on its trigger
1 finding: 1 L1
outcome: failed
```

Without it, both scenarios would be generated, no code could pass them both, and the clash would be found in a red
build, or never. What r11 meant, that a removed note is still kept, is said without undoing r4:

<!-- docs: context docs/examples/notes-cli -->
```markdown
- [r11] When the person removes a note, the notes service shall keep the note.
```

```text
precedence notes#r4: the If line notes#r5 takes precedence over it on its trigger
precedence notes#r8: the If line notes#r5 takes precedence over it on its trigger
precedence notes#r11: the If line notes#r5 takes precedence over it on its trigger
no findings
outcome: passed
```

The check also names each line that an If line takes precedence over, here r5's refusal of a note already removed:
where both could fire, only the If line's response happens, so the pair is no clash.

A single line can also ask for what the model does not allow. The lifecycle has no way back from `removed`, so this
line, laid alone as r11, which would bring a removed note back whenever the notes are listed:

<!-- docs: context docs/examples/notes-cli -->
```markdown
- [r11] While the status of a note is `removed`, when the person lists the notes, the notes service shall set the status of the note to `kept`.
```

is caught against the model:

```text
L3 notes#r11 sets the status of a note from `removed` to `kept`, which no transition allows
precedence notes#r4: the If line notes#r5 takes precedence over it on its trigger
precedence notes#r8: the If line notes#r5 takes precedence over it on its trigger
1 finding: 1 L3
outcome: failed
```

Either the model gains the transition, a change to the domain made on purpose, or the line asks for what the
lifecycle allows, the removed note listed with its status:

<!-- docs: context docs/examples/notes-cli -->
```markdown
- [r11] While the status of a note is `removed`, when the person lists the notes, the notes service shall return the status of the note.
```

```text
precedence notes#r4: the If line notes#r5 takes precedence over it on its trigger
precedence notes#r8: the If line notes#r5 takes precedence over it on its trigger
no findings
outcome: passed
```

## The basic flow

You type in your own words; Claude runs the plugin's tools and shows you what they wrote.

1. **You tell Claude what the product is for.** Claude keeps it in the product file: the product (`shop spec product`),
   who it serves (`shop spec actor`) and the jobs they want done (`shop spec job`), each job given to the bounded
   context that does it.
2. **You tell Claude what you want of a context.** Claude shapes it into an item of the backlog with its requirement
   lines, each group of lines serving a job, and checks each one with `shop spec parse` and `shop spec logic`.
3. **Claude readies the item.** It is ready when its lines parse, clash with nothing and their scenarios can be
   written; you may skim the lines, but no approval is waited on.
4. **Claude builds a batch.** The ready items are built together, each scenario seen red, then green, and the batch
   ends in one pull request, reviewed once.
5. **You merge it.** Its items are delivered.

## Ports and adapters

A context is built in the shape of domain-driven design and hexagonal architecture. Its core is its domain model
(`spec/modules/`): the objects, and the services with the operations an actor requests of them, each operation's
parameters, outcomes and refusal reasons. The requirement lines are the business rules of those operations and name
no interface. Every word of a line names one element of the context's domain model, an object, a value, a service or
an operation, through its vocabulary.

An adapter binds an interface to the core. `spec/adapters/cli.toml` names the program, maps each operation to its
command and each parameter to its option, and lists under each operation the requirement lines that govern it
([the notes example's](docs/examples/notes-cli/spec/adapters/cli.toml)). `shop spec check` fails a contract that has
fallen behind the lines, or that names a command or an option the program does not have. An HTTP service in front of
the same model would be one more adapter, with the same lines.

What the core asks of the world outside is a driven port: a module of kind `port`, whose service's operations the
core's lines request, and whose own lines say what it does when asked. The notes example stores its notes through one,
[note storage](docs/examples/notes-cli/spec/modules/note-storage.md), answered by a file store. `shop spec check` holds
the core and the port to each other: every operation of the port requested by a core line, every outcome of it handled
by one, and every port line relied on by a core line that requests its operation.

## Three kinds of decisions

A design choice is kept as a decision, `spec/decisions/<nnnn>-<slug>.md`, and its tier says what holds it:

| tier | what enforces it |
|---|---|
| `check` | the tests it names, which `shop spec decisions --check` runs |
| `requirement` | the requirement lines it names, each with its scenario |
| `judgement` | a reviewer: every batch hands the `pr-reviewer` agent the decisions its items refer to and the `judgement` ones for any code |

## From conversation to code

Every step is kept, so any line of code leads back to the words that asked for it:

- the person's words, kept as a **quote** (`shop work quote`);
- the **item** of the backlog that cites the quote;
- its **requirement** lines, each group serving a job;
- each line's **scenario**, generated;
- each **commit** of the batch, ending with its `Item: b<n>` line;
- the batch's **pull request**, naming its items.

Ask the session "Trace the job keep-notes" and it reads the chain back from the job:

<!-- docs: context docs/examples/notes-cli -->
```text
the trace of the job keep-notes:
  coordination: port request
  notes#r2 (serves the job by its own line): If the person adds a note without a title, then the notes service shall refuse the request and name the title.
  notes#r6 (serves the job by its own line): When the person adds a note with a title and a tag, the notes service shall store the note under the tag.
  notes#r9 (serves the job by its own line): When the note storage service completes the request to store a note, the notes service shall keep the note.
  note-storage#r1 (governs the operation notes#r6 uses): When the notes service stores a note, the note storage service shall keep the note.
  example.org/notes/file-system:files#r2 (governs the operation file-system.read of bounded-context/example.org/notes/file-system@2017, which bounded-context/example.org/notes/notes-cli/adapter/file-store uses for note-storage.store): ...
  example.org/notes/file-system:files#r3 (governs the operation file-system.read of bounded-context/example.org/notes/file-system@2017, which bounded-context/example.org/notes/notes-cli/adapter/file-store uses for note-storage.store): ...
  example.org/notes/file-system:files#r1 (governs the operation file-system.write of bounded-context/example.org/notes/file-system@2017, which bounded-context/example.org/notes/notes-cli/adapter/file-store uses for note-storage.store): ...
  adapter spec bounded-context/example.org/notes/notes-cli/adapter/file-store (realises the port line note-storage#r1)
```

## Other distinctive features

- **Requests between bounded contexts**: a context asks an upstream one for behaviour in that context's own words
  (`shop work request`), and the upstream accepts it into its own backlog.
- **Directives in place of memory**: a short-term direction you give is kept as a directive (`shop work directive`)
  and shown to every session while it is live, never in a model's memory.
- **Measured batch cost**: `shop measure batch` writes a batch's wall time, session time, tokens and cost by role,
  review findings and defects, read from git and the sessions' transcripts.
- **Upgrades between releases**: `shop migrate upgrade` moves a repository from an older release to this one.

## What the plugin keeps

Everything the plugin keeps is a file in your repository, committed with git: the spec under `spec/`, the scenarios
under `features/`, and the items, batches, records and directives under `.shop/`. Your own words are kept too: the
UserPromptSubmit hook notes which session transcript you are writing in, and when a session cites what you typed for an
item or a line, `shop work quote` copies your message, with the two before and after it, from that transcript into
`.shop/quotes/<n>.md` of your repository and commits it.

Nothing leaves your machine but what the session pushes to your git remote, and what it posts with `gh` on GitHub:
a batch's pull request on your repository, and a request on the repository of the upstream context it asks. With the
reporting-an-issue skill, a report about the plugin goes to dstengle/shopfloor only after you agree to its draft. The
plugin's commands send nothing anywhere else; what Claude Code itself sends to its model is Claude Code's.

## Install

In an empty folder for your project, start Claude Code and type:

```text
/plugin marketplace add dstengle/shopfloor
/plugin install shopfloor@shopfloor
```

Restart the session, then type `/tutorial` to be guided through a first product, or type "Set up this repository for
the plugin." to set up your own. Setting up, the session runs `shop tools install` for the grammar tools, founds the
context (`spec/`, `.shop/`, `features/`) and commits it.

You need Linux x86_64 or macOS on Apple silicon (on an Intel Mac or Windows, an x86_64 Linux devcontainer), Python 3,
git and GitHub's `gh`. The one command you type yourself is `gh auth login`, in a terminal, so a batch can open its
pull request; the session runs the rest. [Getting started](docs/getting-started.md) walks through each thing to type.

## Where next

| if you want to | read |
|---|---|
| set up a repository and see a first scenario go green | [Getting started](docs/getting-started.md) |
| follow a product from an empty folder to a merged batch | [Tutorial](docs/tutorial.md) |
| know what to tell the session | [Working with the session](docs/working-with-claude.md) |
| write and review requirement lines | [Writing requirements](docs/writing-requirements.md) |
| know the parts of a spec, adapters and decisions | [Concepts](docs/concepts.md) |
| look up a command | [Commands](docs/reference/commands.md) |
| see the skills and agents | [The docs' home](docs/index.md) |
| know what a word of the plugin means | [Glossary](docs/glossary.md) |

Every page is listed in [the docs' home](docs/index.md); what changed is in [CHANGELOG.md](CHANGELOG.md). The plugin
is under the [Apache License 2.0](LICENSE), with [third-party notices](THIRD_PARTY_NOTICES.md).
