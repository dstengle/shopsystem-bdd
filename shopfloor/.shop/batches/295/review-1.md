---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-295/review-1
kind: review
batch: batch-295
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/317
head: 34fca426d2fe6dc65b3731963b378a2f2ce138c6
range: e98b0677f452e57985ce3a9960d2017e0e84f2e5..34fca426d2fe6dc65b3731963b378a2f2ce138c6
result: clean
---

# batch-295 review 1

## Verdict

The batch builds i1266's two lines. `work batch run` now ends `done` once the batch stops at `awaiting-merge`, after its review is concluded with no `fix now` finding (r275). It ends `refused` (`batch abandoned`, naming the batch) once the batch stops `abandoned` (r276). While the batch builds or is in review it still returns the batch step. Every run in the brief passed at Head and at base. The scenarios are what `features generate` writes, and the code map has a row for the new test file. The model line matches the item's `run(batch) by the person` line. There is nothing to fix; one test rewrite is recorded as an observation.

## Findings

### f1 Minor observation: the no-requester refusal test now names a different operation
- item: i1266
- where: tests/scripts/test_spec_steps4_response_request.py:57
The test used to check that a line answering `batches.run`, with no requester given, was refused naming `batches.run`. The model now says `run(batch) by the person`, so `batches.run` has a requester. The test therefore swaps the roles: it gives `batches.run` a requester and expects the refusal to name `batches.abandon`. The behaviour it checks (a request answered with no requester is refused, naming its operation) is still covered, so the test is not weakened. The assertion does now rest on `batches.abandon` having no `by` actor in `spec/modules/execution.md`. If a later model change gives `batches.abandon` an actor, this test will break for the same reason the old one did. A fixture-only operation would make it independent of the model.
