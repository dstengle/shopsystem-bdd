<!--
The commands and files on this page are replayed by tests/scripts/test_docs_tutorial.py, in order, in an empty
temporary folder: each `$ ` line runs and prints what is shown (`...` cuts a path or a line that changes run to run),
each block after a `tutorial: file` comment is written whole at the path it names, and the `tutorial: merge` comment
is the person's merge, made on a stand-in for GitHub (tests/scripts/stub_gh.py, whose pull request URLs are
github.com/ex/ctx's). The folder it ends with is compared with docs/examples/notes-cli/. Outputs are from those runs,
on 2026-12-09, from the plugin's main.
-->

# Tutorial: the notes product from an empty folder

This tutorial builds a small product, a command-line notes tool, from an empty folder to the context kept whole in
[`docs/examples/notes-cli/`](examples/notes-cli/README.md). It goes in the order the work goes: the product, its actor
and jobs, the bounded context that does them, a capability, its domain model, its requirement lines, the batch that
builds them, the merge, and the actor the context plays; then a driven port the notes are stored through, its lines
retiring two of the first ones, built in a second batch, and the adapter spec of the file store that answers it.

Each step has three parts:

- **You type**: your side of the conversation, the one thing you type to the Claude Code session.
- **The session does**: the commands it runs for you, with what they print. You never type these; they are here so you
  can see what happens underneath.
- **The files**: what the step writes or changes in your folder.

