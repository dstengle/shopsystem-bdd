---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-509/review-3
kind: review
batch: batch-509
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/554
head: f8519f23f9e9bddd58c39d501ee9d9bd877723dd
range: 7806b1365205915d03eb7c5c024400e7bc929e5a..f8519f23f9e9bddd58c39d501ee9d9bd877723dd
result: clean
---

# batch-509 review 3

## Verdict

Commit 7ae0d041e fixes f3. When a typed attribute is given values, `_keep_type` now writes that attribute's type onto the last bare name before it. That name then ends the list of untyped names for the model reader, so every bare name before it keeps the type. A new unit test covers `size, priority (number)` given `priority: low | high`. The fix skips arrow items between the bare names and the typed one, as the reader does, and it does nothing when the replaced item was bare or already had values. All runs passed at Head, as they did at the base. The change is 2 files, +25 lines, well under the limit. I found one hardening edge and nothing that needs fixing now.

## Findings

### f4 Minor observation: `_keep_type` reads any word in parentheses as a type, but the model reader only accepts the types it knows
- item: i1772
- where: plugin/scripts/backlog_model_values.py:62
In `domain_model_parse.attributes`, an item `name (x)` counts as typed only when `x` is one of `TYPES`. With any other word in the parentheses, the reader treats the item as a bare name and leaves it waiting for a type.

`_keep_type` uses `TYPED`, which matches any word. Example: `size, priority (number)` where `priority` was written `priority (foo)`. Here `_keep_type` would write `size (foo)`. Before the merge, the reader typed both `size` and `priority (foo)` as `text`. After it, `size (foo)` still waits for a type and becomes `text` again, so the outcome happens to stay the same.

The same gap shows when the walk back stops at a typed-looking item that the reader treats as bare. It also shows with an empty item, as in `size, , priority (number)`: the reader skips the empty item, but `_keep_type` stops at it and returns, so `size` turns `text`. Both are inputs no module under spec/modules/ holds today, and no client writes them.

Hardening: check `typed.group(2)` against the reader's `TYPES`, and skip empty items in the walk back, as the reader does.

## Earlier findings
- f3: fixed
