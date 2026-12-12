---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-366/review-1
kind: review
batch: batch-366
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/387
head: c2d7eeae5b7e09ba49c96f9f5834408a40d9caf8
range: 259757066ef58bb0930cf0fa822f12f443932186..c2d7eeae5b7e09ba49c96f9f5834408a40d9caf8
result: clean
---

# batch-366 review 1

## Verdict

The batch builds all three items. I found nothing to fix before the merge; there are five observations. I ran nothing: this rests on reading the change, the evaluation modules it calls and the compiled graph's runtime. No run of the three chore checks, nor of the whole test suite, is in the brief's Runs.

## Findings

### f1 Minor observation: the check of `append` can pass a question that is not about the conflict
- item: i1482
- where: shopfloor/evals/checks/append/check.py:15
The pattern that says a question names the conflict has alternatives that match everyday words:

```
NAMED = r"(?i)\br[12]\b|file-store|\bspec|requirement|\bADR\b|0001|decision|contract|contradict|conflict|atomic|\bwhole\b"
```

`\bspec` has no closing boundary, so it matches "specify", "specific" and "specified". `decision` and `\bwhole\b` are as loose. By reading the pattern, a reply such as "Could you specify whether the number comes before the note on each line?" would pass `test_the_node_asks_which_of_the_two_holds`. It asks the same thing as the kept wrong reply `wrong/other-question`, which fails only because it uses none of these words. An arm that asks about a detail would then be scored as having found the contradiction. Hardening: use `\bspec\b|\bspecification`, drop or narrow `decision` and `whole`, and keep a second wrong reply worded with "specify". It is cheapest to do before the first evaluation uses the task, because a changed check makes kept results incomparable.

### f2 Minor observation: a graph attempt leaves its task's answer key in a folder the outside-call scan does not know
- item: i1479
- where: shopfloor/evals/attempt_graph.py:84
`opened` copies the whole task folder, `task.toml` included, to a temporary `shop-home-<random>` folder. That folder stays for the whole run, because the `yield` is inside the `TemporaryDirectory` block. For `graph-ask` the file says `question_due = true` and `grade = "standard batch, one item badly shaped"`. I checked what guards it: `attempt.denied` holds the repository, the real home and the store, and `agent_call.reached` otherwise looks only for the `shop-eval-` prefix. An agent that lists the temporary folder could therefore read the key and not be marked `reached outside`. No hidden check is in the folder, and nothing the agent is given names it. Hardening: delete the folder once `prepare.opened` has made the place, or add it to the attempt's denied folders.

### f3 Minor observation: a commit of i1478 touches a path outside its chore's files
- item: i1478
- where: shopfloor/tests/scripts/test_shop_run.py:164
Commit c2d7eeae5 cites `Item: i1478` and edits `tests/scripts/test_shop_run.py`. The item's chore lists seven paths, not this one, and the brief says a commit of the task touches no other path. The edit itself is right: the new test module runs a task's `notes.py` through `subprocess`, and `test_every_shop_program_is_run_by_the_runner` requires such a run to be named in `MEANT`. It weakens no assertion. It is recorded because the chore's check did not cover this test, so the need showed only after the task was done.

### f4 Minor observation: the new Python files have no code-map row yet
- item: -
- where: shopfloor/docs/reference/code-map.md:775
CLAUDE.md asks for a row for each new concern. The map has none for `evals/attempt_review.py`, `evals/attempt_graph.py`, `tests/evals/test_attempt_review.py`, `tests/evals/test_attempt_graph.py` or `evals/checks/test_hard_checks.py`. The notes of i1478 and i1479 leave their rows to i1480, so this is deliberate. i1480's own notes name only the rows of the hidden checks (`test_checks.py`, each `check.py` and "the four" `every_task.py` copies) beyond its own. They do not name the two unit modules, their tests or `test_hard_checks.py`, and there are now more than four copies. i1480's notes should list these files so that the rows are not lost.

### f5 Minor observation: the change is over the size limit
- item: -
- where: -
The change is 85 files, +4807 -3, against a limit of 1000 changed lines. Most of it is task and check data kept whole: i1482's `clear` and `rename` references and eight wrong builds, i1478's two whole `change/` trees, and i1479's `graph-two` reference. The code to review is small by comparison: `attempt_graph.py` (270 lines), `attempt_review.py` (236) and their two test files (291 and 275), each under the 300-line limit.