[Getting started](getting-started.md) is the short version of the same walk; this page shows every command and every
file. Commands are written as `shop ...`; [how the commands are run](reference/commands.md#how-the-commands-are-run)
shows how to run one yourself.

To be walked through it instead, type `/tutorial` in the empty folder: the plugin's tutorial skill shows one step at
a time, lets you type its words, checks the step's outcome in your folder and offers the step's commands when the check
fails. Your progress is kept in the folder's `.tutorial/`, so a later session goes on where you stopped.

## Before you start: an empty folder

Install the plugin as [getting started](getting-started.md#2-install-the-plugin) says, in an empty folder, and restart
the session. You need two more things:

- **A git identity**, the name and address the commits are made with. If git has none, the session asks you for them
  and sets them before it founds the context: you type no command for it.
- **A GitHub repository of your own**, empty, that you can push to, with `gh` logged in (`gh auth login`). The page's
  `https://github.com/example/notes-cli` stands for it: type your repository's address in its place. The walk can't go
  past step 7 without it, since the batch's pull request is opened there and merged in step 8. Before that, a `shop`
  command that can't push keeps its commit and prints `not pushed: ...`, but the `git push` of steps 3 and 5 fails.

The session runs each `shop ...` command from the plugin's `scripts/shop`, which is not on your `PATH`; to walk the page
by hand, first make the alias `shop` as [how the commands are run](reference/commands.md#how-the-commands-are-run) says.
Run the commands from the folder you started in: the paths on this page are relative to it.

**You type:**

> Set up this repository for the plugin. It's the notes CLI: a command-line tool that keeps short notes, where the
> person adds a note, lists them and removes one. It is not an editor and not a sync service. Push it to
> https://github.com/example/notes-cli.

The session proposes the context's id, `bounded-context/<domain>/<path>`, from the folder's name, and what the context
is for from your words, and asks you only to confirm, as [getting started](getting-started.md#3-set-up-the-repository)
shows:

```text
I'll found the context bounded-context/example.org/notes/notes-cli, for keeping a writer's notes. Shall I?
```

You confirm, or tell it what to change: "Yes."

**The session does:** it makes the folder a git repository with the GitHub remote you named, and founds the context
with its id and purpose.

```console
$ git init -q -b main
$ git remote add origin https://github.com/example/notes-cli.git
$ shop migrate init --id bounded-context/example.org/notes/notes-cli --purpose "A command-line tool that keeps short notes: the person adds a note, lists them and removes one. It is not an editor and not a sync service."
wrote .gitignore
wrote .shop/backlog/.gitkeep
wrote .shop/delivery.toml
wrote .shop/plugin-version
wrote .shop/records/README.md
wrote features/.gitkeep
wrote spec/capabilities/.gitkeep
wrote spec/index.md
wrote spec/modules/.gitkeep
wrote spec/universal.md
wrote spec/vocabulary/.gitkeep
wrote tests/scenarios/conftest.py
```

**The files:** `spec/index.md` (the context's id, language and purpose), `spec/universal.md` (no universal condition
yet), the empty `spec/modules/`, `spec/vocabulary/` and `spec/capabilities/`, `features/`, `.shop/` for the backlog and
records, and `tests/scenarios/conftest.py`, in one commit.

## 1. The product

**You type:**

> The notes tool is a product of its own, example.org/notes. It's there to keep a writer's passing thoughts at hand.

**The session does:** it declares the product in the shop's product file.

```console
$ shop spec product example.org/notes --purpose "Keep a writer's passing thoughts at hand."
declared the product example.org/notes
```

**The files:** `.shop/product/product.toml`, the product's id and purpose. Every product command is one commit of this
file, pushed; nothing writes it by hand.

## 2. The actor and the jobs

**You type:**

> It's for a writer. When a thought comes up, they want to note it down so they can find it later. When they sit down
> to write, they want to see every note they kept. And they clear out the notes they're done with.

**The session does:** it names the product's actor, the writer, and writes each thing the writer wants done as a
**job**, its statement in the one form `When <situation>, <actor> wants <motivation>, so they can <outcome>.`.
Finding notes and clearing them out make no sense before notes are kept, so those two jobs **need** `keep-notes`.

```console
$ shop spec actor "the writer"
declared the product actor the writer
$ shop spec job keep-notes --actor "the writer" --statement "When a thought comes up, the writer wants to note it down, so they can find it later."
declared the job keep-notes
$ shop spec job find-notes --actor "the writer" --statement "When the writer sits down to write, the writer wants to see every note they kept, so they can pick one up." --needs keep-notes
declared the job find-notes
$ shop spec job clear-notes --actor "the writer" --statement "When a note is done with, the writer wants to remove it, so they can keep the list short." --needs keep-notes
declared the job clear-notes
```

**The files:** the actor and the three jobs in `.shop/product/product.toml`, one commit each.

## 3. The context

**You type:**

> Keeping, finding and clearing notes is the core of it, and this repository does all three. It's kept on its own,
> in the shop example.org/notes/shop. It only needs the request words, nothing of the base pack.

**The session does:** it draws the product's domain map: one core subdomain for the three jobs, this bounded context
addressing it, and each job given to the context.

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
```

The domain map says which shop keeps the context; the shop itself keeps it under its id, and then inspects its
configuration: the bounded contexts it keeps and the plugin's release, in `.shop/plugin-version`. The inspection
names every part that is missing or wrong, with the command that mends it; here there is none.

```console
$ shop work context keep bounded-context/example.org/notes/notes-cli
kept bounded-context/example.org/notes/notes-cli
$ shop work inspect
the shop keeps every part of its configuration
```

Then it gives the context's index its short title, `notes`, and the one pack you asked for: `shop migrate init` imports
`base` and `request`, and the notes words need only `request` (*request*, *service*, *refuse*, *return* and the rest).
No command writes these two fields, so the session writes the file, `spec/index.md`, and commits it:

<!-- tutorial: file spec/index.md -->
```markdown
---
id: bounded-context/example.org/notes/notes-cli
kind: bounded-context
title: notes
language: codified-2
imports: [request]
---

# notes

## Purpose

A command-line tool that keeps short notes: the person adds a note, lists them and removes one. It is not an editor
and not a sync service.

## Composition
```

```console
$ git add spec/index.md
$ git commit -q -m "The notes context: its title and the request pack"
$ git push -q origin main
```

`shop spec check` says what is still to do, as warnings: no actor here plays the writer yet, and nothing serves the
jobs. None of them is a problem: each is expected at this stage, and the `remedy:` line under it says what clears it.

```console
$ shop spec check
warning w_unplayed_actor  a product actor of a job held here that no actor of this bounded context plays  (3)
  remedy: expected in a new bounded context until an actor of it plays the product actor (`shop spec plays <product actor> --in <bounded context> --as <actor>`), once its first lines are merged
    clear-notes, the writer
    find-notes, the writer
    keep-notes, the writer
warning w_unreached_sub  a subdomain of a job held here whose trace reaches no bounded context that addresses it  (3)
  remedy: expected in a new bounded context until the job's trace reaches a bounded context that addresses the subdomain, once the lines serving the job are merged
    clear-notes, note-keeping
    find-notes, note-keeping
    keep-notes, note-keeping
warning w_unserved_job  a job nothing serves  (3)
  remedy: expected in a new bounded context until a requirement group serves the job (`shop work line <item> --serves <cap>#g<n> <job>`)
    job/example.org/notes/notes-cli/clear-notes
    job/example.org/notes/notes-cli/find-notes
    job/example.org/notes/notes-cli/keep-notes
0 violations, 9 warnings, 0 unresolved references, 0 file problems
```

**The files:** the subdomain, the context and its three jobs in `.shop/product/product.toml`; the context in
`.shop/contexts.toml`; `spec/index.md`.

## 4. The capability

**You type:**

> I want a command-line notes tool. I add a note with a title and a tag, I list the notes, and I remove one. A note
> without a title is refused, and a note that's already removed can't be removed again.

**The session does:** its `shaping-items` skill takes this up. It keeps your words as a quote (`shop work quote`,
which reads your message from the session's transcript, so it is not run here), writes the idea down as an item in
the backlog, refines it once its notes hold the context you gave, shapes it, and opens on the item a new capability,
`notes`, in a new module of the model, `notes-cli`.

```console
$ shop work idea "A command-line notes tool"
i1 "A command-line notes tool" idea
$ shop work refine i1 --note "the person said what a note holds, what is listed and what is refused"
i1 "A command-line notes tool" refined
$ shop work shape i1 --note "the person adds a note with a title and a tag, lists the notes and removes one; a note without a title is refused, and a removed note is not removed again"
i1 "A command-line notes tool" shaped
$ shop work line i1 --capability notes --narrator "the person" --module notes-cli "Adding, listing and removing notes."
i1 "A command-line notes tool": a new capability notes
```

**The files:** `.shop/backlog/i1.md`, the item, with its notes and the capability's block under `## Requirements`.
Nothing under `spec/` changes until the item's batch applies it (step 7).

## 5. The model

**The session does:** it writes on the item what there is and what can be asked of it, the domain model of the module
`notes-cli`: a note with a title, a status and its tags, and the notes service with its three operations, each
operation's outcomes, and the person who asks.

```console
$ shop work line i1 --into notes --model "object note
  attributes: title (text); status: kept | removed
  lifecycle status: kept → removed
  relations: under → tag (many)

object tag

service notes
  operation add(title, tag)  outcomes: done → the note | refused: no title
  operation list()  outcomes: returned → every note
  operation remove(note)  outcomes: done

actor the person kind of agent"
i1 "A command-line notes tool": model lines of notes-cli
```

Then the words a line may use, each naming one element of the model. A verb that names an operation is how a line
says a request:

```console
$ shop work line i1 --into notes --term="- **the notes service** (proper noun) → service notes. What answers the person's requests about notes." --term="- **note** (noun) → object note. One short text the person keeps, with a title." --term="- **tag** (noun) → object tag. A word the person files a note under." --term="- **title** (attribute) → attribute note.title. The one line that names a note." --term="- **status** (attribute) → attribute note.status. Whether a note is kept or removed." --term="- **kept** (adjective) → value note.status kept." --term="- **removed** (adjective) → value note.status removed." --term="- **add** (verb, action) → operation notes.add. Forms: adds, added. Frame: <actor> adds <note>." --term="- **list** (verb, action) → operation notes.list. Forms: lists, listed. Frame: <actor> lists the notes." --term="- **remove** (verb, action) → operation notes.remove. Forms: removes, removed. Frame: <actor> removes <note>."
i1 "A command-line notes tool": 10 vocabulary entries of notes-cli:
...
```

The person is a word every module reads, so it goes into the shared vocabulary, `spec/vocabulary/shared.md`. It is
kept on the item too, and its batch writes it there with the rest:

```console
$ shop work line i1 --shared --term="- **the person** (proper noun) → actor the person. The human at the terminal."
i1 "A command-line notes tool": a vocabulary entry of the shared vocabulary
```

**The files:** the item's `### notes-cli model` block with its vocabulary entries, and its `### shared model` block
with the person's, in `.shop/backlog/i1.md`. [The domain model](reference/domain-model.md) has the syntax of both.

## 6. The lines

**The session does:** it writes what you typed as requirement lines, one group each, and dedicates each group to the
job it does (`--serves`). No line names a command, an option or an exit code: they say what the person asks of the
notes service and what it answers.

<!-- docs: context docs/examples/notes-cli -->
```console
$ shop work line i1 --into notes --group "A note added with a title and a tag is kept" "When the person adds a note with a title and a tag, the notes service shall keep the note under the tag." --serves keep-notes
i1 "A command-line notes tool": notes#r1 When the person adds a note with a title and a tag, the notes service shall keep the note under the tag.
i1 "A command-line notes tool": notes#g1 serves keep-notes
$ shop work line i1 --into notes --group "A note added without a title is refused" "If the person adds a note without a title, then the notes service shall refuse the request and name the title." --serves keep-notes
i1 "A command-line notes tool": notes#r2 If the person adds a note without a title, then the notes service shall refuse the request and name the title.
i1 "A command-line notes tool": notes#g2 serves keep-notes
$ shop work line i1 --into notes --group "Listing the notes returns every note" "When the person lists the notes, the notes service shall return every note." --serves find-notes
i1 "A command-line notes tool": notes#r3 When the person lists the notes, the notes service shall return every note.
i1 "A command-line notes tool": notes#g3 serves find-notes
$ shop work line i1 --into notes --group "Removing a note sets its status to removed" 'When the person removes a note, the notes service shall set the status of the note to `removed`.' --serves clear-notes
i1 "A command-line notes tool": notes#r4 When the person removes a note, the notes service shall set the status of the note to `removed`.
i1 "A command-line notes tool": notes#g4 serves clear-notes
$ shop work line i1 --into notes --group "A removed note is not removed again" 'If the person removes a note whose status is `removed`, then the notes service shall refuse the request.' --serves clear-notes
i1 "A command-line notes tool": notes#r5 If the person removes a note whose status is `removed`, then the notes service shall refuse the request.
i1 "A command-line notes tool": notes#g5 serves clear-notes
```

Each operation the item's model adds is one the person runs, so the item exposes each in the CLI adapter contract
(`--expose`): its tables are written from the domain model's operation, and `shop work ready` refuses an operation the
item neither exposes nor withholds.

<!-- docs: context docs/examples/notes-cli -->
```console
$ shop work line i1 --expose notes.add
i1 "A command-line notes tool": the operation table of notes.add
$ shop work line i1 --expose notes.list
i1 "A command-line notes tool": the operation table of notes.list
$ shop work line i1 --expose notes.remove
i1 "A command-line notes tool": the operation table of notes.remove
```

Then it rates the item and readies it: on a copy of `spec/` with the item applied, every line parses to one meaning,
no two lines clash, every operation of the model is requested by a line and its refusal stated by one, and each group
can be written as a scenario.

```console
$ shop work rate i1 --value high-value --urgency high-urgency --size small
i1 "A command-line notes tool" shaped
$ shop work ready i1
i1 "A command-line notes tool" ready
work ready: warning: precedence notes#r4: the If line notes#r5 takes precedence over it on its trigger
```

The warning refuses nothing: removing a note already `removed` is r5's case, and r4 holds for every other note. An If
line that left r4 no case at all would refuse the item.

The session doesn't ask you to approve the lines; it tells you the item is ready and what its lines say. Ask "what does
r2 say exactly?" and it reads the line back from its logical form ([the example](examples/notes-cli/README.md#what-a-line-means)
shows it).

**The files:** the item's groups and lines in `.shop/backlog/i1.md`, its rating, and its status `ready`.

## 7. The batch

A ready item is built only with your go-ahead: the item's own, or a mark on the product feature it moves forward
(`shop spec mark feature <feature>`). `shop work batch start` leaves out and names each ready item with neither.
**You type:**

> Go ahead with i1 and build it.

**The session does:** it gives the item its go-ahead, then starts the batch, which applies the item to `spec/` on the
batch's branch, and starts what drives it, as the driving instruction it prints says.

```console
$ shop work go-ahead i1
i1 "A command-line notes tool" has the go-ahead
$ shop work batch start
batch-1 building: t1 i1 "A command-line notes tool"
batch brief: .../.shop/worktrees/batch-1-driver/brief.md
driving instruction: graph-runner: run `... work batch run batch-1` in the background (Bash, run_in_background) and wait for the notice of its end, never polling it; its node runs' log: .../.shop/worktrees/batch-1-driver/node-runs.jsonl
```

The start's commit on the task's branch wrote `spec/capabilities/notes.md` with the five lines in its `unbuilt:` list,
`spec/modules/notes-cli.md` and `spec/vocabulary/notes-cli.md`, the module's row under `spec/index.md`'s `## Composition`,
and the scenarios, `features/notes.feature`, which nobody writes by hand:

<!-- docs: context docs/examples/notes-cli -->
```gherkin
# generated from spec/capabilities/notes.md by features generate; do not edit
Feature: Notes
  Narrator: the person

  @g1 @r1
  Scenario: A note added with a title and a tag is kept
    Given a tag t1
    When the person adds a note n1 with a title and the tag t1
    Then the note n1 is under the tag t1
    And the notes service keeps the note n1

  @g2 @r2
  Scenario: A note added without a title is refused
    When the person adds a note n1 without a title
    Then the notes service refuses this request
    And the notes service names the title

  @g3 @r3
  Scenario: Listing the notes returns every note
    Given a note n1
    And a note n2
    When the person lists the notes
    Then the notes service returns the note n1
    And the notes service returns the note n2

  @g4 @r4
  Scenario: Removing a note sets its status to removed
    Given a note n1
    When the person removes the note n1
    Then the notes service sets the status of the note n1 to `removed`

  @g5 @r5
  Scenario: A removed note is not removed again
    Given a note n1
    And the status of the note n1 is `removed`
    When the person removes the note n1
    Then the notes service refuses this request
```

The driver gives the task its worktree, and the task's agent builds the item there,
`.shop/worktrees/batch-1-t1`:

```console
$ shop work batch resume batch-1
batch-1 building: plan .shop/batches/1/plan.md
t1 i1 "A command-line notes tool": running in .shop/worktrees/batch-1-t1 on batch-1-i1: build notes#r1, notes#r2, notes#r3, notes#r4, notes#r5; then shop work batch done batch-1 t1, or shop work batch park batch-1 i1 --question <text>
```

A first batch makes what nothing has made yet. The agent writes the program, `notes.py`: one argparse subcommand an
operation, the notes kept in `notes.json` beside it, a refusal exiting 1 with its reason on stderr.
Its text, at `.shop/worktrees/batch-1-t1/notes.py`:

<!-- tutorial: file .shop/worktrees/batch-1-t1/notes.py -->
```python
#!/usr/bin/env python3
"""notes: the example's program, the CLI adapter of the notes service. Each command is a request of one operation
(spec/adapters/cli.toml): `notes add --title T --tag G`, `notes list`, `notes remove N`. The notes are kept in
notes.json beside it; a refusal exits 1 and names what is missing."""
import argparse
import json
import sys
from pathlib import Path


def load(root):
    path = Path(root) / "notes.json"
    return json.loads(path.read_text()) if path.is_file() else []


def save(root, notes):
    (Path(root) / "notes.json").write_text(json.dumps(notes, indent=1) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="notes")
    parser.add_argument("--root", default=".")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("--title")
    add.add_argument("--tag", action="append", default=[])
    sub.add_parser("list")
    sub.add_parser("remove").add_argument("note", type=int)
    args = parser.parse_args(argv)
    notes = load(args.root)
    if args.command == "add":
        if not args.title:
            print("notes add: a note needs --title", file=sys.stderr)
            return 1
        notes.append({"title": args.title, "tags": args.tag, "status": "kept"})
    elif args.command == "list":
        for n, note in enumerate(notes, 1):
            if note["status"] == "kept":
                print("%d %s %s" % (n, note["title"], " ".join("#" + t for t in note["tags"])))
        return 0
    else:
        if notes[args.note - 1]["status"] == "removed":
            print("notes remove: note %d is removed already" % args.note, file=sys.stderr)
            return 1
        notes[args.note - 1]["status"] = "removed"
    save(args.root, notes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

It writes the adapter contract, `spec/adapters/cli.toml`, which maps each operation of the model to the program's
command and options; `shop spec check` holds the two to each other both ways. Its text, at
`.shop/worktrees/batch-1-t1/spec/adapters/cli.toml`:

<!-- tutorial: file .shop/worktrees/batch-1-t1/spec/adapters/cli.toml -->
```toml
# The CLI adapter's contract of the notes service: each operation of the domain model with the command that requests
# it and the option or argument of each parameter, checked both ways against notes.py's argparse by `spec check`.
adapter = "cli"
json = "--json"

[programs]
notes = "notes.py"

[outcomes]
done = { exit = 0 }
returned = { exit = 0, content = "stdout" }
refused = { exit = 1, errors = "stderr" }
broken = { exit = 1, errors = "stderr" }

[cli-only]
options = ["--root", "--json"]

[operations."notes.add"]
command = "notes add"
[operations."notes.add".parameters]
title = { option = "--title", example = "Buy milk" }
tag = { option = "--tag", repeat = true }

[operations."notes.list"]
command = "notes list"

[operations."notes.remove"]
command = "notes remove"
[operations."notes.remove".parameters]
note = { positional = 1, example = "1" }
```

and has `shop spec annotate` write under each operation the lines that govern it:

```console
$ shop spec --root .shop/worktrees/batch-1-t1 annotate
annotated spec/adapters/cli.toml
```

It writes the step bindings, `tests/scenarios/test_notes.py`: one step definition a step text, a When running
`notes.py` with the command and options the contract names, a Then reading its exit, its output and the notes it kept.
Its text, at `.shop/worktrees/batch-1-t1/tests/scenarios/test_notes.py`:

<!-- tutorial: file .shop/worktrees/batch-1-t1/tests/scenarios/test_notes.py -->
```python
import json
import subprocess
import sys

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

scenarios("../../features/notes.feature")


@pytest.fixture
def world(tmp_path, request):
    return {"dir": tmp_path, "program": request.config.rootpath / "notes.py",
            "notes": [], "tags": {}, "removed": []}


def notes(world, *args):
    world["run"] = subprocess.run([sys.executable, world["program"], *args], cwd=world["dir"],
                                  capture_output=True, text=True)
    return world["run"]


def saved(world):
    path = world["dir"] / "notes.json"
    return json.loads(path.read_text()) if path.exists() else []


def kept(world):
    """The notes the Givens name, added before a request that reads them."""
    for n in world["notes"]:
        notes(world, "add", "--title", "Note " + n)
    for n in world["removed"]:
        notes(world, "remove", str(world["notes"].index(n) + 1))


@given(parsers.parse("a note {n}"))
def a_note(world, n):
    world["notes"].append(n)


@given(parsers.parse("the status of the note {n} is `removed`"))
def removed_already(world, n):
    world["removed"].append(n)


@given(parsers.parse("a tag {t}"))
def a_tag(world, t):
    world["tags"][t] = "tag-" + t


@when(parsers.parse("the person adds a note {n} with a title and the tag {t}"))
def add_with_tag(world, n, t):
    notes(world, "add", "--title", "Note " + n, "--tag", world["tags"][t])


@when(parsers.parse("the person adds a note {n} without a title"))
def add_without_title(world, n):
    notes(world, "add")


@when("the person lists the notes")
def list_notes(world):
    kept(world)
    notes(world, "list")


@when(parsers.parse("the person removes the note {n}"))
def remove(world, n):
    kept(world)
    notes(world, "remove", str(world["notes"].index(n) + 1))


@then(parsers.parse("the note {n} is under the tag {t}"))
def under_tag(world, n, t):
    assert saved(world)[-1]["tags"] == [world["tags"][t]]


@then(parsers.parse("the notes service keeps the note {n}"))
def keeps(world, n):
    assert world["run"].returncode == 0 and saved(world)[-1]["title"] == "Note " + n


@then("the notes service refuses this request")
def refuses(world):
    assert world["run"].returncode == 1


@then("the notes service names the title")
def names_title(world):
    assert "--title" in world["run"].stderr


@then(parsers.parse("the notes service returns the note {n}"))
def returns(world, n):
    assert world["run"].returncode == 0 and "Note " + n in world["run"].stdout


@then(parsers.parse("the notes service sets the status of the note {n} to `{value}`"))
def sets_status(world, n, value):
    assert saved(world)[world["notes"].index(n)]["status"] == value
```

With each scenario red first and then green, it takes the five ids out of the capability's `unbuilt:`. The capability
it leaves, with its `rests_on:` and its empty `## Dropped`, at `.shop/worktrees/batch-1-t1/spec/capabilities/notes.md`:

<!-- tutorial: file .shop/worktrees/batch-1-t1/spec/capabilities/notes.md -->
<!-- docs: context docs/examples/notes-cli -->
````markdown
---
id: capability/example.org/notes/notes-cli/notes
kind: capability
title: Notes
narrator: the person
group: service
module: notes-cli
specifies: service notes
language: codified-2
rests_on: []
retired: []
unbuilt: []
---

# Notes

## Purpose

Adding, listing and removing notes.

## Behaviour

### [g1] A note added with a title and a tag is kept
serves: keep-notes
- [r1] When the person adds a note with a title and a tag, the notes service shall keep the note under the tag.

### [g2] A note added without a title is refused
serves: keep-notes
- [r2] If the person adds a note without a title, then the notes service shall refuse the request and name the title.

### [g3] Listing the notes returns every note
serves: find-notes
- [r3] When the person lists the notes, the notes service shall return every note.

### [g4] Removing a note sets its status to removed
serves: clear-notes
- [r4] When the person removes a note, the notes service shall set the status of the note to `removed`.

### [g5] A removed note is not removed again
serves: clear-notes
- [r5] If the person removes a note whose status is `removed`, then the notes service shall refuse the request.

## Dropped
````

It gives the module's model file its title and a purpose of its own, in place of the heading `Notes cli` and the
capability's purpose that the start wrote there, at `.shop/worktrees/batch-1-t1/spec/modules/notes-cli.md`:

<!-- tutorial: file .shop/worktrees/batch-1-t1/spec/modules/notes-cli.md -->
````markdown
---
id: module/example.org/notes/notes-cli/notes-cli
kind: module
imports: []
---

# notes

## Purpose

The notes the person keeps, the tags they are filed under, and the notes service that answers the person's requests.

```model
object note
  attributes: title (text); status: kept | removed
  lifecycle status: kept → removed
  relations: under → tag (many)

object tag

service notes
  operation add(title, tag)  outcomes: done → the note | refused: no title
  operation list()  outcomes: returned → every note
  operation remove(note)  outcomes: done

actor the person kind of agent
```
````

and the context's capability moves, of which there are none, at `.shop/worktrees/batch-1-t1/spec/moves.json`:

<!-- tutorial: file .shop/worktrees/batch-1-t1/spec/moves.json -->
```json
{}
```

It commits, citing the item, and the driver marks the task done once the whole suite passes in the worktree:

```console
$ git -C .shop/worktrees/batch-1-t1 add -A
$ git -C .shop/worktrees/batch-1-t1 commit -q -m "The notes tool: notes.py, its CLI contract and its scenarios' steps" --trailer "Item: i1"
$ shop work batch done batch-1 t1
batch-1 t1 i1 "A command-line notes tool": done
```

Then it opens the pull request, writes the reviewer's brief and has one fresh `pr-reviewer` read it:

```console
$ shop work batch review batch-1
next: shop work batch brief batch-1, the pr-reviewer on it, then shop work batch reviewed batch-1
https://github.com/.../pull/1
$ shop work batch brief batch-1
.shop/worktrees/batch-1-review-1/brief.md
```

The reviewer's reply is saved as the findings file, `.shop/worktrees/batch-1-review-1/findings.md`:

<!-- tutorial: file .shop/worktrees/batch-1-review-1/findings.md -->
```markdown
## Verdict

The batch builds i1: the notes tool, its CLI contract and the steps of its five scenarios, which pass. No finding holds the merge.

## Findings
```

```console
$ shop work batch reviewed batch-1
batch-1 review 1: 0 findings -> awaiting-merge; the pull request https://github.com/.../pull/1 is ready for the person's merge
```

**The files:** on the batch's branch, `notes.py`, `spec/adapters/cli.toml`, `tests/scenarios/test_notes.py`, the
capability, the model, the vocabulary and `features/notes.feature`; under `.shop/batches/1/`, the batch's plan and its
review. The driver stops here: it never merges.

## 8. The merge

**You do:** read the pull request on GitHub (the lines, the feature, the code) and merge it. This step is always yours.

<!-- tutorial: merge batch-1 -->

**You type:**

> The pull request is merged.

**The session does:** it pulls the merged `main`, without which `shop work batch merged` refuses, and records the merge:
the item is delivered, the batch's worktrees and branches are cleaned up, and the batch's summary is printed.

```console
$ git pull -q origin main
$ shop work batch merged batch-1
batch-1 merged
batch summary of batch-1
...
```

**The files:** `main` holds the batch's work; `.shop/backlog/i1.md` is `delivered`.

## 9. The plays

**The session does:** the product's actor, the writer, is the person this context's model now declares, so the
session maps one to the other, and runs the check on the merged spec:

```console
$ shop spec plays "the writer" --in bounded-context/example.org/notes/notes-cli --as "the person"
mapped the product actor the writer to the person in the bounded context bounded-context/example.org/notes/notes-cli
$ shop spec check
0 violations, 0 warnings, 0 unresolved references, 0 file problems
```

No warning is left: every job is served, the writer is played, and every capability serves a job. Ask "what does
clearing notes rest on?" and the session replies with the job's **trace**, every requirement that does it, the job it
needs bringing its own:

<!-- docs: context docs/examples/notes-cli -->
```console
$ shop spec trace clear-notes
the trace of the job clear-notes:
  notes#r4 (served by notes#g4): When the person removes a note, the notes service shall set the status of the note to `removed`.
  notes#r5 (served by notes#g5): If the person removes a note whose status is `removed`, then the notes service shall refuse the request.
  notes#r1 (needed job keep-notes: served by notes#g1): When the person adds a note with a title and a tag, the notes service shall keep the note under the tag.
  notes#r2 (needed job keep-notes: served by notes#g2): If the person adds a note without a title, then the notes service shall refuse the request and name the title.
```

**The files:** the context's actor mapping in `.shop/product/product.toml`.

## 10. A driven port

**You type:**

> Keep the notes behind a port of their own, note storage, so the file they're kept in can be swapped for another
> store later.

**The session does:** it refines and shapes a second item and opens on it a capability of a new kind of module: a
**driven port**, `note-storage`, what the notes service asks of whatever stores the notes, made a port by `--port`. Its model is the
note storage service with two operations, store a note and fetch the notes, each with its outcome, and its words:

```console
$ shop work idea "The notes kept by a note storage port"
i2 "The notes kept by a note storage port" idea
$ shop work refine i2 --note "the person said the notes are kept behind a port of their own, so the store can be swapped"
i2 "The notes kept by a note storage port" refined
$ shop work shape i2 --note "the notes service stores and fetches the notes through a driven port, note storage, so the store can be swapped"
i2 "The notes kept by a note storage port" shaped
$ shop work line i2 --capability note-storage --narrator "the notes service" --module note-storage --port "Storing and fetching the notes the notes service keeps."
i2 "The notes kept by a note storage port": a new capability note-storage
$ shop work line i2 --into note-storage --model "service note-storage
  operation store(note)  outcomes: done
  operation fetch()  outcomes: returned → every note"
i2 "The notes kept by a note storage port": model lines of note-storage
$ shop work line i2 --into note-storage --term="- **the note storage service** (proper noun) → service note-storage. What keeps the notes for the notes service." --term="- **store** (verb, action) → operation note-storage.store. Forms: stores, stored. Frame: <actor> stores <note>." --term="- **fetch** (verb, action) → operation note-storage.fetch. Forms: fetches, fetched. Frame: <actor> fetches the notes."
i2 "The notes kept by a note storage port": 3 vocabulary entries of note-storage:
...
```

Then the core lines that request the port. A requirement is never edited in place: the lines of adding and listing a
note get new ids that **retire** the old ones (`--retires`), their responses now requests of the note storage service,
and removing a kept note gets a line of its own that stores it. Each outcome of the port's operations is handled by a
core line on the service's reply (*completes the request to store*, *returns the request to fetch*): `shop work ready`
fails an outcome of a driven port that no core line handles. Each new group is dedicated to its job:

<!-- docs: context docs/examples/notes-cli -->
```console
$ shop work line i2 --into notes --retires notes#r1 --group "A note added with a title and a tag is stored" "When the person adds a note with a title and a tag, the notes service shall store the note under the tag."
i2 "The notes kept by a note storage port": notes#r6 When the person adds a note with a title and a tag, the notes service shall store the note under the tag.
i2 "The notes kept by a note storage port": notes#r6 retires notes#r1
$ shop work line i2 --into notes --retires notes#r3 --group "Listing the notes fetches them" "When the person lists the notes, the notes service shall fetch the notes."
i2 "The notes kept by a note storage port": notes#r7 When the person lists the notes, the notes service shall fetch the notes.
i2 "The notes kept by a note storage port": notes#r7 retires notes#r3
$ shop work line i2 --into notes --group "Removing a kept note stores it" 'When the person removes a note whose status is `kept`, the notes service shall store the note.'
i2 "The notes kept by a note storage port": notes#r8 When the person removes a note whose status is `kept`, the notes service shall store the note.
$ shop work line i2 --into notes --group "A stored note is kept" "When the note storage service completes the request to store a note, the notes service shall keep the note."
i2 "The notes kept by a note storage port": notes#r9 When the note storage service completes the request to store a note, the notes service shall keep the note.
$ shop work line i2 --into notes --group "The fetched notes are returned" "When the note storage service returns the request to fetch the notes, the notes service shall return every note."
i2 "The notes kept by a note storage port": notes#r10 When the note storage service returns the request to fetch the notes, the notes service shall return every note.
$ shop work line i2 --serves notes#g6 keep-notes
i2 "The notes kept by a note storage port": notes#g6 serves keep-notes
$ shop work line i2 --serves notes#g7 find-notes
i2 "The notes kept by a note storage port": notes#g7 serves find-notes
$ shop work line i2 --serves notes#g8 clear-notes
i2 "The notes kept by a note storage port": notes#g8 serves clear-notes
$ shop work line i2 --serves notes#g9 keep-notes
i2 "The notes kept by a note storage port": notes#g9 serves keep-notes
$ shop work line i2 --serves notes#g10 find-notes
i2 "The notes kept by a note storage port": notes#g10 serves find-notes
```

And the port's own lines, what the note storage service does when the notes service asks, each naming the core lines
that rely on it (`--relied-on-by`): a port line no core line relies on is refused too. The port's operations are the
notes service's to call, not the person's, so no command of the program runs them: the item withholds each from the
CLI adapter contract (`--withhold`), and `shop work ready` refuses an operation the item neither exposes nor withholds.

<!-- docs: context docs/examples/notes-cli -->
```console
$ shop work line i2 --into note-storage --group "Storing a note keeps it" "When the notes service stores a note, the note storage service shall keep the note." --relied-on-by notes#r6,notes#r8
i2 "The notes kept by a note storage port": note-storage#r1 When the notes service stores a note, the note storage service shall keep the note.
i2 "The notes kept by a note storage port": note-storage#r1 relied on by notes#r6, notes#r8
$ shop work line i2 --into note-storage --group "Fetching the notes returns every note" "When the notes service fetches the notes, the note storage service shall return every note." --relied-on-by notes#r7
i2 "The notes kept by a note storage port": note-storage#r2 When the notes service fetches the notes, the note storage service shall return every note.
i2 "The notes kept by a note storage port": note-storage#r2 relied on by notes#r7
$ shop work line i2 --withhold note-storage.store
i2 "The notes kept by a note storage port": the operation note-storage.store withheld
$ shop work line i2 --withhold note-storage.fetch
i2 "The notes kept by a note storage port": the operation note-storage.fetch withheld
$ shop work rate i2 --value medium-value --urgency low-urgency --size small
i2 "The notes kept by a note storage port" shaped
$ shop work ready i2
i2 "The notes kept by a note storage port" ready
work ready: warning: precedence notes#r8: the If line notes#r5 takes precedence over it on its trigger
```

**The files:** `.shop/backlog/i2.md`, the item: the port capability's block, its model lines and words, the notes
lines with the two ids they retire, and the port lines.

## 11. The port's batch

**The session does:** once you give i2 the go-ahead, it starts the second batch. The start's commit writes the port's module, `spec/modules/note-storage.md`
(of kind `port`), its words and its capability, the port's row in `## Composition`, the retired ids in the notes
capability's `retired:`, the CLI contract's `requirements` kept to the new ids, and both feature files.

```console
$ shop work go-ahead i2
i2 "The notes kept by a note storage port" has the go-ahead
$ shop work batch start
batch-2 building: t1 i2 "The notes kept by a note storage port"
batch brief: .../.shop/worktrees/batch-2-driver/brief.md
driving instruction: graph-runner: run `... work batch run batch-2` in the background (Bash, run_in_background) and wait for the notice of its end, never polling it; its node runs' log: .../.shop/worktrees/batch-2-driver/node-runs.jsonl
$ shop work batch resume batch-2
batch-2 building: plan .shop/batches/2/plan.md
t1 i2 "The notes kept by a note storage port": running in .shop/worktrees/batch-2-t1 on batch-2-i2: build note-storage#r1, note-storage#r2, notes#r6, notes#r7, notes#r8, notes#r9, notes#r10; then shop work batch done batch-2 t1, or shop work batch park batch-2 i2 --question <text>
```

The port's scenarios, `features/note-storage.feature`, narrated by the notes service:

<!-- docs: context docs/examples/notes-cli -->
```gherkin
# generated from spec/capabilities/note-storage.md by features generate; do not edit
Feature: Note storage
  Narrator: the notes service

  @g1 @r1
  Scenario: Storing a note keeps it
    Given a note n1
    When the notes service stores the note n1
    Then the note storage service keeps the note n1

  @g2 @r2
  Scenario: Fetching the notes returns every note
    Given a note n1
    And a note n2
    When the notes service fetches the notes
    Then the note storage service returns the note n1
    And the note storage service returns the note n2
```

The agent splits the program in two. The store, `store.py`, is what answers the port: it keeps each note at its
number in `notes.json`, written whole to a new file and renamed over the old one, and fetches them all. Its text, at `.shop/worktrees/batch-2-t1/store.py`:

<!-- tutorial: file .shop/worktrees/batch-2-t1/store.py -->
```python
"""store: the note storage port's file store (spec/modules/note-storage.md). `store` keeps a note at its number in
notes.json, in the folder it is given, written whole to notes.json.new and renamed over notes.json, so a reader never
sees half a file; `fetch` returns every note kept there, none when there is no notes.json. notes.py asks nothing else
of it."""
import json
import os
from pathlib import Path


def fetch(root):
    try:
        return json.loads((Path(root) / "notes.json").read_text())
    except FileNotFoundError:
        return []


def store(root, number, note):
    notes = fetch(root)
    notes[number - 1:number] = [note]
    new = Path(root) / "notes.json.new"
    new.write_text(json.dumps(notes, indent=1) + "\n")
    os.replace(new, Path(root) / "notes.json")
```

`notes.py`, the core and still the program `cli.toml` names, asks the store and nothing else for the notes. Its text,
at `.shop/worktrees/batch-2-t1/notes.py`:

<!-- tutorial: file .shop/worktrees/batch-2-t1/notes.py -->
```python
#!/usr/bin/env python3
"""notes: the example's program, the CLI adapter of the notes service. Each command is a request of one operation
(spec/adapters/cli.toml): `notes add --title T --tag G`, `notes list`, `notes remove N`. The notes are stored and
fetched through the note storage port, store.py beside it; a refusal exits 1 and names what is missing."""
import argparse
import sys

import store


def main(argv=None):
    parser = argparse.ArgumentParser(prog="notes")
    parser.add_argument("--root", default=".")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("--title")
    add.add_argument("--tag", action="append", default=[])
    sub.add_parser("list")
    sub.add_parser("remove").add_argument("note", type=int)
    args = parser.parse_args(argv)
    notes = store.fetch(args.root)
    if args.command == "add":
        if not args.title:
            print("notes add: a note needs --title", file=sys.stderr)
            return 1
        store.store(args.root, len(notes) + 1, {"title": args.title, "tags": args.tag, "status": "kept"})
    elif args.command == "list":
        for n, note in enumerate(notes, 1):
            if note["status"] == "kept":
                print("%d %s %s" % (n, note["title"], " ".join("#" + t for t in note["tags"])))
    else:
        note = notes[args.note - 1]
        if note["status"] == "removed":
            print("notes remove: note %d is removed already" % args.note, file=sys.stderr)
            return 1
        note["status"] = "removed"
        store.store(args.root, args.note, note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

The steps of the notes scenarios now run the program in the test's own process, so a Then can see what it asked of
the port: each request of `store` and `fetch` is recorded on its way to the store. Their text, at
`.shop/worktrees/batch-2-t1/tests/scenarios/test_notes.py`:

<!-- tutorial: file .shop/worktrees/batch-2-t1/tests/scenarios/test_notes.py -->
```python
import contextlib
import io

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

scenarios("../../features/notes.feature")


@pytest.fixture
def world(tmp_path, request, monkeypatch):
    """The program run in this process, each request of the note storage port it makes recorded in `asked`."""
    monkeypatch.syspath_prepend(str(request.config.rootpath))
    import notes as program
    import store
    world = {"dir": tmp_path, "program": program, "store": store, "asked": [],
             "notes": [], "tags": {}, "removed": []}
    for name in ("store", "fetch"):
        monkeypatch.setattr(store, name, recorded(world, name, getattr(store, name)))
    return world


def recorded(world, name, operation):
    def asked(root, *args):
        world["asked"].append((name, *args))
        return operation(root, *args)
    return asked


def notes(world, *args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = world["program"].main(["--root", str(world["dir"]), *args])
    world["run"] = {"code": code, "stdout": out.getvalue(), "stderr": err.getvalue()}
    return world["run"]


def saved(world):
    return world["store"].fetch(world["dir"])


def kept(world):
    """The notes the Givens name, added before a request that reads them; what the When asks of the port is
    recorded from here on."""
    for n in world["notes"]:
        notes(world, "add", "--title", "Note " + n)
    for n in world["removed"]:
        notes(world, "remove", str(world["notes"].index(n) + 1))
    world["asked"].clear()


@given(parsers.parse("a note {n}"))
def a_note(world, n):
    world["notes"].append(n)


@given(parsers.parse("the status of the note {n} is `{value}`"))
def status_already(world, n, value):
    if value == "removed":
        world["removed"].append(n)


@given(parsers.parse("a tag {t}"))
def a_tag(world, t):
    world["tags"][t] = "tag-" + t


@given(parsers.parse("the notes service stores the note {n}"))
def storing(world, n):
    """The request the reply of the When is to: the note's add, which the When makes."""
    assert n in world["notes"]


@given("the notes service fetches the notes")
def fetching(world):
    """The request the reply of the When is to: the list, which the When makes."""


@when(parsers.parse("the person adds a note {n} with a title and the tag {t}"))
def add_with_tag(world, n, t):
    notes(world, "add", "--title", "Note " + n, "--tag", world["tags"][t])


@when(parsers.parse("the person adds a note {n} without a title"))
def add_without_title(world, n):
    notes(world, "add")


@when("the person lists the notes")
def list_notes(world):
    kept(world)
    notes(world, "list")


@when(parsers.parse("the person removes the note {n}"))
def remove(world, n):
    kept(world)
    notes(world, "remove", str(world["notes"].index(n) + 1))


@when(parsers.parse("the note storage service completes the request to store the note {n}"))
def stored(world, n):
    kept(world)


@when("the note storage service returns the request to fetch the notes")
def fetched(world):
    kept(world)
    notes(world, "list")


@then(parsers.parse("the note {n} is under the tag {t}"))
def under_tag(world, n, t):
    assert saved(world)[-1]["tags"] == [world["tags"][t]]


@then(parsers.parse("the notes service stores the note {n}"))
def stores(world, n):
    assert world["run"]["code"] == 0
    asked = [a for a in world["asked"] if a[0] == "store"]
    assert asked and asked[-1][2]["title"] == "Note " + n


@then("the notes service fetches the notes")
def fetches(world):
    assert world["run"]["code"] == 0 and ("fetch",) in world["asked"]


@then(parsers.parse("the notes service keeps the note {n}"))
def keeps(world, n):
    notes(world, "list")
    assert world["run"]["code"] == 0 and "Note " + n in world["run"]["stdout"]


@then("the notes service refuses this request")
def refuses(world):
    assert world["run"]["code"] == 1


@then("the notes service names the title")
def names_title(world):
    assert "--title" in world["run"]["stderr"]


@then(parsers.parse("the notes service returns the note {n}"))
def returns(world, n):
    assert world["run"]["code"] == 0 and "Note " + n in world["run"]["stdout"]


@then(parsers.parse("the notes service sets the status of the note {n} to `{value}`"))
def sets_status(world, n, value):
    assert saved(world)[world["notes"].index(n)]["status"] == value
```

The port's steps call the store alone, as any store that answers the port would be called. Their text, at
`.shop/worktrees/batch-2-t1/tests/scenarios/test_note_storage.py`:

<!-- tutorial: file .shop/worktrees/batch-2-t1/tests/scenarios/test_note_storage.py -->
```python
import pytest
from pytest_bdd import given, parsers, scenarios, then, when

scenarios("../../features/note-storage.feature")


@pytest.fixture
def world(tmp_path, request, monkeypatch):
    monkeypatch.syspath_prepend(str(request.config.rootpath))
    import store
    return {"dir": tmp_path, "store": store, "notes": {}}


@given(parsers.parse("a note {n}"))
def a_note(world, n):
    world["notes"][n] = {"title": "Note " + n, "tags": [], "status": "kept"}


@when(parsers.parse("the notes service stores the note {n}"))
def stores(world, n):
    world["store"].store(world["dir"], list(world["notes"]).index(n) + 1, world["notes"][n])


@when("the notes service fetches the notes")
def fetches(world):
    for k, note in enumerate(world["notes"].values(), 1):
        world["store"].store(world["dir"], k, note)
    world["fetched"] = world["store"].fetch(world["dir"])


@then(parsers.parse("the note storage service keeps the note {n}"))
def keeps(world, n):
    assert world["notes"][n] in world["store"].fetch(world["dir"])


@then(parsers.parse("the note storage service returns the note {n}"))
def returns(world, n):
    assert world["notes"][n] in world["fetched"]
```

With each scenario red first and then green, it takes the ids out of both capabilities' `unbuilt:`. The notes
capability it leaves, the retired groups gone from `## Behaviour` and their ids in `retired:`, at
`.shop/worktrees/batch-2-t1/spec/capabilities/notes.md`:

<!-- tutorial: file .shop/worktrees/batch-2-t1/spec/capabilities/notes.md -->
<!-- docs: context docs/examples/notes-cli -->
````markdown
---
id: capability/example.org/notes/notes-cli/notes
kind: capability
title: Notes
narrator: the person
group: service
module: notes-cli
specifies: service notes
language: codified-2
rests_on: []
retired: [g1, r1, g3, r3]
unbuilt: []
---

# Notes

## Purpose

Adding, listing and removing notes.

## Behaviour

### [g2] A note added without a title is refused
serves: keep-notes
- [r2] If the person adds a note without a title, then the notes service shall refuse the request and name the title.

### [g4] Removing a note sets its status to removed
serves: clear-notes
- [r4] When the person removes a note, the notes service shall set the status of the note to `removed`.

### [g5] A removed note is not removed again
serves: clear-notes
- [r5] If the person removes a note whose status is `removed`, then the notes service shall refuse the request.

### [g6] A note added with a title and a tag is stored
serves: keep-notes
- [r6] When the person adds a note with a title and a tag, the notes service shall store the note under the tag.

### [g7] Listing the notes fetches them
serves: find-notes
- [r7] When the person lists the notes, the notes service shall fetch the notes.

### [g8] Removing a kept note stores it
serves: clear-notes
- [r8] When the person removes a note whose status is `kept`, the notes service shall store the note.

### [g9] A stored note is kept
serves: keep-notes
- [r9] When the note storage service completes the request to store a note, the notes service shall keep the note.

### [g10] The fetched notes are returned
serves: find-notes
- [r10] When the note storage service returns the request to fetch the notes, the notes service shall return every note.

## Dropped
````

and the port's, at `.shop/worktrees/batch-2-t1/spec/capabilities/note-storage.md`:

<!-- tutorial: file .shop/worktrees/batch-2-t1/spec/capabilities/note-storage.md -->
<!-- docs: context docs/examples/notes-cli -->
````markdown
---
id: capability/example.org/notes/notes-cli/note-storage
kind: capability
title: Note storage
narrator: the notes service
group: service
module: note-storage
specifies: service note-storage
language: codified-2
retired: []
unbuilt: []
---

# Note storage

## Purpose

Storing and fetching the notes the notes service keeps.

## Behaviour

### [g1] Storing a note keeps it
- [r1] When the notes service stores a note, the note storage service shall keep the note.
Relied on by: notes#r6, notes#r8

### [g2] Fetching the notes returns every note
- [r2] When the notes service fetches the notes, the note storage service shall return every note.
Relied on by: notes#r7
````

It commits, the driver marks the task done, and the review goes as the first batch's did:

```console
$ git -C .shop/worktrees/batch-2-t1 add -A
$ git -C .shop/worktrees/batch-2-t1 commit -q -m "The note storage port: store.py, notes.py through it and the steps of both features" --trailer "Item: i2"
$ shop work batch done batch-2 t1
batch-2 t1 i2 "The notes kept by a note storage port": done
$ shop work batch review batch-2
next: shop work batch brief batch-2, the pr-reviewer on it, then shop work batch reviewed batch-2
https://github.com/.../pull/2
$ shop work batch brief batch-2
.shop/worktrees/batch-2-review-1/brief.md
```

The reviewer's reply, at `.shop/worktrees/batch-2-review-1/findings.md`:

<!-- tutorial: file .shop/worktrees/batch-2-review-1/findings.md -->
```markdown
## Verdict

The batch builds i2: the note storage port, the store that answers it and the steps of both features, which pass. No finding holds the merge.

## Findings
```

```console
$ shop work batch reviewed batch-2
batch-2 review 1: 0 findings -> awaiting-merge; the pull request https://github.com/.../pull/2 is ready for the person's merge
```

**The files:** on the batch's branch, `store.py`, `notes.py`, the two step files, the port's module, words and
capability, the notes capability and both feature files.

## 12. The port's merge

**You do:** read the pull request and merge it.

<!-- tutorial: merge batch-2 -->

**You type:**

> The pull request is merged.

**The session does:** it records the merge as before, and checks the merged spec. The port has its part in a job's
trace now: the core lines that request it and the port line that governs what they request.

```console
$ git pull -q origin main
$ shop work batch merged batch-2
batch-2 merged
batch summary of batch-2
...
$ shop spec check
0 violations, 0 warnings, 0 unresolved references, 0 file problems
```

<!-- docs: context docs/examples/notes-cli -->
```console
$ shop spec trace clear-notes
the trace of the job clear-notes:
  coordination: port request
  notes#r4 (served by notes#g4): When the person removes a note, the notes service shall set the status of the note to `removed`.
  notes#r5 (served by notes#g5): If the person removes a note whose status is `removed`, then the notes service shall refuse the request.
  notes#r8 (served by notes#g8): When the person removes a note whose status is `kept`, the notes service shall store the note.
  note-storage#r1 (governs the operation notes#r8 uses): When the notes service stores a note, the note storage service shall keep the note.
  notes#r2 (needed job keep-notes: served by notes#g2): If the person adds a note without a title, then the notes service shall refuse the request and name the title.
  notes#r6 (needed job keep-notes: served by notes#g6): When the person adds a note with a title and a tag, the notes service shall store the note under the tag.
  notes#r9 (needed job keep-notes: served by notes#g9): When the note storage service completes the request to store a note, the notes service shall keep the note.
```

**The files:** `main` holds the port and its store; `.shop/backlog/i2.md` is `delivered`.

## 13. The file store's adapter spec

**You type:**

> Describe the file store as an adapter spec: it keeps the notes with the machine's file system, so say what it asks
> of the file system, as far as it uses it.

**The session does:** the port says what the notes service needs; how `store.py` meets it is an **adapter**'s
business, kept in an **adapter spec**: a context of its own, nested in the context's folder at `adapters/<name>/`,
with its own `spec/` and features, the port lines it realises, its providers and its own decisions. The file store
reaches the file system, and every system an adapter reaches is a **provider**. The file system is no context of this
product's: it is a **third-party provider**, a bounded context of the domain map that no shop keeps, addressing a
generic subdomain:

```console
$ shop spec subdomain file-storage --type generic
declared the subdomain file-storage
$ shop spec context bounded-context/example.org/notes/file-system --addresses file-storage
declared the bounded context bounded-context/example.org/notes/file-system, a third-party provider
```

The adapter spec holds the provider's **contract**, the provider's operations and lines in its own words, at
`adapters/file-store/provider/<the provider's id after bounded-context/>/<version>/contract.toml`, where `shop spec obtain` keeps a
contract a shop publishes. No shop publishes the file system's, so the session writes it, from the file store's side
only: the two operations it uses, writing a file whole and reading one, and what it relies on of each. The file system
implements a published standard, POSIX.1-2017, which is the kept contract: the contract cites it and the clauses it
relies on, and is not run against the file system. Its text, at
`adapters/file-store/provider/example.org/notes/file-system/2017/contract.toml`:

<!-- tutorial: file adapters/file-store/provider/example.org/notes/file-system/2017/contract.toml -->
```toml
# The file system as the file store uses it, written from the file store's side and no further (decision 0187): the
# two operations it asks for and the outcomes it relies on, never the whole interface. The file system implements a
# published standard, POSIX.1-2017 (IEEE Std 1003.1-2017), which is the kept contract; this file cites it, the
# clauses relied on are those of its System Interfaces volume named in each term, and it is not run against the file
# system.
context = "bounded-context/example.org/notes/file-system"
version = "2017"
requirements = [
  "files#r1: When a client writes a file, the file system shall replace the file whole.",
  "files#r2: When a client reads a file, the file system shall return the content of the file.",
  "files#r3: If a client reads a file that the file system does not hold, then the file system shall refuse the request.",
]
terms = [
  "file (noun): A named sequence of bytes the file system holds at a path. POSIX.1-2017, Base Definitions, 3.164 File.",
  "the file system (proper noun): What holds the files of the machine the notes service runs on, as POSIX.1-2017 specifies it.",
  "content (attribute of file): The bytes a file holds.",
  "write (verb, action): Replace a file whole: a new file written with POSIX.1-2017's write() and renamed over the old one with rename(), so that a reader sees the old file or the new one, never part of each. Forms: writes, written. Frame: <actor> writes <file>.",
  "read (verb, action): Read a file's content with POSIX.1-2017's open() and read(); open() fails with ENOENT when no file is held at the path. Forms: reads, read. Frame: <actor> reads <file>.",
]

[objects."file"]
module = "files"
attributes = [
  "path (text)",
  "content (text)",
]

[operations."file-system.write"]
parameters = [
  "file (object: file)",
]
outcomes = [
  "done",
]
requirements = [
  "files#r1: When a client writes a file, the file system shall replace the file whole.",
]

[operations."file-system.read"]
parameters = [
  "file (object: file)",
]
outcomes = [
  "returned → the content of the file",
  "refused",
]
reasons = [
  "no such file",
]
requirements = [
  "files#r2: When a client reads a file, the file system shall return the content of the file.",
  "files#r3: If a client reads a file that the file system does not hold, then the file system shall refuse the request.",
]
```

No command writes an adapter spec yet, so the session writes its files by hand. Its index is of kind `adapter`, its id
the context's followed by `/adapter/file-store`; it names the port lines it realises, its provider at the contract's
version, and under `uses:` the provider operations each port operation uses: storing a note reads the file and writes
it, fetching the notes reads it. Its text, at `adapters/file-store/spec/index.md`:

<!-- tutorial: file adapters/file-store/spec/index.md -->
```markdown
---
id: bounded-context/example.org/notes/notes-cli/adapter/file-store
kind: adapter
title: the file store
language: codified-2
imports: [request]
realises: [note-storage#r1, note-storage#r2]
providers: [bounded-context/example.org/notes/file-system@2017]
uses:
  - note-storage.store → file-system.read
  - note-storage.store → file-system.write
  - note-storage.fetch → file-system.read
---

# the file store

## Purpose

The adapter that answers the notes service's note storage port with the machine's file system: every note kept in
one file, `notes.json`, read whole and written whole.
```

Its lines say how the file store meets each port line with the file system's operations, in the port's words and the
file system's together. They are parsed in the adapter spec's own model, which restates the port the file store
answers, `adapters/file-store/spec/modules/note-storage.md`:

<!-- tutorial: file adapters/file-store/spec/modules/note-storage.md -->
<!-- docs: context docs/examples/notes-cli/adapters/file-store -->
````markdown
---
id: module/example.org/notes/notes-cli/adapter/file-store/note-storage
kind: module
imports: [file-system]
---

# Note storage

## Purpose

The notes service's note storage port, as the file store reads it from its parent's spec: the operations it answers.

```model
object note

service notes

service note-storage
  operation store(note)  outcomes: done
  operation fetch()  outcomes: returned → every note
```
````

and the file system as the contract describes it, a port of the adapter's own, `adapters/file-store/spec/modules/file-system.md`:

<!-- tutorial: file adapters/file-store/spec/modules/file-system.md -->
<!-- docs: context docs/examples/notes-cli/adapters/file-store -->
````markdown
---
id: module/example.org/notes/notes-cli/adapter/file-store/file-system
kind: port
imports: []
---

# The file system

## Purpose

The file system as the file store asks it, restated from its contract.

```model
object file
  attributes: content (text)

service file-system
  operation write(file)  outcomes: done
  operation read(file)  outcomes: returned → the content of the file | refused
```
````

with the words of each, `adapters/file-store/spec/vocabulary/note-storage.md`:

<!-- tutorial: file adapters/file-store/spec/vocabulary/note-storage.md -->
<!-- docs: context docs/examples/notes-cli/adapters/file-store -->
```markdown
---
id: vocabulary/example.org/notes/notes-cli/adapter/file-store/note-storage
kind: vocabulary
module: note-storage
---

# The words of note-storage

## Terms

- **the notes service** (proper noun) → service notes. What asks the note storage service to store and fetch the notes.
- **the note storage service** (proper noun) → service note-storage. What keeps the notes for the notes service.
- **note** (noun) → object note. One short text the person keeps, with a title.
- **store** (verb, action) → operation note-storage.store. Forms: stores, stored. Frame: <actor> stores <note>.
- **fetch** (verb, action) → operation note-storage.fetch. Forms: fetches, fetched. Frame: <actor> fetches the notes.
```

and `adapters/file-store/spec/vocabulary/file-system.md`:

<!-- tutorial: file adapters/file-store/spec/vocabulary/file-system.md -->
<!-- docs: context docs/examples/notes-cli/adapters/file-store -->
```markdown
---
id: vocabulary/example.org/notes/notes-cli/adapter/file-store/file-system
kind: vocabulary
module: file-system
---

# The words of file-system

## Terms

- **the file system** (proper noun) → service file-system. What holds the files of the machine the notes service runs on.
- **file** (noun) → object file. A named sequence of bytes the file system holds at a path.
- **content** (attribute) → attribute file.content. The bytes a file holds.
- **write** (verb, action) → operation file-system.write. Forms: writes, written. Frame: <actor> writes <file>.
- **read** (verb, action) → operation file-system.read. Forms: reads, read. Frame: <actor> reads <file>.
```

The realisation lines, one group for each operation of the port and one for each outcome of the file system's that the
file store handles, at `adapters/file-store/spec/capabilities/file-store.md`:

<!-- tutorial: file adapters/file-store/spec/capabilities/file-store.md -->
<!-- docs: context docs/examples/notes-cli/adapters/file-store -->
````markdown
---
id: capability/example.org/notes/notes-cli/adapter/file-store/file-store
kind: capability
title: The file store
narrator: the notes service
group: service
module: note-storage
specifies: service note-storage
language: codified-2
retired: []
unbuilt: []
---

# The file store

## Purpose

How the file store answers each operation of the note storage port with the file system's: every note kept in one
file, read whole and written whole.

## Behaviour

### [g1] Storing a note reads the file and writes it whole
- [r1] When the notes service stores a note, the note storage service shall read a file and write the file.

### [g2] A file written keeps every note
- [r2] When the file system completes the request to write a file, the note storage service shall keep every note.

### [g3] Fetching the notes reads the file
- [r3] When the notes service fetches the notes, the note storage service shall read a file.

### [g4] A file read returns every note
- [r4] When the file system returns the request to read a file, the note storage service shall return every note.

### [g5] A file the file system does not hold is no note
- [r5] If the file system refuses the request to read a file, then the note storage service shall return no note.
````

And its one decision, why the notes are kept in one file replaced whole, in its `adr/`, at
`adapters/file-store/adr/0001-every-note-is-kept-in-one-file-replaced-whole.md`:

<!-- tutorial: file adapters/file-store/adr/0001-every-note-is-kept-in-one-file-replaced-whole.md -->
```markdown
# 0001. Every note is kept in one file, replaced whole

Status: accepted. Scope: this adapter only.

## Context

The note storage port asks for two operations, storing a note and fetching every note. The file store answers them
with the machine's file system, a third-party provider whose contract the adapter spec holds at
`provider/example.org/notes/file-system/2017/contract.toml`, written from the file store's side: the two operations it
uses, writing a file whole and reading a file, and the outcomes it relies on. The file system implements POSIX.1-2017
(IEEE Std 1003.1-2017), so the contract cites the standard and its System Interfaces clauses (`open()`, `read()`,
`write()`, `rename()`) instead of restating them.

## Decision

Every note is kept in one file, `notes.json`, in the folder the program is given. Storing a note reads the file,
puts the note at its number and writes the file whole: a new file, `notes.json.new`, written and renamed over
`notes.json` with `rename()`, which POSIX.1-2017 makes atomic, so a reader sees the old notes or the new ones, never
part of each. Fetching the notes reads the file; a read the file system refuses because no file is held at the path
(`open()` failing with `ENOENT`) is no note. The contract is described and not run against the file system: the
standard is the kept contract, and no file system has surprised the file store yet.

## Alternatives

- One file per note: listing a directory as well as reading and writing, and a half-written note still possible.
- `notes.json` written in place: a reader, or a store that stops half-way, could find part of a file.
```

Then it generates the adapter spec's scenarios, checks it on its own (its id, the port lines it realises, its
provider's contract held and in the contract form, each operation it uses declared by the contract and each port
operation it realises using one), commits, and checks the context with it:

```console
$ shop features generate --root adapters/file-store
wrote features/file-store.feature
$ shop spec --root adapters/file-store check
0 violations, 0 warnings, 0 unresolved references, 0 file problems
$ git add adapters/file-store
$ git commit -q -m "The file store's adapter spec, its provider the file system"
$ shop spec check
0 violations, 0 warnings, 0 unresolved references, 0 file problems
```

A job's trace now goes through the port into the file system: after the port line that governs what the core
requests, the file system's lines that govern each operation the file store uses for it (`files#r1` to `files#r3` of
the contract above, cut here to `...`), and the adapter spec that realises the port line:

<!-- docs: context docs/examples/notes-cli -->
```console
$ shop spec trace clear-notes
the trace of the job clear-notes:
  coordination: port request
  notes#r4 (served by notes#g4): When the person removes a note, the notes service shall set the status of the note to `removed`.
  notes#r5 (served by notes#g5): If the person removes a note whose status is `removed`, then the notes service shall refuse the request.
  notes#r8 (served by notes#g8): When the person removes a note whose status is `kept`, the notes service shall store the note.
  note-storage#r1 (governs the operation notes#r8 uses): When the notes service stores a note, the note storage service shall keep the note.
  example.org/notes/file-system:files#r2 (governs the operation file-system.read of bounded-context/example.org/notes/file-system@2017, which bounded-context/example.org/notes/notes-cli/adapter/file-store uses for note-storage.store): ...
  example.org/notes/file-system:files#r3 (governs the operation file-system.read of bounded-context/example.org/notes/file-system@2017, which bounded-context/example.org/notes/notes-cli/adapter/file-store uses for note-storage.store): ...
  example.org/notes/file-system:files#r1 (governs the operation file-system.write of bounded-context/example.org/notes/file-system@2017, which bounded-context/example.org/notes/notes-cli/adapter/file-store uses for note-storage.store): ...
  notes#r2 (needed job keep-notes: served by notes#g2): If the person adds a note without a title, then the notes service shall refuse the request and name the title.
  notes#r6 (needed job keep-notes: served by notes#g6): When the person adds a note with a title and a tag, the notes service shall store the note under the tag.
  notes#r9 (needed job keep-notes: served by notes#g9): When the note storage service completes the request to store a note, the notes service shall keep the note.
  adapter spec bounded-context/example.org/notes/notes-cli/adapter/file-store (realises the port line note-storage#r1)
```

**The files:** the provider and its subdomain in `.shop/product/product.toml`, one commit each, and the adapter spec,
`adapters/file-store/`: its index, model, words, lines, scenarios, decision and the file system's contract.

## Where you are

Your folder's `spec/`, `features/`, `adapters/`, `notes.py`, `store.py` and `.shop/product/product.toml` are now
[`docs/examples/notes-cli/`](examples/notes-cli/README.md)'s, file for file; the example reads each of them through.
From here it is the same loop: type what you want ("listing the notes should give their tags too"), and the session
shapes an item, readies it and builds it in a batch that ends in one pull request for you to merge.

Next:

- [Working with the session](working-with-claude.md): what to type, what follows, and the few things you're asked.
- [Writing requirements](writing-requirements.md): the language, with "this, not that" pairs.
- [A tour of the internals](internals-tour.md): the batch's machinery, stop by stop.
