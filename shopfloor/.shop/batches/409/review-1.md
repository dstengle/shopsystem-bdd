---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-409/review-1
kind: review
batch: batch-409
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/429
head: cb0349af995d678f13be2e233da4add18f17dab1
range: 46e547a6b71c7f3196d2e5c68c4831af0b330b58..cb0349af995d678f13be2e233da4add18f17dab1
result: fix-now
---

# batch-409 review 1

## Verdict

The batch builds all five lines of i1600. There is one finding to fix: a retired capability can take a derived requirement's scenario from the live one. The other findings are two observations and one nit.

## Findings

### f1 Important fix now: a retired capability can own a derived requirement's scenario
- item: i1600
- where: shopfloor/plugin/scripts/spec_derive_scenarios.py:32
`_specified` keeps every capability whose `group:` is `service` and never reads `status: retired`. Retiring a capability (`backlog_retire_capability.lay`) only adds `status: retired` and `retired_by:` to the frontmatter, so its `specifies:` and `group: service` stay.

`owner` then takes the first match by name. Say a retired `alpha` and the live `notebook` that replaced it both say `specifies: service notes`. Every derived requirement of the notes service goes to `alpha`.

This has two effects, both against scenarios#r56:
- The live capability's feature holds no scenario of the derived requirement.
- `retired(path)` in `scripts/features` now returns False for `alpha`, because `spec_derive_scenarios.of` is not empty. `features generate` therefore writes `features/alpha.feature` again, where before it removed it.

I found this by reading the code; I did not run it. Nothing in this repository shows it today, as no capability here has `status: retired`.

Fix: leave out a capability whose frontmatter says `status: retired` in `_specified`. Add a test with a retired capability that sorts before the live one. A capability that only has every line retired, with no `status: retired`, should still keep its feature, as `test_a_capability_of_derived_requirements_alone_keeps_its_feature` asserts.

### f2 Minor observation: a derived requirement no capability specifies goes untested in silence
- item: i1600
- where: shopfloor/plugin/scripts/spec_derive_scenarios.py:42
`owner` returns None when no service capability's `specifies:` names the operation's service. `of` then gives the derived requirement to no capability, so no feature holds a scenario of it. Neither `features generate` nor `spec check` says so: `read_derived` states `derived_for` and `derived_unparsed`, but nothing about an owner.

r56 speaks only of a capability that has a derived requirement, so no line is broken. It is the same kind of silent gap that r213 closes for a requirement that does not parse. A check row naming the derived requirement would close it.

### f3 Minor observation: a published contract leaves out the derived requirements
- item: -
- where: -
`with_derived` is applied only in `adapter_annotate.stale`. `scripts/contract_form.py` (`render`), `scripts/product_trace.py` and `scripts/adapter_uses.py` still call `adapter_annotate.governing` alone.

Once a requirement is retired because a derived one says the same, the operation's published contract and the job trace lose that refusal, while `spec/adapters/cli.toml` keeps it. No line of this batch asks for either, so this is for the item that retires those requirements.

### f4 Minor drop: a missing space in an assignment
- item: -
- where: shopfloor/plugin/scripts/model_domain.py:133
`derived =self._derived()` lost the space after `=`. It has no effect on behaviour.
