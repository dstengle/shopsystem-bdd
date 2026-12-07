---
name: triaging-ideas
description: Use when the person asks to triage, group or sort the ideas in the backlog into epics, or asks which epics their loose ideas would make. It reads the clusters of ideas in no epic, linked by their dependencies, and goes through them with the person one cluster at a time, proposing a title and a goal draft for each; it opens the draft epics the person accepts, joins their ideas and places each idea's part of the product, acting only on the person's word. It opens no epic of its own and starts none. Not for breaking one stated goal into items (breaking-down-an-epic), nor for shaping an item (shaping-items).
---

# Triaging Ideas

## Overview

Ideas pile up in the backlog outside every epic: each is just an idea until the person places it in an epic or asks for it (decision 0185). Triage turns them into candidate epics with the person. The ideas that depend on one another make a cluster, and a cluster is the natural draft of an epic: the skill proposes, the person decides. An epic it opens on the person's word is a draft, that groups ideas and does not flow; only the person starts an epic (`shop work epic start`), and this skill starts none.

Scripts (`<scripts>`): `<this skill's base directory>/../../scripts/`, run with `python3`.

## Process

1. **Read the clusters.** `python3 <scripts>/shop work epic clusters` prints each cluster of ideas in no epic, each idea with its id, its capability (`none` when it is placed in no part of the product yet), its value and its title; a lone idea is a cluster of its own. `--json` gives the same as one object.
2. **Go through them one cluster at a time**, the largest first, never the whole list at once. For each cluster, read its ideas' item files (`.shop/backlog/b<n>.md`, their titles and notes) and propose to the person:
   - **a title** for the epic, one line, the goal's finish in plain words;
   - **a goal draft**: what the epic is to bring about, in the person's terms, drawn from the ideas' own words; the person rewrites it as they see fit, and what they say is the goal;
   - **the part of the product of each idea** whose capability is `none`: the capability it belongs to, the name of a file under the spec's capabilities folder (`spec/capabilities/` by default);
   - any idea that does not belong with the rest, proposed to stay out of the epic, and a lone idea proposed to stay an idea unless the person wants an epic of it.
3. **Act only on the person's word**, cluster by cluster: a cluster they accept is opened as they worded it; one they change is opened as changed; one they pass over or decline stays ideas, and nothing is written for it.
4. **Open the accepted cluster as a draft epic.** Quote the person's words of the goal first (`python3 <scripts>/shop work quote "<their words>"`), then `python3 <scripts>/shop work epic open "<title>" --goal "<the goal in the person's words>" --quote <quote-n>`; it prints the epic's id.
5. **Join its ideas.** For each idea the person kept in it: `python3 <scripts>/shop work epic join <b> --to <epic-n>`.
6. **Place each idea's part of the product.** For each idea whose capability the person agreed: `python3 <scripts>/shop work place --item <b> --capability <capability>`.
7. **Report** after the last cluster: each draft epic opened with its ideas, each idea placed and where, and the clusters left as ideas; say that a draft epic flows only once the person starts it.

## Red Flags

| Thought | Reality |
|---|---|
| "This cluster is obviously an epic, I'll open it" | Propose it; open it only on the person's word |
| "I'll start the epic so its items flow" | Only the person starts an epic; triage opens drafts |
| "I'll show every cluster at once" | One cluster at a time, each with its title and goal draft |
| "I'll write the goal in my own words" | The goal is the person's words; a draft is only proposed |
| "This lone idea needs an epic too" | A lone idea stays an idea unless the person wants one |
| "I'll guess the capability of this idea" | Propose it with the reason; place it once the person agrees |
