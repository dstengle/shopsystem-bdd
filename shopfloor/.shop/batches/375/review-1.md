---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-375/review-1
kind: review
batch: batch-375
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/396
head: 25a96112a9c2dff231733e3a4e91ecfb54aab759
range: fc7d45d273fdb1f3f528c5521f50dfdcc0d04064..25a96112a9c2dff231733e3a4e91ecfb54aab759
result: clean
---

# batch-375 review 1

## Verdict

The batch builds all seven lines of i1510. It changes the words and the refusal reason, and no other behaviour. No finding holds the merge; three minor observations follow.

## Findings

### f1 Minor observation: i1464 still holds the retired reason in its model lines
- item: i1510
- where: shopfloor/.shop/backlog/i1464.md:66
The risk checked was another open item putting the old word back. A search of the worktree finds `retired command` on this line of i1464. i1510's own notes say i1464 restates the finish operation with the reason `changelog entry mentioning a retired command`, so laying it after this batch would restore that reason in `spec/modules/execution.md`, against batches r437 and r432. The change under review is right as it stands. Fix: restate i1464's finish operation with `changelog entry mentioning a retired name` before it is batched.

### f2 Minor observation: two user documents still say "test command"
- item: i1510
- where: shopfloor/plugin/docs/recipes.md:719
The recipe says "a different test command" of the `[batch] tests` setting, and `plugin/docs/reference/commands.md:1501` has an example observation that says "names no test command". Both mean what the vocabulary now calls a test invocation. No line of the batch asks for the documents to change and nothing reads these words, so it is wording only. Fix: say "test invocation" in both when the rest of i1447 is done.

### f3 Minor observation: the runs given hold no pytest run of the changed scenarios
- item: -
- where: -
The brief's `## Runs` holds the size, lint, feature generation, bindings and decision checks, all passed, but no run of the scenarios of batches r427, r432, r434, r435, r436, r437 and items r134. I read their handlers against the generated steps: the terms, group tags and reason match, and the assertions are those of the retired scenarios with the words changed, none removed or loosened. That they pass was not seen here; it rests on the finish and submit of the batch.
