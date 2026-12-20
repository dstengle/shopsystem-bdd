---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-505/review-1
kind: review
batch: batch-505
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/550
head: cd826188a60071d1f51e3bbf953596936cb540b0
range: f3e380df2f86b8a0a71001c32404e5d115c0afba..cd826188a60071d1f51e3bbf953596936cb540b0
result: fix-now
---

# batch-505 review 1

## Verdict

The batch builds all ten lines of i1760 in `work line` and in the lay. One finding to fix: the pages still read an item's requirements only as `- [r<n>]` bullets, so a requirement written in the new form loses its history, its link and its unbuilt mark. No test is removed or weakened, no judgement decision is broken, every run passed, and the code map has its rows. The change is over the size limit.

## Findings

### f1 Important fix now: the pages do not read a requirement written in the form `work line` now writes
- item: i1760
- where: plugin/scripts/backlog_section.py:57
Risk checked: a reader of an item's block or of a capability file that still looks for the `- [r<n>]` bullet. The batch adapted `context_ports`, `conversation_requests`, `model_retired`, `spec_composition` and `backlog_retire_module`. It missed the two readers behind the pages.

`plugin/scripts/spec_requirement_history.py` reads the item's block, whose `#### [r<n>] <title>` form is this batch's own:

```python
HELD = re.compile(r"- \[(r[1-9]\d*)\] ")
TAKEN = re.compile(r"^-- \[(r[1-9]\d*)\] ", re.MULTILINE)
```

- `written(body)` takes the title from the imported `GROUP`, which now matches `r<n>`, but records a line only where `HELD` matches. The line under the new heading has no bullet, so nothing is recorded.
- `History.brought` is then empty for every requirement drafted in the new form. Its page no longer links the item and the merged batch that brought it (pages#r27), nor the Python files found through that item (pages#r28).
- `words` finds no title or line in the item for such a requirement once it is retired. The fallback to git fails too, because `TAKEN` and the `HELD` match in `_last` also want the bullet (pages#r31).
- `held(body)` is empty as well, so the item's own page does not link its lines.

`plugin/scripts/spec_page_capability.py` reads the capability file the same way:

```python
REQUIREMENT = re.compile(r"- \[(r[1-9]\d*)\] ")
```

- `held` finds no requirement under a `### [r<n>]` heading, and `group` matches only `spec_read.GROUP` (`g<n>`).
- The page of such a capability therefore draws the title as plain text with `[r<n>]` in it, with no link (pages#r13) and no unbuilt mark (pages#r14), while still counting the requirement.

Until this batch no command wrote this form. From it on, every line drafted into a new capability takes it (drafting#r156), so live pages lines stop holding for ordinary work.

Fix: make both modules read a requirement by its own heading as well as by its bullet. In the history, record the title and the line below a `#### [r<n>]` heading, and find one taken out of a file by its `### [r<n>]` heading. On the capability page, take the heading as the line that writes the requirement, with its link and unbuilt mark. Add a test of each page with a requirement in no group.

### f2 Minor observation: an item that already holds a group of an ungrouped capability gets another group, against r155
- item: i1760
- where: plugin/scripts/backlog_ungrouped.py:17
`stands` returns whether every group of the capability and of the item's block stands alone. If the capability in `spec/` has no groups but the item's block still holds a `g<n>` group, it returns False and `add_line_to` writes the new line into a group. r155 says that in that state the item holds a requirement with its own title and no requirement group is kept.

Laid, the capability would then hold both forms, which `spec_read` reports as a problem (`mixed`). An item drafted in groups before its capability is rewritten without them (i1542) would reach this state.

The scenario of r155 says "the item i1 holds the requirement group r5", but `drafting_handlers_titled.py` passes that Given without setting it up (its case starts from no block), so the test does not show it. i1542 should convert the open items' blocks with the capability files, or `stands` should let the capability's form decide when it has requirements.

### f3 Minor observation: `work split` leaves a split requirement's job on both items
- item: i1760
- where: -
Read in `plugin/scripts/backlog_split.py`, `_apart`, which the change does not touch. It divides a block's groups, `retires:` and `retired:`, but both halves keep the whole `serves:` and `graph:` lists.

Splitting off a requirement that serves a job leaves its `(r<n>, job)` pair on the item it left. If that requirement is not in the capability, the lay of that item is refused by `backlog_serves._heading` ("there is no requirement group r<n> to serve a job in the capability").

The fault was there for groups already. It is easier to reach now, because `--retires` writes the pair by itself. Fix: keep in each half only the pairs of its own groups and, in the half that stays, those of live ones.

### f4 Minor observation: the change is over the size limit
- item: i1760
- where: -
The range changes 48 files, +1038 -298, against a limit of 1000 changed lines. The batch has the one item, i1760, which makes all of it. Much of it is documentation rewritten to the new form (the tutorial, the notes-cli example with its README, and the internals tour), plus the generated feature and corpus. The code and its tests are a smaller part.
