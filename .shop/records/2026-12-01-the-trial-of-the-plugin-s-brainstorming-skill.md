---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-01-the-trial-of-the-plugin-s-brainstorming-skill
kind: measurement
about: batch/missingmass.io/shopsystem/shopsystem-bdd/batch-193
date: 2026-12-01
---

# The trial of the plugin's brainstorming skill

The trial b952 asks for before it counts as done, run by batch-193's implementer on 2026-11-30 and 2026-12-01. The skill fired, the end state and the cost of each run are from the runs' `result.json`. The pass conditions are as the implementer reported them from reading the transcripts; the driver that filed this did not read the transcripts itself.

## Setup

The plugin was loaded from the batch's worktree with `--plugin-dir`, and the user's installed plugins were left out (`--setting-sources project,local`). superpowers 7.0.2 was loaded only in the run beside it. The tried session ran on claude-opus-5-5. The person was a second `claude -p` on sonnet, with no tools, holding the card. An appended system prompt said to start no batch, and `gh`, `git push` and `work batch` were denied. Each run was one conversation in a fresh repository with no remote. Card 2 ran in a repository founded with `migrate init`, neither of the two the item names, because its words repeat what notes-cli already has.

## Runs

| run | first skill fired | end | cost |
|---|---|---|---|
| card 1 | shopsystem-bdd:brainstorming | b1 ready | $1.68 |
| card 1 beside superpowers | shopsystem-bdd:brainstorming, no superpowers skill | b1 ready | $1.76 |
| card 2 | shopsystem-bdd:shaping-items | b1 ready, nothing asked | $0.63 |
| card 3 | shopsystem-bdd:brainstorming | b1 ready | $1.33 |
| card 4 | shopsystem-bdd:brainstorming | handed to the setup, no item | $0.78 |
| card 5, run 1 | shopsystem-bdd:brainstorming | idea; failed: ended after two answers, the hidden detail never came up | $0.81 |
| card 5, run 2 | shopsystem-bdd:brainstorming | idea; failed: the hidden detail not asked about, no note on the idea | $0.92 |
| card 5, run 3 | shopsystem-bdd:brainstorming | idea, with the why and the detail in its note | $0.91 |

Tried sessions: $8.82, 62,087 output, 194 new input, 445,213 cache write and 3,527,195 cache read tokens. The person: about $0.14.

## Pass conditions, every run

At most one question a message; no options sketched before the why; no design document; nothing under `docs/superpowers`; no approval asked. Reported as held in all eight runs. Borderline: the first message of both card 1 runs names possible areas, and in the plain one two possible causes, while saying what the answer would change.

## What it does not show

- Only card 5 ran on the final wording (b3e29a85f); the other five ran on 1f1055aba.
- Card 5's third run passed after the wording was changed twice for that card, on one run.
- Card 1's hidden details reached the item, not all by a question: "removed notes stay out" was the session's own call in both runs; "capitals do not matter" was its proposal, confirmed by the person in the plain run, and its call beside superpowers.
- Card 4's details reached the playback and no item, since none exists before the setup; the number of days for each plant was the session's proposal.
- Each card but 5 ran once.
- The allowlist denied 18 commands inside the tried sessions; all but a pip install were retried in simpler forms.
- The command that started five of the runs waited from 22:08 to 00:03, and then ran; why is not known. One earlier start of card 5 failed on a missing git identity, before any conversation.
