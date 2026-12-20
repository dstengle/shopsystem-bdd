---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-509/review-2
kind: review
batch: batch-509
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/554
head: 7806b1365205915d03eb7c5c024400e7bc929e5a
range: 8d28016269b27515011a55594b432671fd0bf2ec..7806b1365205915d03eb7c5c024400e7bc929e5a
result: fix-now
---

# batch-509 review 2

## Verdict

The fix closes f1: an attribute that the element declares typed (`priority (text)`) or bare (`priority`) is now found, and its item is replaced in place by the item's valued one. Three unit tests cover the typed, bare and valued cases. But the fix's own change loses data in one form the model parser accepts, so there is one finding to fix.

## Findings

### f3 Important fix now: giving values to a typed attribute that shares its type with bare names before it silently retypes those names as text
- item: i1772
- where: plugin/scripts/backlog_model_values.py:82
Risk: the domain model reader lets a list of bare names share the type of the typed item that ends it. I checked this in `domain_model_parse.attributes` at plugin/scripts/domain_model_parse.py:222-240. A bare item is held in `pending`. When a typed item `name (type)` follows, every pending name gets that type. When a valued item `name: v | v` follows instead, every pending name gets type `text`.

The fix now matches a typed item by name (`_named`) and overwrites only that item with the valued form (`old[i] = "%s: %s" % ...`). The bare names before it lose the type they took from it. Example: the module declares

```
object note
  attributes: size, priority (number)
```

and an item adds `object note` with `attributes: priority: low | high`. `merge` writes

```
  attributes: size, priority: low | high
```

Before the item, `size` was a `number`. Now it reads as `text`. The item never named `size`, and no line asks for its type to change: the merged line has to keep every other attribute as it was. No module under spec/modules/ uses this form today (I grepped for it), but the parser accepts it and a consumer's model may hold it.

Fix: when the item being replaced is typed and bare items come right before it in its segment, give their type to the last of them (for example, write `size (number)` in place of `size`) before writing the valued item. Add a unit test for `size, priority (number)` given `priority: low | high` that expects `size (number), priority: low | high`.

## Earlier findings
- f1: fixed
