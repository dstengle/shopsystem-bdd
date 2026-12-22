---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-553/review-1
kind: review
batch: batch-553
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/606
head: acaf3624a4620e28b49b21df83b8353209e6ad4e
range: b5bbf26e75a52d0b04a2e01561b6301f874e237c..acaf3624a4620e28b49b21df83b8353209e6ad4e
result: clean
---

# batch-553 review 1

## Verdict

The batch builds the requirement lines of all three items. I found nothing to fix before the merge, only three observations.

## Findings

### f1 Minor observation: one unreadable file makes the data of the artifacts around it a 404
- item: i1859
- where: plugin/scripts/spec_page_connections.py:38
Risk checked: what `/artifact.json` answers when a file that a field names cannot be read. I read this in the code and did not run it.

`named` calls `shop.mentions`, which looks names up with `Shop.find`. `find` raises `Refused` for a file that is there but cannot be read, for example one that is not UTF-8. `told`, `origins` and `mentions` in the same data use `Shop.readable`, which gives None for such a file.

- **The artifact itself:** `fields` and `own` both call `named`. If `i20` has `depends_on: [i1]` and `i1.md` is not UTF-8, the refusal reaches the server's `data`. It answers 404 for `i20`, which does exist, and the page says `i20 not read`.
- **Its neighbours:** `_back` runs `own` on every artifact that names the one asked for. The data of `quote-5` is therefore refused too when `i20` cites it.

The contract says the 404 is for a name that "identifies nothing the shop holds". No line names a state with an unreadable file, so this is hardening. Fix: have `named` identify through `shop.readable`, for example `identified(candidates(value, key == "capability"), shop.readable)`. Add a row to the test on a thing that is gone, with a file of the bytes `\xff`.

### f2 Minor observation: the step handlers and the stand-in declarations of the retired reads are left in the tests
- item: i1886
- where: -
The item's notes say r1, r2 and r5 to r23 are retired "with their scenarios and step handlers". The scenarios are gone, but no test file changed for this item.

- `tests/scenarios/specification_reading_handlers.py` keeps the code for the retired scenarios. The feature now holds only r3 and r4, which read a capability with a search phrase. The `refused` handler, the `section`, `element`, `term` and `table` texts, and the forms for modules, adapter contracts, the product, the settings file and the index file serve no scenario. The file's row in the code map still describes "the refusal naming what is not there".
- `tests/scripts/test_query_requirements.py` still says in its docstring that the domain model "does not declare yet" these reads, and that each "is left out here once it does". The model declares all seven now. Because `READS` still adds any read that is missing, removing one of the new `use case` lines from `spec/modules/specification.md` would not fail this test.

The derived requirements are still covered by the parametrized test, so no behaviour is unchecked. Fix: cut the handlers down to what r3 and r4 use, correct the code map row, and take the added use cases and the stale sentence out of the test.

### f3 Minor observation: the change is over the size limit
- item: i1859
- where: -
The range changes 79 files, +3196 -1013, against a limit of 2250 changed lines. i1859 makes most of it: the front end's new components and their tests, the two new Python modules for the data and the connections, their test files, and the rebuilt bundle under `plugin/web/assets/`. i1886 is mostly generated text and retired lines, and i1888 is small.
