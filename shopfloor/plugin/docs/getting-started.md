<!--
The lines and the scenario on this page are docs/examples/notes-cli/'s, which the docs test checks. Each step is what
the person types and what the session replies; the commands the session runs are docs/tutorial.md's, which replays
them, and docs/reference/commands.md's.
-->

# Getting started

This page takes you from an empty folder to a first green scenario, by typing to a Claude Code session. You type a few
things in plain words, and the session works out the rest and tells you what it did. You run none of the plugin's
tools yourself: the session knows where they are.

Each step below is what you type and what the session replies. The example is a small notes tool, the one kept whole
in [`docs/examples/notes-cli/`](examples/notes-cli/README.md). To see every command the session runs underneath,
and every file it writes, read [the tutorial](tutorial.md), which walks the same example; [the
commands](reference/commands.md) has each one, for when you want to look or do a step by hand.

You start with the product: who the tool is for and the jobs they want done (step 4). What the tool does follows from
those jobs, as requirement lines the session writes from what you type (step 5).

Here is where you're heading. You type what you want, and the session writes it as lines like this one:

<!-- docs: context docs/examples/notes-cli -->
```markdown
- [r4] When the person removes a note, the notes service shall set the status of the note to `removed`.
```

and the plugin writes its test scenario from it:

<!-- docs: context docs/examples/notes-cli -->
```gherkin
Feature: Notes
  Narrator: the person

  @g4 @r4
  Scenario: Removing a note sets its status to removed
    Given a note n1
    When the person removes the note n1
    Then the notes service sets the status of the note n1 to `removed`
```

## 1. What you need

- **Linux on x86_64, or macOS on Apple silicon**, where the session can download the grammar tools. On an Intel Mac or
  Windows, work in an x86_64 Linux devcontainer.
- **Python 3.**
- **git, and GitHub's `gh` logged in**, for a batch's pull request and a request's issue. The one command you type
  yourself is `gh auth login`, in a terminal: it asks for your browser or a token, which the session can't answer.
- **Claude Code.**

The session installs the rest: a virtualenv for your project with pytest and pytest-bdd, and the grammar tools.

## 2. Install the plugin

In an empty folder for your project, start Claude Code and type these two lines into it:

```text
/plugin marketplace add dstengle/shopfloor
/plugin install shopfloor@shopfloor
```

Restart the session once it says the plugin is installed, so its skills and hooks load. Then type `/tutorial` to be
guided through a first product one step at a time, or type "Set up this repository for the plugin." to set up your
own, as the steps below do.

## 3. Set up the repository

You type:

```text
Set up this repository for the plugin.
```

The session proposes the context's id, `bounded-context/<domain>/<path>`, from the folder's name, and what the
context is for from your words, and asks you only to confirm:

```text
I'll found the context bounded-context/example.org/notes/notes-cli, for keeping a writer's notes. Shall I?
```

You confirm, or tell it what to change:

```text
Yes.
```

The session replies:

```text
The repository is set up. I made it a git repository with a virtualenv holding pytest and pytest-bdd, and installed
the grammar tools: GF, which parses requirement lines, and clingo, which checks them against each other. I founded
the context bounded-context/example.org/notes/notes-cli with your purpose, in one commit: its spec, its backlog, its
features and its tests. There is no code here yet, so the code analysis tools are left out and I'll search the code
by text. Which GitHub repository should a batch's pull request go to? I can create one with gh.
```

You name the GitHub repository, or let the session create it. Setting up is once a repository; one already set up is
never founded again.

A batch ends in a pull request, so before your first item the repository needs a remote `origin` to push to and gh
logged in: the session refuses to start a batch without them. Naming the GitHub repository here gives it its
`origin`.

## 4. Tell it what the product is for

A bounded context is built for a product: someone it serves and the jobs they want done. Tell the session that first,
before what the tool does, in your own words:

```text
The notes tool is for a writer. When a thought comes up, they want to note it down so they can find it later.
When they sit down to write, they want to see every note they kept. And they clear out the notes they're done with.
```

The session replies:

```text
I've kept the product example.org/notes, for the writer, with three jobs: keep-notes, find-notes and clear-notes.
Finding and clearing notes need keeping them first. All three are given to this context. Nothing serves the jobs
yet: the requirement lines you ask for next will, each group of them serving one job. The writer is mapped to the
actor of this context once its first batch is merged.
```

