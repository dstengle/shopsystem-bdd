---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-554/review-1
kind: review
batch: batch-554
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/607
head: 3153a4e7c726ecc35716da12401da193b7082da9
range: 30293baf1c1cd811a1b3d6e82fe5d559bfb385f1..3153a4e7c726ecc35716da12401da193b7082da9
result: clean
---

# batch-554 review 1

## Verdict

The batch builds both items: each requirement line of i1880 is met by the code, and i1891's dead handlers and stand-ins are gone with its live scenarios (r3, r4) still covered. No finding needs fixing before the merge; there are three observations and one drop.

## Findings

### f1 Minor observation: the change is over the size limit
- item: -
- where: -
The brief gives 53 files, +1917 -656, which is 2573 changed lines against the limit of 2250. i1880 makes most of it: the new provenance and upgrade modules, their handlers and tests, the restated requirement lines, and the generated features and corpus. i1891 is mostly deletions in `tests/scenarios/specification_reading_handlers.py` and `tests/scripts/test_query_requirements.py`.

### f2 Minor observation: an item's page no longer shows its provenance once it has an origin
- item: i1880
- where: -
The risk was a reader of the header's `provenance:` that was not moved to the worked-out value. `fields` in `plugin/scripts/spec_page_artifact_data.py` gives an item's page the fields of its header as they stand. `render` in `backlog_items.py` and the new upgrade step both take `provenance:` out of an item with an origin, so that item's page shows no provenance. An item not yet upgraded still shows `own` or `peer` there, while `shop work show` says `not-known` or `other-bounded-context`. I read this in the code and did not run it. No line of the batch asks for the page, so nothing here is unmet. A later fix could give the page the value that `provenance` in `spec_page_work_data.py` already works out.

### f3 Minor observation: the help of work split still says the new item derives from the old one
- item: i1880
- where: -
In `plugin/scripts/backlog_split.py` the module docstring and the `split` parser's help still say "a new item that derives from it". The split now writes `origin:` alone, and the vocabulary now keeps "derive" for an item of an earlier release. `docs/reference/commands.md` and the code map were restated, but this help text was not. The title of the live requirement items#r50 says "derives from it" too, though its sentence does not, so its behaviour is still met. Fix: say "whose origin it is" in the help and the docstring.

### f4 Minor drop: two docstrings were left unwrapped
- item: i1880
- where: -
The second line of the module docstring in `plugin/scripts/backlog_header.py`, and one line of the docstring in `plugin/scripts/backlog_view.py` ("follows it (items r243) while a rated item ..."), run well past the width of the lines around them. This is layout only.
