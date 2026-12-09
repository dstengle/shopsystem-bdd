---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-305/review-1
kind: review
batch: batch-305
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/327
head: 03bbdcefd551f5bc59e54d2e3b1b9e81398abc67
range: c274fa44aeb425353e2fd684fc25f7f77a2e7eee..03bbdcefd551f5bc59e54d2e3b1b9e81398abc67
result: clean
---

# batch-305 review 1

## Verdict

The batch builds b865. The notes example now has a driven port: `spec/modules/note-storage.md` (`kind: port`) with its vocabulary, a capability of its own whose two port lines carry `Relied on by:`, and the Composition row. In the notes capability, r1 and r3 are retired by r6 and r7 rather than edited, and r8, r9 and r10 request the port and handle each of its outcomes. `notes.py` is split into the core and `store.py`, which `COMPARED` now includes. `cli.toml`, both feature files, the tutorial (steps 10 to 12) and the README outputs follow the change. Every commit touches only the chore's listed files. No test was removed or weakened: `test_readme_pitch.py` only renumbers the laid line from r6 to r11, and `test_docs_tutorial.py` only extends `COMPARED`. All runs passed, as they did at the base. Nothing holds the merge; three findings are observations.

## Findings

### f1 Minor observation: the port has two operations, store and fetch, where the item's chore names three
- item: b865
- where: plugin/docs/examples/notes-cli/spec/modules/note-storage.md:13
The item's chore text names the port's operations as "keep a note, return the notes, remove a note". The batch built `store(note)` and `fetch()`, and removing a note is a status change sent through `store`. This fits decision 0116, since a port holds only what the core lines use, and it avoids `keep` and `return`, which are words of the request pack. The item text and the built port still differ, though, and the batch records no reason for the difference. i1302 is written against this port, so its adapter spec should be written against `store`/`fetch` and not the item's wording.

### f2 Minor observation: the example's README undercounts the retired ids
- item: b865
- where: plugin/docs/examples/notes-cli/README.md:196
The file tree says `notes.md` has "eight groups, eight lines, two ids retired". The capability's `retired:` holds four ids, `[g1, r1, g3, r3]`: two groups and two lines. Fix the wording to "two lines and their groups retired" or "four ids retired".

### f3 Minor observation: the change is over the size limit
- item: b865
- where: -
`## Size` gives 23 files and +1089 -136 lines, 1225 changed lines against a limit of 1000. Most of it is b865's documentation, not code: about 570 lines of `plugin/docs/tutorial.md` (steps 10 to 12, with the full step files) and about 250 of `plugin/docs/examples/notes-cli/README.md`. The code itself, `notes.py` and `store.py`, is under 40 lines.
