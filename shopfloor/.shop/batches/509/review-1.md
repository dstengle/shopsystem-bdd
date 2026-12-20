---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-509/review-1
kind: review
batch: batch-509
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/554
head: 8d28016269b27515011a55594b432671fd0bf2ec
range: 6e771f5dc6f3b096dc1cf252e8ac323e11738374..8d28016269b27515011a55594b432671fd0bf2ec
result: fix-now
---

# batch-509 review 1

## Verdict

The batch builds i1772's r80 for the case its scenario covers: the model declares an attribute with values, and an item adds a value to it. One case of the line is still not built. When the model declares the same attribute as text or with a type, a second attributes line is still laid. That is one finding to fix, plus one observation.

## Findings

### f1 Important fix now: an item giving values to an attribute the model declares without values still lays a second attributes line
- item: i1772
- where: plugin/scripts/backlog_model_values.py:39
r80 says: while the domain model holds a model attribute, and the item's member line has that attribute and holds a model value, the specification service keeps only one member line that has the attribute. The change's own vocabulary defines a model attribute as one an object declares "with its type or its values". `_declared` only finds an attribute whose item has a `:` (`_valued` returns None otherwise). So it misses an attribute the element declares as typed (`priority (text)`) or bare (`priority`, which `domain_model_parse.attributes` at plugin/scripts/domain_model_parse.py:222-240 reads as type `text`). I checked that parser to confirm the risk: a `name (type)` or bare item has no colon, so `_valued` skips it.

Example: notes' module declares
```
object note
  attributes: priority (text)
```
and an item adds `object note` with `attributes: priority: low | high`. `merge` finds nothing declared, the member is appended unchanged, and the laid object has two member lines with `priority`. The first wins, so the values the item gives are lost. That is the defect the item exists to fix, and it breaks r80's "only one member line that has the model attribute".

Fix: make `_declared` also match a typed or bare item of that name, and have `merge` replace that item with the item's valued declaration in place, so the object keeps one line with the item's values. Add a scenario handler case or a unit test for it.

### f2 Minor observation: an ordered attribute merged with an unordered one loses its order
- item: i1772
- where: plugin/scripts/backlog_model_values.py:71
`merge` joins the merged values with the item's separator (`valued[2]`). Suppose the element declares `release: 0.84.0 < 0.85.0` (ordered, which `domain_model_parse` reads as `ordered=True`) and the item gives `release: 0.84.0 | 0.86.0`. The line becomes `release: 0.84.0 | 0.86.0 | 0.85.0`, and the attribute is no longer ordered. The reverse also happens: an unordered attribute becomes ordered when the item uses `<`. No line covers how the separators combine, and nothing sends this case today. Reproduction: apply an item with the example above to the g80 fixture.
