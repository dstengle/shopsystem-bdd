---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-201/review-1
kind: review
batch: batch-201
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/222
head: c3a2a538240529ffa52ff7c441880efc91b6b88f
range: 2531165059b063ffad9cfd546ffbbcc01b113359..c3a2a538240529ffa52ff7c441880efc91b6b88f
result: clean
---

# batch-201 review 1

## Verdict

The batch builds its three requirement lines (checking#r182, product#r75, product#r76) and its three chores. Each chore's own commit stays inside its files. No test is removed or weakened. The feature files are as generated, every run passed at `Head:`, and the size is under the limit. No finding needs fixing before the merge; three observations follow.

## Findings

### f1 Minor observation: an infinite price is now accepted and written by work settings set
- item: b678
- where: scripts/plumbing/toml_edit.py:29
Risk checked: the other callers of `literal` and `with_key` (delivery_settings, model_catalogue_write), because the change is in shared plumbing.
`delivery_settings._price` accepts any number `>= 0`, and `inf >= 0` holds.
Before this batch `with_key` wrote `Infinity`, its own read-back raised TOMLDecodeError, and `set_setting` turned that into a refusal with nothing written.
Now `inf` is written, reads back equal, and is committed to `.shop/delivery.toml`. `nan` is still refused, since `nan >= 0` is false.
Reproduction by reading: `shop work settings set prices.x "{ <each of measure_cost's FIELDS> = inf }"`.
No line names this case and no client sends it. Fix when wanted: have `_price` require `math.isfinite`.

### f2 Minor observation: a held contract whose relation has no arrow still crashes the check
- item: b621
- where: scripts/contract_form.py:14
The docstring says that what reads a held contract out of the form never crashes on it.
`readable` and `problems` check only that `relations` is a list of strings, not that each string is `<phrase> → <object> (<cardinality>)`.
`adapter_provider._frame` (scripts/adapter_provider.py:97) does `rel[1].split(" → ")[1]`.
A contract with `[objects."order"] relations = ["carries"]` and the term `carries (verb, state): Frame: <from> carries <to>.` passes `problems` and raises IndexError in `shop spec check`.
That line predates the batch, so this is hardening. The hand-written contract b621 is about is the likely source of such a string.
Fix when wanted: have `problems` hold a relation to its written form, or have `_frame` ignore one with no arrow.

### f3 Minor observation: a held contract is read only for a provider named, and only once the id is right
- item: b621
- where: scripts/model_adapter.py:107
checking#r182 says "an adapter spec holds a contract", with no provider in the While. `unformed` reads only the contracts of `providers:` entries that read and whose version is of the version form.
`path` returns before `unformed` runs when the adapter spec's id is out of form or does not match its folder (lines 59-66).
A contract out of the form, kept under `provider/` for a provider no longer named, passes the check. The scenario's world adds the provider itself (tests/scenarios/checking_handlers_adapter.py:103).
With a wrong id the check fails but does not name the contract until the id is fixed, as for r85 and r86.
The item's notes state the first limit ("a contract the adapter spec no longer names a provider of is not read, as now"), so it is built as meant. A later line could say "a contract of a provider of the adapter spec", as r87 does.
