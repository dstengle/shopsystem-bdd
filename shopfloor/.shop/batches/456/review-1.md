---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-456/review-1
kind: review
batch: batch-456
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/489
head: ec6721d88abfedb6d1b2ec1d04a0c4cc8f894a9c
range: e989cf3a963b37c0edb821f3fb65d00521444f6a..ec6721d88abfedb6d1b2ec1d04a0c4cc8f894a9c
result: fix-now
---

# batch-456 review 1

## Verdict

The batch builds i1700's drafting lines r149 and r150 and its items lines r171 and r172. It builds i1699's checking r230 and i1679's product lines r115 and r116. Every run passed at `Head:`. There is one finding to fix: i1679 laid a withheld entry into the CLI contract for an operation that no longer exists. That entry is exactly the defect i1700 was written to prevent.

## Findings

### f1 Important fix now: i1679 lays the withheld `product.locate`, an operation no model holds, into the CLI contract
- item: i1679
- where: spec/adapters/cli.toml:30
The change adds `"product.locate"` to the contract's `[unexposed]` operations. No service of the domain model declares `locate` on `product`. I checked `spec/modules/*.md`: the only `locate` operations are `execution`'s `locate(context folder)` and `locate contexts(shop folder)`, and `analysis`'s `locate(identifier)`. The entry comes from i1679's `### cli adapter` block, which still says:

```
withheld: [product.locate]
```

i1679's own reshaping note says the locate operation "is taken out" and that the leftover withholding "has no work line option to take it out". This batch adds that option (`work line --drop-adapter`, drafting r149, r150). Under items r172, which the batch also builds, an item that withholds an operation the domain model does not hold and no model line of the item specifies is refused at `work ready`. As laid, the contract now names an operation that does not exist. No line of the batch asks for that entry, and it is what i1700 exists to stop.

Fix: on i1679's branch, remove the withholding with `shop work line <i1679> --drop-adapter product.locate` and take `"product.locate"` out of `[unexposed]` in `spec/adapters/cli.toml`.

### f2 Minor observation: g191's contract assertion no longer checks the table as one block
- item: i1700
- where: tests/scenarios/batches_handlers_renumbered.py:123
`_contract` used to assert that `M.table("o1")` appears in the contract verbatim. It now asserts that each line of the table after its header appears somewhere in the operation's own section, so the order of those lines is no longer checked. The commit gives a reason (the fixture's own table keeps its `requirements`), and the section is still checked to hold exactly one `[operations."notes.archive"]` header. This loosens the assertion a little but does not drop it. A check that the parameters table follows its operation table would restore what was lost.
