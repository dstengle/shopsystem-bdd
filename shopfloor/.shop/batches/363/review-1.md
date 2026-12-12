---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-363/review-1
kind: review
batch: batch-363
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/384
head: cbb81b2da8676cf40c1a1c07ce04581d6800dab2
range: f57d09e3917e6be8c02d55706b4df7aa56843ddd..cbb81b2da8676cf40c1a1c07ce04581d6800dab2
result: clean
---

# batch-363 review 1

## Verdict

The batch builds its three items. r394 and r395 split a resumed batch whose tasks are all done between the submit and the corrections. r396 to r398 give each running task exactly one request, read through the same queries as the poll. The sample, tasks and hidden checks match what i1477 asks. I read `test_checks.py` but did not run it, and `## Runs` shows no run of it. No test is removed or weakened, and no given check failed. There is nothing to fix before the merge, only three observations.

## Findings

### f1 Minor observation: the change is over the size limit
- item: i1477
- where: -
The range changes 99 files, +3576 -224, against a limit of 1000 changed lines. Most of it is i1477: the copied sample product under `evals/sample`, the reference solutions under `evals/checks/<task>/reference`, and four identical copies of `every_task.py`. i1483 and i1484 are small beside it, and much of their size is generated features and the grammar corpus.

### f2 Minor observation: a running task amended twice and not built is built, where the lines read literally say finish
- item: i1484
- where: shopfloor/plugin/scripts/batch_route_resume.py:49
Risk looked at: whether r396, r397 and r398 cover every state of a running task as the code does. r396 asks for "exactly one kept change that cites the item" beside an amendment. A task whose branch holds two amendments and no build has two such kept changes. Read literally, r396 does not hold, and r397 ("holds a kept change that cites the item") asks for the finish.

`build_amended` takes any number of amendments (`amended` is an `any`, and `built` ignores them all), so the code asks for the build. That is the sensible result, since an amendment builds nothing, and it matches the code of `work batch next`. The poll's own line r150 has the same wording. The gap is in the lines' wording, not in the behaviour. A later item could reword r150 and r396 as "holds no kept change that cites the item and is not an amendment".

### f3 Minor observation: the code map has no row for the hidden checks' Python files
- item: i1477
- where: shopfloor/docs/reference/code-map.md:765
The map has rows for the harness (`evals/prepare.py`, `evals/attempt_node.py` and others), but none for `evals/checks/test_checks.py`, `evals/checks/<task>/check.py`, `evals/checks/<task>/every_task.py` or the sample. `CLAUDE.md` says a new concern gets a new Python file and a row there. The map's stated scope is `plugin/scripts/` and `tests/`, and the chore's `Files:` bars its commits from touching the map, so the task could not add the row itself. A later change should add one, saying that the four `every_task.py` copies are kept identical on purpose and are held so by `test_checks.py`.
