---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-300/review-1
kind: review
batch: batch-300
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/322
head: b794dc0fe122aebccf3198342d00626e2d47ba85
range: 2e28b7203bef03c460ce934dc0b71a4469b96fa5..b794dc0fe122aebccf3198342d00626e2d47ba85
result: fix-now
---

# batch-300 review 1

## Verdict

The batch builds the compile side of i1286 (r52, r53) and the runtime mechanics of r54 and r51. All checks passed at `Head:`. One finding to fix: the fan-out filter cannot use a thing that only the trigger names. The line that motivated the item (batches r263) therefore fans out to nothing, and the run ends without a single node run.

## Findings

### f1 Important fix now: a fan-out whose every box is limited by a referent only its trigger names holds no read object, so the node never runs
- item: i1286
- where: plugin/scripts/spec_program_runtime.py:236
`router` builds the fan-out's `env` only from `seeded(t.get("binds"), ...)`. That binds a shared referent (r39): one that sits in the While box and that the trigger also names. `fanned` then runs the every box's body with only the fan-out's own referent added:

```python
env = seeded(t.get("binds"), state.get("inputs") or {}, found)
...
box = {**fan["logic"], "op": "some", "scope": None}
return [o for o in found.get(fan["kind"], []) if holds(box, found, {**env, fan["ref"]: o})]
```

The risk was that a body atom naming a referent the trigger introduces is never bound. I checked `atom` and `value` (spec_program_runtime.py:68-116). For an unbound referent, `value` gives `""` and `env.get(...) or {}` gives `{}`, so a `rel` or `state` atom on it is false for every object.

The item's own case is batches r263: "When the batches service completes the request to resume a batch, the driver shall build every task of the batch whose status is `running` ...". The batch is a trigger referent with no While, so it is in no `binds`. The `of the batch` atom in the every body is then false for every task, `fanned` returns `[]`, and `route` returns `[END]`. No node run of `implementers.build` is kept, even though the tasks of the resumed batch are exactly the read objects the fan-out holds. That is the vocabulary's "a fan-out holds [a read object] when its every names the object", with the read object "a task of the batch that the run names". So r54 is answered wrong in its own state.

The tests miss this. The r54 scenario uses a stand-in fan-out with an empty body (`EVERY`, graphs_handlers_wrapped_program_takes.py:984). The unit test's body uses only an attribute of the fan-out's own referent. The r52 compile scenario never runs what it compiles.

Fix: before evaluating a fan-out, bind each referent the line's trigger names to the object of its kind that the run's request names (`inputs[<kind>]`), as `seeded` does for shared referents. Compile carries these referents onto the transition the way `binds` is carried. Add a scenario or unit test whose fan-out body relates its referent to a trigger referent (for example `every note of the notebook`, the notebook named by `--inputs`) and that checks one node run per matching object.

### f2 Minor observation: a forwarding transition passes on whatever the previous run took, whatever the forwarded referent's kind
- item: i1286
- where: plugin/scripts/spec_program_runtime.py:242
`router` ignores the `ref` and `kind` that compile stores in `forwards` and sends `last["takes"]` as it is. If a node run took a task and the transition forwards a referent of another kind (a batch), the next node gets the task. `arguments` then finds no parameter of that kind and falls back to attribute names. r51 as written does not name the kind, so this holds the line. A check that `last["takes"]["kind"]` equals a forwarded referent's kind would make it safe.

### f3 Minor observation: a fan-out that holds no read object ends the run quietly as if it had finished
- item: i1286
- where: plugin/scripts/spec_program_runtime.py:246
When `fanned` returns nothing (or wrongly nothing, as in the finding above), `route` returns `[END]`. The program prints its final state with no refusal and no notice, so a run that did no work looks like a run that finished. Reproduction: compile r263 and run it with `--inputs '{"batch": "<id>"}'`. The final `runs` holds only the entry's run and nothing marks the fan-out as empty.

### f4 Minor drop: the code map's spec_program.py row does not name the new fields
- item: -
- where: docs/reference/code-map.md:8
spec_program.py now adds each node's `parameters` and each transition's `fan-outs` and `forwards` through spec_program_flow. Its row still describes the program without them. The new spec_program_flow row does describe them.
