---
name: breaking-down-an-epic
description: Use when the person states an epic in conversation, a goal with a finish that is larger than one item ("the app should sync across devices", "replace the file store with a database"), or starts an epic whose items are not yet broken down, or when a slice of a started epic has merged and its remaining items are to be read again. It applies in a repository with a spec (<spec>/index.md). A single behaviour to build is brainstorming's or shaping-items', not this.
---

# Breaking Down an Epic

An epic is a goal with a finish the person states (decision 0185). It is broken down widely, into every item it needs, but delivered in small vertical slices, so that what is built teaches early whether the next items are right before many decisions are made without code behind them. Each slice delivers something usable end to end: a person can run it and see the goal moved, however thin it is.

`<scripts>`: `<this skill's base directory>/../../scripts/`; `<spec>`, `<shop>`: the context's folders (`shop work context paths`). A subagent and a batch's driver never use this skill: a question of theirs parks the item.

## The epic

1. **Their words.** `python3 <scripts>/shop work quote "<their words, exactly as they wrote them>"` for each thing they said the epic rests on: the goal, its finish, what is out.
2. **Open it as a draft.** `python3 <scripts>/shop work epic open "<title>" --goal "<the goal in their words>" --quote quote-<n> [--quote quote-<m> ...]`. It prints `epic-<n>`. A draft groups ideas; its items do not flow. Only the person starts an epic: never run `shop work epic start` without their go-ahead in this conversation.
3. **What is unsettled.** When something open would change what is built (who it is for, the finish, what is out), ask it as brainstorming's conversation does: one question a message, never a menu before the why. Otherwise state each call with its reason and go on.

## The breakdown

Read what the epic touches first: the code, `<spec>/` (its capabilities and modules), the backlog (`python3 <scripts>/shop work backlog`) and the decisions (`<spec>/decisions/`). An item that already serves the goal joins the epic; it is not written twice.

Then cut the epic into slices, in delivery order:

- **Foundations first.** The first slice is the thinnest path through every layer the goal needs, end to end: the model's objects and the one operation a person runs, its port, a minimal adapter and its output. No slice builds a layer alone ("the store", "the parser") that nothing uses yet.
- **Ports simple, adapters minimal until needs grow.** A port takes only the operations the slice's lines need; an adapter is the plainest that serves it (files before a database, a print before a format, one source before many). A later slice grows it when a line asks for more, never in advance.
- **Each slice usable.** Each slice ends in behaviour a person can try: the scenarios of its lines show it. A slice that only prepares the next one is merged into it.
- **Batch-sized items.** Each item fits a batch's review limit (`[review] size` of `<shop>/delivery.toml`, else 1000 changed lines; an item is estimated at 150, 300 or 600 for its size, small, medium or large, and 50 for each requirement line). An item rated `large` or with more than about eight lines is split, each part delivering on its own.
- **Wide, not deep.** Every item the goal needs is written now, the later slices too, as ideas: the breakdown shows the whole epic. Only the first slice is shaped in detail.

Write each item, slice by slice:

1. `python3 <scripts>/shop work idea "<title: the behaviour a person gets>" --note "<epic-<n>, slice <k>: what it delivers, what it leaves to a later slice, quote-<n>>"`; it prints `b<j>`.
2. `python3 <scripts>/shop work epic join b<j> --to epic-<n>`.
3. Each dependency, the items it cannot be built without (an earlier slice's item whose code it uses), with `python3 <scripts>/shop work depend b<j> --on b<i>`. An item depends only on what it truly needs, so independent items of one slice go into one batch together.

Then show the person the epic, `python3 <scripts>/shop work epic show epic-<n>`, in a few lines a slice: what each slice lets a person do, and what is left minimal and why. Ask nothing about the breakdown itself; a word from them changes it.

## Starting and the first slice

The epic stays a draft until the person starts it. On their go-ahead ("start it", "go ahead"), quote it and run `python3 <scripts>/shop work epic start epic-<n>`. Then shape the first slice's items, in parallel, as shaping-items' Process and "Shaping several items at once" say (`shop work shape` with the slice's note, the lines or a chore, `shop work rate`, `shop work ready`), and build them as the batches do. Of a started epic every item flows without asking the person (decision 0185); ask only for a choice between real alternatives that changes what is built, or a sign the goal is wrong.

## After each slice merges

Read the remaining items again against what the merged slice taught: reword, split, merge or drop the ideas (`shop work annotate`, `shop work depend --drop`, `shop work epic remove`), add what the slice showed is missing (`shop work idea`, then `shop work epic join`), and shape the next slice. A finding made delivering the epic (a bug, a review finding, a follow-up) joins it. When the goal is met, or the person gives it up, `python3 <scripts>/shop work epic close epic-<n>`. Never open or start an epic of the system's own: an epic is the person's.

## Red Flags

| Seen | Fix |
|---|---|
| A first slice that builds one layer (the store, the model) alone | Thin it to one operation through every layer, end to end |
| A database, a plugin system or a config format before a line needs it | Files, one adapter, one format; a later slice grows it |
| Every item of the epic shaped at once | Shape the first slice; the rest stay ideas until the slice before merges |
| `shop work epic start` without the person's go-ahead | Leave it a draft; show it and wait for their word |
| An item depending on every earlier item | Only on the items whose code it uses |
