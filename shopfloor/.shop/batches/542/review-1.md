---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-542/review-1
kind: review
batch: batch-542
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/593
head: dfbd4a98b26a8491a85bdc09875287c43f47f08e
range: 2fac122a3227e3cc62dee6fbbc92b86f10fa5bdd..dfbd4a98b26a8491a85bdc09875287c43f47f08e
result: fix-now
---

# batch-542 review 1

## Verdict

The batch builds all seven of its lines. One finding to fix: the only assertion that the work page's columns stand side by side was removed with nothing in its place. The other findings are observations.

## Findings

### f1 Minor fix now: no test holds the three columns side by side any more
- item: i1844
- where: shopfloor/web/src/App.test.tsx:63
The deleted `tests/scripts/test_spec_page_board.py` asserted that the page's columns are laid out as a grid of three (decision 0224, "three columns side by side"):

```
assert ".board{display:grid;grid-template-columns:repeat(3," in spec_page_style.CSS
```

Its other assertions have a counterpart in `App.test.tsx`; this one has none. The test that replaces it, `the page is three columns, left to right`, reads only the order of the regions' headings. I searched `web/src`, `web/scripts`, `tests/web`, the `test_spec_page*` tests and the pages handlers for the grid. The only place that states it is `WorkColumns.tsx` itself. Taking out `gridTemplateColumns`, or its `lg` value, would leave three stacked blocks at every width with every one of those tests passing.
Fix: assert the layout again. For example, in the same test, check that the style rules the rendered app adds to the document hold `repeat(3, minmax(0, 1fr))` for the wide breakpoint and `minmax(0, 1fr)` for the narrow one.

### f2 Minor observation: a park may finish a reopened task while a correction of that task's item is under way
- item: i1842
- where: shopfloor/plugin/scripts/batch_route_settle.py:186
Read in the code, not run. `finish_unblocked` (r569) asks `batch_waiting.ready`, which reads only the task's status and the `Waits-For` trailer at its branch's head. It never asks `batch_queries.correcting`, as r570 now does.
The case: item B depends on item A, and each has an open finding being corrected. A's settler amends A while B's worktree is still clean, so B's task is reopened. B's implementer then edits without committing, and A is parked. B's task is requested to finish, and `work batch done` refuses a worktree with uncommitted changes (`batch_tasks.py`).
This is the stall the item's title names, reached through the dependent. The text of r569 does not state the condition, and the item's notes leave r560, which has the same gap, as it is. So it is not a wrong answer against the line. A later item could add the condition to both lines.

### f3 Minor observation: a comment names a test file that does not exist
- item: i1844
- where: shopfloor/web/src/workPageData.ts:3
The comment says `tests/web/test_work_page_data.py` fails when the types and the contract differ. `tests/web/` holds only `test_front_end.py` and `test_work_page_app.py`, and the check is in the second (`test_the_types_of_the_data_are_those_the_contract_states`). Fix: name `tests/web/test_work_page_app.py`.

### f4 Minor observation: the code map's row for plugin_home does not name the built front end
- item: i1844
- where: shopfloor/plugin/scripts/plumbing/plugin_home.py:52
The change adds `WEB`, the folder of the built front end, and the module's docstring says so. The row of `scripts/plumbing/plugin_home.py` in `docs/reference/code-map.md` lists the module's other folders one by one (`DOCS`, `SKILLS`, `AGENTS`, `HOOKS`, `GRAPHS`) and was not given this one. Fix: add `WEB` to the row.

### f5 Minor observation: the change is over the size limit
- item: -
- where: -
The brief gives 58 files, +1703 -438, which is 2141 changed lines against a limit of 1500. i1844 makes most of it: the front end's sources and tests, the built bundle, the server's answer and the Python drawing taken out. i1842 is the smaller part, in the batch's routing and its tests.
