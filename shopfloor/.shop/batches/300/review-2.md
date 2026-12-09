---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-300/review-2
kind: review
batch: batch-300
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/322
head: 866ff676a406096ee15032f672578100173acc11
range: b794dc0fe122aebccf3198342d00626e2d47ba85..866ff676a406096ee15032f672578100173acc11
result: clean
---

# batch-300 review 2

## Verdict

The fix commit f43c8bad2 resolves f1. Compile now records the referents each line's trigger names on its transition (`names`). Before a fan-out is evaluated, the runtime binds each of those referents to the object the run's request names, so a body like `every task of the batch` can now hold. A new unit test checks this case and expects one node run per matching object. All runs passed, as they did at the base. No file goes over 300 lines and the change is well under the size limit. There is one observation and nothing to fix now.

## Findings

### f5 Minor observation: a trigger referent the request does not name leaves the fan-out empty without saying why
- item: i1286
- where: plugin/scripts/spec_program_runtime.py:209
`triggered` leaves a trigger referent unbound in two cases: when the run's `--inputs` names no object of its kind, or when no read binding returns objects of that kind. In both cases its `next(..., None)` binding is empty. Every `rel`/`state` atom on that referent is then false, `fanned` returns `[]`, and `route` returns `[END]`, so the run ends without running the node and without a refusal. Shared referents are handled differently: a missing input is refused by `requested` (UNNAMED, r44), and compile checks condition attributes against read bindings (`unread`, spec_program.py:264). Neither check covers a fan-out body or its trigger referents. Reproduction: change the new unit test to send `"inputs": {}`, or drop `notebook` from `found`. `sent` is empty and no refusal is raised. A later item could refuse the run the way r44 does, or have compile require a read binding for each trigger referent's kind. This is hardening, because no line asks for it yet.

## Earlier findings
- f1: fixed
