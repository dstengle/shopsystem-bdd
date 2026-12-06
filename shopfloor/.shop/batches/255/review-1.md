---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-255/review-1
kind: review
batch: batch-255
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/277
head: 28a7b0bab1d77b827bc85e0ebd09819cd8f026a0
range: aba7e581f86b1bdc027478fa868625989d63b9de..28a7b0bab1d77b827bc85e0ebd09819cd8f026a0
result: clean
---

# batch-255 review 1

## Verdict

The batch builds all three lines of b17: r114 (the SessionStart names table now lists open context requests with their titles), r116 (a displayed message gives a request's short title at its first mention) and r113 (a displayed message gives a requirement's group title). No test was removed or weakened. The one changed test assertion follows the new hook line. The feature file is as `features generate --check` leaves it. The size is well under the limit, and the code map has rows for both new files. Nothing to fix now; three observations.

## Findings

### f1 Minor observation: no test run is in the runs, so the new scenarios are not shown to pass
- item: b17
- where: -
`## Runs` gives size, check (layout, ruff, vulture, import-linter), features generate, bindings and decisions, but no pytest run. So nothing in the brief shows that the three new scenarios (g113, g114, g116) pass at `Head:`, or that the changed handlers in `tests/scenarios/conversation_handlers_display.py` still pass the r103-r107 scenarios. I checked the handler code by reading it only. One thing I could not settle: in the r114 scenario, "the context request c1 does not have the title t3" adds no title to `talk(step)["titles"]` (`conversation_handlers.py:228` matches only " has the title "). Whether "does not notify ... of the title t3" is really checked, or passes because nothing checks it, depends on a handler the change does not touch.

### f2 Minor observation: conversation_requests has no unit test of its own
- item: b17
- where: shopfloor/plugin/scripts/conversation_requests.py:31
`group_title` reads both `## [g<n>]` and `### [g<n>]` headings (`GROUP`), and `open_rows`/`titles` read request files. Only the generated scenarios reach this code, and each with one hand-written capability file or request. No test in `tests/scripts/` covers these cases:
- a requirement under a second group;
- a requirement id that is not in the file;
- a request file with no `# ` heading, which `titles` leaves out silently.

### f3 Minor observation: the two requirement patterns disagree on `r0…`
- item: -
- where: shopfloor/plugin/scripts/conversation_display.py:198
`ID` matches a requirement only as `#r[1-9]\d*`, but `REQUIREMENT` uses `#(r\d+)` and has no lookbehind. A message holding `items#r01`, or `x/items#r3` inside a path, makes `_requirements` read capability files for ids that `ID.sub` never labels. The output is still correct, but the hook reads files for nothing. Fix: build `REQUIREMENT` from the same pattern as `ID`.
