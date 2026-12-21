---
id: review/missingmass.io/shopsystem/interfaces/batch-5/review-1
kind: review
batch: batch-5
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/580
head: b8219107c2f1d49b8bce781db1ec5d385076a0ea
range: ee62711e5e80b983ec4e8de4109fb1d20d0fa614..b8219107c2f1d49b8bce781db1ec5d385076a0ea
result: clean
---

# batch-5 review 1

## Verdict

The batch builds each of its lines, channels#r24 to r32; nothing to fix before the merge, four observations. No test is removed or weakened: the one rewritten setup, in `test_web_rules.py`, still takes the work page's waiver away and asserts the same. The runs given all passed, but none of them runs the tests, so this review read the tests and did not see them pass.

## Findings

### f1 Minor observation: a cycle that never gets to a done page is not a fault
- item: i4
- where: interfaces/scripts/flows_command.py:63
Only a page with no step out at all is a dead end. A flow with entry `a`, done page `d`, and steps `a` to `d`, `a` to `b`, `b` to `c` and `c` to `b` passes: once at `b` the person can never finish the task, yet each page is reached and each page not done has a step out. A page whose one step enters itself passes in the same way. This is what r26 says to the letter (no step leaves the page), so the code is right against its line; the item's title, "a task that cannot be finished", is wider than that. A later line could ask that a done page be reached from every page the flow reaches.

### f2 Minor observation: one missing or malformed surface refuses the whole check and hides the faults of every flow
- item: i4
- where: interfaces/scripts/flows_command.py:17
The operations of every page a step leaves are read before any fault is looked for. If one of those pages names a surface that does not exist or is malformed, the check exits 2 and gives none of the faults it could have found, those of other flows among them. The model lists two refusals only, a channel that does not exist and a channel with no flow. Read strictly, r28 would fail the check here, as no surface state offers the operation. The refusal does name the surface and the page, and it matches what `channels check --page` already does in `scripts/channels.py`, so it is not a wrong pass. Either a line for this refusal or a fault in its place would settle it.

### f3 Minor observation: an operation offered only in a state that does not apply is a fault, which r28 does not say
- item: i4
- where: interfaces/scripts/flows_command.py:89
r28 fails a step whose operation "no surface state" of the page's surfaces offers. The code leaves out the states with `applies = false`, so an operation that such a state does offer is reported as offered by no surface. `test_an_operation_offered_in_a_state_that_does_not_apply_is_not_offered` fixes that behaviour. It is sensible, and `channel_check` treats those states alike, but the line does not hold the distinction; it could say a surface state that applies.

### f4 Minor observation: the standing rules of the web channel now need an item's page to be served
- item: i4
- where: interfaces/channels/web.toml:71
The channel's new page has the address `$SHOP_ITEM_PAGE`. `channels check rules --channel web` resolves the address of every page before it checks one (`_found` and `_address` in `scripts/rules_command.py`), so a run that sets only `SHOP_WORK_PAGE`, which was enough before this batch, is now refused. A shop that holds no item has no such page to give, so its work page can no longer be checked against the rules by itself. The tests meet this by serving an item's page from a second shop. The refusal names the variable to set, and the flow needs the page in the channel, so nothing is wrong against a line; a way to check the rules of one page would lift it.
