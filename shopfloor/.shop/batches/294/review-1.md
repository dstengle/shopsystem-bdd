---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-294/review-1
kind: review
batch: batch-294
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/316
head: 280b7e396134e467e9c6ed1b211d0eaa4c0dfd26
range: ed89cab3cd21465be15d310069431ac9bbaa211c..280b7e396134e467e9c6ed1b211d0eaa4c0dfd26
result: clean
---

# batch-294 review 1

## Verdict

The batch builds both items' lines: graphs#r39 (i1273) and graphs#r40 (i1274). The two lines are built and tested, every run passed as it did at the base, the code map has a row for the new file, and the change is within the size limit. I found nothing to fix now; there are two observations.

## Findings

### f1 Minor observation: a shared referent the run's request does not name is bound to None, so a negated While condition holds vacuously
- item: i1273
- where: shopfloor/plugin/scripts/spec_program_runtime.py:190
`seeded` binds a shared referent to `None` in two cases: when `--inputs` names no object of its kind, or when it names an id that no read binding returns. `holds` then keeps that binding: `assignments` skips a referent already in `env`, and `atom` reads `env.get(ref) or {}`. A positive body over the referent is false, so the edge is not taken; the new runtime test asserts exactly that. A nested `not` box over the referent is different. Take a While condition like "while the batch holds no task that is `failed`": its relation atom reads `{}`, so the `not` box finds no assignment and returns true, and the edge is taken with no batch at all. I verified this by reading `holds`, `assignments` and `atom` at lines 138-187. Today no client runs a program without naming its object, so this is hardening. A fix would make `router` skip a transition whose `binds` has a referent `seeded` left unbound, rather than evaluating the box.

### f2 Minor observation: a read binding with no `supplies` is accepted, though the changelog says it is refused
- item: i1274
- where: shopfloor/plugin/scripts/spec_program.py:230
`form` checks `isinstance(b.get("supplies", []), list)`, so a `[reads.<object>]` table with no `supplies` key passes as in form. `plugin/CHANGELOG.md` says a read binding "without ... a list of `supplies`" is refused. The vocabulary entry for the graph adapter contract form also lists `supplies` among what `reads` binds. A missing `supplies` causes no crash, because `program` defaults it to `[]`. So either the changelog wording or the check should be brought into line.
