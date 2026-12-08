---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-297/review-1
kind: review
batch: batch-297
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/319
head: dd81df9daa8bae893fefecab0a4a99cad3f8216e
range: 3352e4cf1d7b5a0a03537bc05fcd836542f8f68a..dd81df9daa8bae893fefecab0a4a99cad3f8216e
result: clean
---

# batch-297 review 1

## Verdict

The batch builds both items, i1277 (graphs r43 and r44) and i1278 (graphs r45). I found nothing to fix now; there is one observation.

- **r43:** `spec_program.untaken` runs inside `program` once the graph declaration's operation is set. It refuses with `shared referent the operation does not take` and names the requirement and the kind of its shared referent.
- **r44:** the program's `main` calls `spec_program_runtime.requested` before any node runs. It prints `{"outcome": "refused", "errors": [...]}` naming the requirement and the kind.
- **r45:** `form` now requires `supplies` to be a non-empty list, so a read binding with no `supplies` or `supplies = []` is refused naming its line.

The rest checks out:

- The new scenarios are the ones `features generate --check` expects.
- The new handler file `tests/scenarios/graphs_handlers_wrapped_program_run.py` has its row in the code map, and the rows of the changed files are updated.
- All runs passed, the size check included, and the change is within the size limit.
- The one test rewritten, in `test_spec_program_runtime.py`, used to expect a request naming no note to end the run; it now expects a refusal. That is the behaviour r44 replaces, not a weakened test.
- No judgement decision is broken. The refusals leave by the response's outcome, not an exit code (0156), and the new service, operation, relations and verbs are named in domain words (0182).

## Findings

### f1 Minor observation: a shared referent of a sub-kind passes the compile check but has to be named by its own kind at run time
- item: i1277
- where: plugin/scripts/spec_program.py:214
`takes` counts the referent's kind as taken when the operation has a parameter of any kind it is a kind of. For example, a `memo` referent (a `kind of note`) is taken by `notes.archive(note)`. At run time, `requested` and `seeded` look the referent up only under its own kind, `inputs["memo"]`. So a run whose `--inputs` names the thing by the operation's parameter kind, `{"note": "n1"}`, is refused under r44 even though the compile accepted it.

Reproduction, from what I read: `test_an_operation_takes_a_shared_referent_of_its_parameter_s_kind_or_a_kind_of_it` asserts `takes(model, "notes.archive", "memo")`. `spec_program_runtime.requested` reads `inputs.get(b["kind"])` with `b["kind"] == "memo"`.

No line covers sub-kinds and no fixture declares one today. A possible fix is to look the referent up by its kind and then each kind it is a kind of.
