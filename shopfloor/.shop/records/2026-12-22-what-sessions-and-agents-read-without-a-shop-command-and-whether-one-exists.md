---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-22-what-sessions-and-agents-read-without-a-shop-command-and-whether-one-exists
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-22
---

# What sessions and agents read without a shop command, and whether one exists

Asked for by the person on 2026-12-22: "run an analysis of recent tool use and verify everything is accessible from shop commands".

## The answer

No, not everything is. Of 25 kinds of thing sessions and agents read, 8 can be read whole with a `shop` command, 5 in part, and 9 not at all. The other three are no artifacts. What is missing most is the specification's own text: a capability or a module as a whole, a word's entry, a table of an adapter contract. A search that answers in the terminal is missing for every kind.

About 30% of the direct reads were of things a command already gives, so a rule would help there. For the other 70% a rule alone would forbid the only way there is.

## How it was counted

1,173 transcripts with activity since 2026-12-15: sessions, batch agents and shapers. Each part of a shell command, and each Read or Grep, that names an artifact's path was counted once, under the first kind it names. The counts are approximate: a search over code and specification together counts as a read of the specification. Each command was then run in this repository to see what it gives.

8,185 shell calls used `shop`. There were about 7,900 direct reads of artifacts beside them.

## What can be read with shop, and what cannot

| kind | direct reads | of them searches | with shop |
|---|---|---|---|
| **Whole** | | | |
| item | 1,115 | 428 | `work show` |
| code map | 705 | 539 | `tools code-map` |
| decision | 218 | 126 | `spec read decision`; only the judgement ones in force are listed |
| batch review | 149 | 55 | `work batch read-findings`: the findings |
| batch plan | 85 | 66 | `work batch status <batch>` |
| quote | 35 | 14 | `work show`; nothing lists them |
| epic | 26 | 13 | `work epic show` |
| request | 11 | 7 | `work show`, `work list` |
| **In part** | | | |
| capability | 2,056 | 1,400 | one requirement: `spec explain`; not its purpose, terms or implementation, nor the capability whole |
| vocabulary | 575 | 506 | `spec lexicon` lists the words, not what they mean |
| feature | 560 | 435 | `features list` finds scenarios by tag or title |
| measurement | 30 | 10 | `measure show` takes the file's path, not `batch-543` |
| settings | 269 | 142 | can be set (`work settings set`), not shown |
| **Not at all** | | | |
| module of the domain model | 1,193 | 720 | - |
| adapter contract | 366 | 224 | - |
| changelog | 259 | 163 | - |
| record | 88 | 50 | written by `work record`, never read |
| spec index | 61 | 23 | - |
| product | 31 | 20 | its parts are written one by one; nothing shows it |
| node runs' log | 30 | 8 | - |
| handoff | 13 | 9 | shown once at a session's start |
| any of them by a word | - | - | `work open --search` answers in a browser only |

Directives are read whole with `work directives` and were not read directly. Briefs, a review's change and saved tool output (1,849 reads) are files made to be read, so they are left out.

## Where shop was used and failed

- **298 of the 8,185 calls were misused.** The largest cause, 111 calls, is `--root` given after the subcommand (`shop spec explain x --root <folder>`), which is refused. `features vocab` and `features test` take it there.
- **156 calls came back cut** at the harness's limit of 30,000 characters. Sampled whole, `work names` is 450,000 characters, `work epic roadmap` 164,000 and `spec show work` 95,000.
- `work show` refuses an epic, a batch, a review, a handoff and a record, though each has a name.

## Changes made by hand

- 259 edits of capability files by implementers, 246 of them the line `unbuilt:`, as their definition tells them.
- 492 edits of the code map and 162 of changelog entries, also as told.
- 38 edits of adapter contracts, mostly `graph.toml` and `cli.toml`.
- 4 edits of items, which no one should make: 3 by a session and 1 by an implementer.

## Recommendation

1. **Reading by name:** `work show` takes the name of every artifact: epic, batch, review, handoff and record beside what it takes now (i1363 asks this of records).
2. **Reading the specification:** i1788 (all of a requirement), i1790 (a word's entry with its model element) and one command for the rest: a capability or module whole or by part, a table of an adapter contract, the product and the settings. These cover most of the reads.
3. **Searching:** i1789 for ids and terms of the specification, and the browser's search answered in the terminal for the backlog, quotes, decisions and records.
4. **`--root` accepted after the subcommand everywhere.** Small, and it ends over a third of the misuse.
5. **The CLAUDE.md rule now**, worded to allow plain reading where no command exists, and tightened as the commands arrive.
