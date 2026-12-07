---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-268/review-1
kind: review
batch: batch-268
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/290
head: 46ac793e56a0150d2563ccb2f683885bf62bfdc3
range: 3bd19e85dff065c5cf6edf7f6216a07092a0ad44..46ac793e56a0150d2563ccb2f683885bf62bfdc3
result: fix-now
---

# batch-268 review 1

## Verdict

The batch builds all sixteen lines of b1208, epics#r1 to epics#r16. One finding to fix: `work epic open` refuses a quote that is not kept, and no line asks for that refusal. Two observations: the change is over the size limit, and no run shows the new scenarios passing.

## Findings

### f1 Minor fix now: `work epic open` refuses a quote that is not kept, and no line asks for it
- item: b1208
- where: shopfloor/plugin/scripts/epic.py:127
`open_epic` refuses when a quote it is given has no file under the quotes folder:

```
for quote in quotes:
    if not conversation_quote.is_quote(quote) or not (Path(root) / conversation_quote.rel_of(root, quote)).is_file():
        raise Refused("there is no quote %s in %s/" % (quote, conversation_quote.shown(root)), ...)
```

epics#r1 to epics#r3 ask for only two refusals of open: no title and no goal. The model's `operation open(...)  outcomes: done → the epic | refused: no title, no goal` gives no other. The capability file has no Implementation section that would give this one. `plugin/docs/reference/commands.md` (`shop work epic open`) and the CHANGELOG promise it anyway, and no scenario or test covers it. That makes it observable behaviour that no line asks for and nothing checks. The check also reads a quote folder that show never reads, so nothing downstream needs it.

Fix, either way:
- drop the existence check and keep only the `quote-<n>` form check that the file form needs, and take the sentence out of commands.md;
- or keep it and add a line for it (a new requirement through an item) with its scenario.

### f2 Minor observation: the change is over the size limit
- item: b1208
- where: -
`## Size` gives 21 files, +1371 -3, against a limit of 1000 changed lines. All of it is b1208, the batch's only item. About 520 of those lines are generated or copied spec text: `features/epics.feature` (180), `grammar/corpus/spec/epics.md` (275) and the `cli.toml` operations (62). The code and test files are each under 300 lines: `epic.py` 204, `epic_cli.py` 67, and the three scenario modules 127, 139 and 133.

### f3 Minor observation: no run shows the epics scenarios passing
- item: -
- where: -
`## Runs` holds size, check (layout, ruff, vulture, import-linter), features generate --check, bindings --unbound and decisions --check. None of them runs pytest. So nothing in the brief shows that `tests/scenarios/test_epics.py` passes, including r15's ordering (`epic.ordered`) and the `e2` lookup that r10's scenario reads through `acted`. Reading the code by hand, I found no defect in those paths, but they were not run here.
