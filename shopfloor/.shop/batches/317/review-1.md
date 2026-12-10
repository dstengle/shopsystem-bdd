---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-317/review-1
kind: review
batch: batch-317
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/339
head: 065dcf99f6fd941e1d1ac826312152f36bf83688
range: f0838b5849d05e803bad3575d7b44aff785e57c9..065dcf99f6fd941e1d1ac826312152f36bf83688
result: clean
---

# batch-317 review 1

## Verdict

The batch builds both items. i1332: graphs r64 retires r63. `spec_graph.built` now gives each member line's transition an `inherits` list, holding each shared referent of a kind the operation does not take. The runtime's new `inherited` binds that referent to the read object the left node's run took, or to `None` when that run took none, so no precondition holds of it. That gives r14 and r15. A test compiles batches.run with the graph and langgraph targets. i1343: `work batch done` checks the `size` code rule after the layout rule and refuses with `Python file exceeding the size limit`, naming the file. Every run passed at `Head:` as at the base.

Things I checked and found sound:
- **Embedding the new runtime module:** `body` drops the `from spec_program_runtime_nodes import ident` line, and nodes' source is embedded before `_inherits`.
- **A `None` binding:** `assignments` keeps a bound referent, and `atom` reads `env.get(...) or {}`, so a `None` binding makes the condition false without crashing.
- **The `size` rule:** it is a code rule `delivery_settings` already knows.
- **The rewritten test:** the refusal assertion removed from `test_spec_program.py` belonged to the retired r63, and new assertions on `inherits` replace it.
- **The new scenario's exit code:** `returncode == 1` in `batches_handlers_size.py` matches the existing `batches_handlers_layout.py` handler.
- **The code map:** it has rows for the new Python files and the changed concerns.
- **Size:** the change is under the 1000-line limit.

## Findings

None.
