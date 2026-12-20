---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-495/review-1
kind: review
batch: batch-495
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/540
head: 06fd6ceedab0ef33338a674ddca900896dfc9e2b
range: bdb693dd12fb62dc22b0107b77174d5fe143a658..06fd6ceedab0ef33338a674ddca900896dfc9e2b
result: clean
---

# batch-495 review 1

## Verdict

The batch builds all six requirement lines of its three items, every run passed, and the change is under the size limit. I found nothing to fix before the merge. There are four minor observations.

## Findings

### f1 Minor observation: a parameter the second object already says is still offered and taken
- item: i1756
- where: tests/scripts/test_spec_compose_second.py:89
The risk I checked was whether a verb's second object and its operation's parameters overlap. They do. `spec_rgl_ops.said` drops only the first parameter that names the operation's object. `Facts.parameters` uses it unchanged, so the parameter behind the second object stays on offer.

This test asserts it: for `join(item, roadmap, size)` the `parameter` slot accepts `roadmap`, although `trigger second object` is where the roadmap is said. In the real model, `epics.join(item, epic)` has the same shape.

From reading the code, not from a run, a form holding the second object `epic` and the missing parameter `epic` passes every slot check. It would read "joins an item to an epic without an epic". A hardening would be to leave out of the parameter slots the object parameter whose type the frame's second object takes. No line of the batch asks for that.

### f2 Minor observation: a second object of the same kind as the object is always the same thing
- item: i1756
- where: plugin/scripts/spec_compose_form.py:175
`act` marks the object as said before it builds the second object, so a second object of the same kind gets "the". The vocabulary has such a frame: `<actor> compares <batch> with <batch>` (`spec/vocabulary/measurement.md`).

From reading the code, a form with both slots holding `batch` gives "compares a batch with the batch", which is a batch compared with itself. The author cannot say two different batches by a form, and nothing warns them. The requirement still has a recipient, so r24 holds. No test covers the case. Either a way to say another thing of the kind, or a note in `commands.md`, would settle it.

### f3 Minor observation: the definition of refusal slot still says the refusal names a reason
- item: i1754
- where: -
In `spec/vocabulary/specification.md` line 613, which the change does not touch, **refusal slot** is defined as making an If line "whose service refuses the request and names a thing and the reason". Since r20 the reason may be left out, and the new **refusal reason slot** entry says so. The two entries now disagree, and `plugin/docs/work-structure.md` carries the old wording too. The fix is to reword it to "names a thing, and the reason if given".

### f4 Minor observation: the code map's row for spec_rgl_vocab.py omits the new field
- item: i1755
- where: -
The change adds `Vocab.objects`, the kinds whose noun names an object of the model, to `plugin/scripts/spec_rgl_vocab.py`. The file's row in `docs/reference/code-map.md` lists what the vocabulary holds, down to each actor term's model element (`elements`), and was not extended. The rows of the `spec_compose` files were updated. The fix is to add `objects` beside `elements` in that row.
