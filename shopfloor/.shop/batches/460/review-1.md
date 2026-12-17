---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-460/review-1
kind: review
batch: batch-460
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/498
head: c989207eb437b8cd1d56f93604590d52475e4ca0
range: 78018f4d6912170bc1ab525b211995582bd3cb72..c989207eb437b8cd1d56f93604590d52475e4ca0
result: clean
---

# batch-460 review 1

## Verdict

The batch builds both of i1704's lines. Applying an item that retires an object, an actor or a service now also removes that element from every aggregate's `holds:` line (applying r79), and that has a scenario. Submitting a batch is now refused when the merged specification violates any rule, and the refusal names each rule (reviews r36). The stale `product feature` holds line is gone from `aggregate product`. All runs pass at Head, and the change is within the size limit and follows the code map. There is nothing to fix now; two observations are below.

## Findings

### f1 Minor observation: the submit check leaves out unresolved references and file problems, which `spec check` also fails on
- item: i1704
- where: plugin/scripts/batch_violations.py:13
The risk was that the new check would let through a merged specification that `spec check` still fails. I compared `plugin/scripts/model_check.py`, lines 159-193. `spec check` fails when there is any violation, any unresolved reference (`model.dangling`) or any file problem (`model.problems`).

`violations` throws away the second and third values that `spec_apply_check.past` returns (`found, _, _ = ...`). So it refuses only on findings whose code starts with `v`. That meets r36 as written, because a dangling reference or a file problem is not a rule. But the CHANGELOG entry and the module docstring both say "a merged batch never leaves spec check failing", and a batch whose merge leaves an unresolved reference still gets through.

Either soften that sentence, or add an item whose line refuses an unresolved reference or a file problem too.

### f2 Minor observation: an item that retires an element and declares it again in the same item removes it from the aggregate for good
- item: i1704
- where: plugin/scripts/backlog_retire_holds.py:41
Reproduction, from reading the code: retirements are laid before an item's model lines (`backlog_model`'s `lay` runs `backlog_retire_lay` first). Take an item that retires `object folder` and, in its model block, declares `object folder` again. This is how i1704 itself replaces `aggregate product`. `lay` removes `folder` from `aggregate note`'s `holds:`, and nothing puts it back. The object still exists in the model, but its aggregate no longer holds it.

The same happens when two modules each declare an element with the same name. `lay` searches the `holds:` lines of every module, not just the module the retirement names, so retiring one of them removes the other's entry as well.

r79's wording asks for exactly this outcome, so this is an edge case no line names, not a wrong answer. A later line could say the aggregate keeps an element the item declares again.