[Concepts](concepts.md#product-job-and-trace) has the product's words.

## 5. Tell it what you want

Type it in your own words, as you would to a colleague. If you aren't sure yet what you want, tell it that instead, and
the session works it through with you first:

```text
I want a command-line notes tool. I add a note with a title and a tag, I list the notes, and I remove one.
A note without a title is refused.
```

The session keeps your words, makes an item in the backlog and writes on it what the context needs: the domain model
(a note with a title, a status and its tags; a notes service you ask to add, list and remove), the words a line may
use, and the requirement lines. It may ask you a question first, when what you typed leaves a choice open ("may two
notes have the same title?"). It won't ask you to approve the lines; it tells you which item is ready and what its
lines say:

```text
The item "A command-line notes tool" is ready, with four lines in a new capability, notes:
```

<!-- docs: context docs/examples/notes-cli -->
```markdown
- [r1] When the person adds a note with a title and a tag, the notes service shall keep the note under the tag.
- [r2] If the person adds a note without a title, then the notes service shall refuse the request and name the title.
- [r3] When the person lists the notes, the notes service shall return every note.
- [r4] When the person removes a note, the notes service shall set the status of the note to `removed`.
```

This page follows these first four. The example kept in [`docs/examples/notes-cli/`](examples/notes-cli/README.md),
and the tutorial, go on with a fifth, r5, which refuses to remove a note already removed, and then with a driven port,
note storage, that the notes are stored through: its lines retire r1 and r3 by lines that request it. Last comes the
adapter spec of the file store that answers the port, its provider the file system.

No line names a command, an option or an exit code: those belong to the program the first batch writes (step 6).
Each line parses to exactly one meaning, no two lines clash, and each group can be written as a scenario; a line that
could be read two ways is refused before anyone builds it, and the session rewords it itself.

### Ask what a line means

You type:

```text
What does r4 say exactly?
```

The session replies from the one meaning the plugin parsed the line to:

```text
When the person asks the notes service to remove a note, the notes service shall set the status of that same note
to removed. "The note" names the note the request was about; a line where nothing gave a note would be refused.
```

If you want a line changed, tell the session: "a removed note should be kept for a week". [Writing
requirements](writing-requirements.md) has more on the lines.

## 6. The session builds it

A ready item is built once you give it the go-ahead (or mark the product feature it moves forward). Say "go ahead"
and the session gives the item its go-ahead, starts a batch, and tells you:

```text
I've started a batch for "A command-line notes tool". It applies the four lines to the spec, writes their scenarios,
and one fresh agent builds them and opens one pull request. As the first batch of this context, it also writes the
program, notes.py, the contract that maps each operation to the program's command and options, and the step
bindings that run each scenario against the program.
```

While the code is not written, the four scenarios run as expected failures: the spec is ahead of the code, and the
suite says so. As each line's code lands, its scenario passes. When the batch is built and reviewed, the session
says:

```text
The batch is built: four lines of spec, four scenarios, four passing tests. A fresh reviewer read the whole branch
and what it found is fixed. The pull request is ready for you to review and merge.
```

[The tutorial](tutorial.md#7-the-batch) shows the batch's commands, the program and the whole test module.

## 7. Review and merge

Read the pull request on GitHub (the lines, the feature, the code) and merge it. Then type:

```text
The pull request is merged.
```

The session replies:

```text
I've marked the item delivered, cleaned up the batch's branches and checked the merged spec. The writer is now
played by the person of this context, so the jobs trace to the lines that do them.
```

Ask "what does keeping notes rest on?" and the session replies with the job's trace, every requirement that does it:

```text
Keeping notes rests on two lines: r1, a note added with a title and a tag is kept, and r2, a note added without a
title is refused.
```

[Working with the session](working-with-claude.md#your-product-and-its-jobs) walks the whole conversation: what you type,
what Claude replies and what changes. [`docs/examples/notes-cli/`](examples/notes-cli/README.md) keeps the result, with
its fifth line.

## 8. From here, keep telling it what you want

You've seen the whole loop once. From now on it's the same: type what you want, in your own words ("listing the notes
should give their tags too"), and the session shapes an item, readies it and builds it in a batch that ends in one
pull request for you to merge.

Next:

- [Working with the session](working-with-claude.md): what to type, what follows, and the few things you're asked.
- [The tutorial](tutorial.md): the same walk with every command the session runs and every file it writes.
- [Writing requirements](writing-requirements.md): the language, with "this, not that" pairs.
- [Commands](reference/commands.md): every command the session runs, for when you want to look or do a step by
  hand.
