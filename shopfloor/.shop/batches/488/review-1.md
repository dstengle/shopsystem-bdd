---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-488/review-1
kind: review
batch: batch-488
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/533
head: 99b46e92a0c666997a5706aa43aa87558a600041
range: 8a9f8d99e9726473c987826c847ca863feada47e..99b46e92a0c666997a5706aa43aa87558a600041
result: fix-now
---

# batch-488 review 1

## Verdict

The change builds all six requirement lines, and their scenarios exercise them. One finding to fix: a batch opened beside one awaiting its merge can be given the same requirement ids as that batch.

## Findings

### f1 Important fix now: a batch opened beside one awaiting its merge takes the same requirement ids
- item: i1737
- where: plugin/scripts/batch_start.py:158
The risk I checked was what else relied on only one batch being open. The id allocation did.

`work batch start` now goes on to `batch_pick.pick` while another batch is `awaiting-merge`. The pick renumbers each item past two things only: the ids in the base checkout's `spec/` (`backlog_renumber.renumber` through `_spec_of(root, ...)`) and the ids of items picked in the same batch. `_alone` starts from `taken = {}` and `_State(root)` starts empty. Nothing reads the ids of the waiting batch's in-batch items. Those lines are on that batch's branch and not yet on the base.

Example: this batch is `awaiting-merge` with `batches#r511` to `r515` on its branch, and the base ends at `r510`. A ready item with new `batches` lines is started. Its ids are allocated from `r511` again, so two different requirements hold `batches#r511` and `g511`.

Why it matters:
- Once the first batch merges, the second one conflicts in the capability file, the feature file and the corpus.
- That conflict is not an ordinary text conflict. Settling it means renumbering by hand the lines, the `@g`/`@r` tags, the test handlers' group sets, `cli.toml`, the commits' citations and the item file (its `retires:` and `request_lines`).
- A requirement id is meant to name one requirement for good (decision 0085).
- Two successive batches touching the same capability is the normal case here. Both items of this batch had to be renumbered at start for exactly that kind of collision.

Before this change, the refusal of any second open batch made the collision unreachable.

Fix: seed the ids taken, in both `_alone` and `_State`, with those of the `in-batch` items of every batch that is `awaiting-merge`. `batch_amend._others` already gathers the same thing within one batch. Add a test that opens a batch beside an `awaiting-merge` one whose item holds new lines of the same capability, and asserts the ids differ.

### f2 Minor observation: a batch can be reopened while another is in review, which leads to two batches building
- item: i1737
- where: plugin/scripts/batch_reopen.py:33
`reopen` passes only `("building",)` to `refuse_beside`, as r38 says, so the line is met. With batch A `awaiting-merge` and batch B `in-review`, `work batch reopen A` sets A `building`. If B's review then holds a `fix now` finding, `work batch reviewed` sets B `building` too (`batch.status = "building" if still else "awaiting-merge"`), with no check for another batch. The refusal text says "one batch is built at a time", and item i1737's notes say the same. A later line could refuse the reopen beside an `in-review` batch too. I read this in the code and did not run it.

### f3 Minor observation: `tools check` fails at the head on two unused fixture parameters the batch did not add
- item: i1736
- where: -
The run `tools check --base` is `failed` at the head and `passed` at the base. Its output shows why:

```
tests/scripts/test_batch_queries.py:13: unused variable 'batch_outside' (100% confidence)
tests/scripts/test_batch_queries.py:24: unused variable 'batch_outside' (100% confidence)
```

The batch changed only the docstring of `tests/scripts/test_batch_queries.py` (r340 to r511). Both parameters are pytest fixtures that were there before. The check lints only files that differ from the base, so touching the file brought old findings into view. `work batch done` refuses only a finding that a change adds, so it passed this one rightly. A cheap clean-up is to take the fixture with `@pytest.mark.usefixtures("batch_outside")`.

### f4 Minor observation: a lint check is dropped from `[review] checks` even where finishing a task never lints
- item: i1736
- where: plugin/scripts/batch_brief.py:52
`checks` leaves out every command that matches `LINT`, whatever the code rules are. `batch_lint` runs at `work batch done` only where the settings hold the code rule `layout`. A context that names `shop tools check` in its own `[review] checks` without that rule now has it run nowhere, and nothing is printed to say so. The docs state that `shop work batch done` runs it itself, which is not true of that context. The pattern also matches any other program whose path ends in `tools`, such as `python3 dev/tools check`. r512 asks for no lint check in the brief, so the line is met. Naming the dropped check in the brief, or qualifying the docs, would be enough.
