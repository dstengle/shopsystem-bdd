---
name: tutorial
description: Walks the person through the plugin's tutorial one step at a time in an empty folder, checking each step's outcome. Its steps are docs/tutorial.md. Run only when the person types /tutorial.
disable-model-invocation: true
---

# Tutorial

## Overview

The person learns the plugin by doing its tutorial, `docs/tutorial.md`: the notes product built from an empty folder to the context kept in `docs/examples/notes-cli/`. You walk them through it one step at a time, in the folder the session runs in. Each step is a section of the page: what the person types to the session, what the session does (its commands and files), and a check that the step's outcome is there. The steps, in order, are the plugin's `docs/tutorial-steps.json`: each with its section's `heading`, the person's words (`say`, null when the session goes on by itself from the step before) and its `check`. The progress is the folder's `.tutorial/state.json`, which `tutorial_hook` keeps (out of git, by `.git/info/exclude`) and the SessionStart hook announces.

Plugin files: `<this skill's base directory>/../../`, its `docs/tutorial.md`, `docs/tutorial-steps.json` and `scripts/`. Run `python3 <scripts>/tutorial_hook <start|check|status>` from the product's folder, never from the plugin's.

## Process

1. **Start or resume.** Run `tutorial_hook start`: it sets the state at the first step when there is none, and prints the step that is next (or that all are done). Starting at the first step, the folder should be empty but for `.tutorial/`; if it holds other files, say so and ask whether to go on there or in a new empty folder. Never delete the person's files. Say once, at the first step, that the person names a GitHub repository of their own, empty and one they can push to, in place of the example's `https://github.com/example/notes-cli`.
2. **Show the step.** Read the step's section from `docs/tutorial.md` by its heading, from the heading to the next `## ` heading. Tell the person, briefly and in your own words, what the step does and why, and show its **You type** text as a quote for them to type (or paste) to this session. With `say` null, tell them that the session does this step by itself and ask whether to go on.
3. **Let them type it, and do what it asks.** When the person types it (their words may differ: it is their product), do what the session does in the section, as you would for any such request in a repository with this plugin: the skills it names (shaping-items, building-a-batch) and the commands it shows, each `shop ...` run as `python3 <scripts>/shop ...`. A step the person does (8, the merge on GitHub) is theirs: tell them what to do and wait until they tell you it is done.
4. **Check it.** Run `tutorial_hook check`. It runs the step's check in the folder and prints whether the step is done; when it is, the state moves to the next step and it names that one. Tell the person in one line, and go back to 2 with the next step.
5. **When the check fails**, show what it printed and what it expected, and say what is missing in plain words. Offer the step's solution: its section's blocks, in order, as the page shows them (the commands of its ```console blocks, and each block after a `<!-- tutorial: file <path> -->` comment written whole at that path). Run them only when the person agrees, then run `tutorial_hook check` again. Never copy a solution into `docs/tutorial-steps.json` and never edit the plugin's files.
6. **Finish.** When `tutorial_hook check` or `start` says all steps are done, point the person to the page's "Where you are" and its next pages. The folder now holds the notes context; `.tutorial/` can be deleted.

## Rules

- One step at a time: never run a later step's commands before the current step's check passes.
- The page is the reference: what you show and run comes from its section, never from memory.
- The check decides whether a step is done, not your reading of the folder.
- Any session can resume: the state is on disk, and `tutorial_hook status` at SessionStart names the step.
