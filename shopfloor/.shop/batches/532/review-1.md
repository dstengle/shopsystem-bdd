---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-532/review-1
kind: review
batch: batch-532
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/579
head: 5089de804e813d271fcadc16f772525de2d9b84d
range: da5867a47fc96f961faefcf20fb3ed985b802be5..5089de804e813d271fcadc16f772525de2d9b84d
result: fix-now
---

# batch-532 review 1

## Verdict

The batch builds the lines of both items. There is one finding to fix: a generator that fails now hides the refusals that batches#r526 and reviews#r37 require.

## Findings

### f1 Important fix now: a specification the generator cannot write is refused with no reason, before the rule check that names it
- item: b893
- where: shopfloor/plugin/scripts/batch_features.py:31
`_rewritten` raises a plain `Refused`, with no `reason` and no `names`, when the workspace's own generator does not run to its end. It runs before every other check. At a finish, `batch_features.finishing` wraps `_done`, so `checked` and `batch_finish.held` never start. At a submit, `batch_features.keep` comes before `batch_scenarioless.check` and `batch_violations.check`.

The risk I checked was whether a specification that violates a rule also makes the generator fail. It does. `features_generate.refused` raises `GenerateError` for any requirement that does not parse, and the same requirement violates `v_p1` in `model.lp` (`v_p1(Q, Why) :- unparsed(Q, Why)`). A given line that does not parse (`v_p3`) and a derived requirement that does not parse (`v_derived_unparsed`) do the same.

In a workspace that holds its own generator, which is this repository and the case b893 is for, this gives wrong answers:
- batches#r526 wants the finish refused naming the rule, the violation detail and the `specification violating a rule` reason. The finish now says only that the generator does not write its features, with no reason.
- batches#r504 repairs the task on that reason. `batch_route_build` matches the repair by reason, so the task is no longer repaired. A task that changes the grammar so that a line stops parsing is the likely case.
- reviews#r37 wants the submit refused naming the rule and the violation detail. It now names neither.
- The finish also no longer reports the other failed checks together with this one, as `held` is there to do.

The tests do not show it: `test_a_generator_that_fails_is_refused_changing_nothing` uses a generator that is broken in itself, and the scenarios' stand-in generator never refuses.

Fix: do not let a generator failure pre-empt the checks. For example, at a finish keep no commit when the generator fails and run the checks, then raise the generator's refusal only when none of them refused. At a submit, run the rule check first when the generator fails. Add a test with a requirement that does not parse in a workspace holding its own generator, asserting the `specification violating a rule` reason at the finish and the rule's name at the submit.

### f2 Minor observation: a failure kept on a commit that is then taken back can never read `same commit` from a later finish or submit
- item: b1196
- where: shopfloor/plugin/scripts/batch_failures.py:87
`keep` records the workspace's HEAD. When a finish wrote features again, that HEAD is the commit `batch_features.keeping` resets away once the finish is refused. The next finish of the unchanged task makes the commit anew, normally with another sha because its date differs. A flaky test that then passes is listed as `another commit`, though the content is the same, and the listed commit is on no branch. A refused submit that is put back and merged again has the same effect, so there `same commit` comes only from the run alone in the same submit. The lines hold as worded, but the figure undercounts flaky tests, which is what b1196 wants to trace. Comparing the commits' trees as well as their shas would settle it.

### f3 Minor observation: a test skipped in a run of named tests is kept as a later pass
- item: b1196
- where: shopfloor/plugin/scripts/batch_failures.py:100
When a run of named tests holds, `watched` adds every id it was given to the passed tests, even when the pytest plugin's report was written and does not list them. pytest exits 0 when a named test is skipped or is an expected failure, so such a test is recorded as passed on that commit. I read this in the code and did not run it. Using the ids given only when no report file was written would keep the fallback for a `[batch] tests` without the plugin.

### f4 Minor observation: the new test file test_batch_features.py has no row in the code map
- item: b893
- where: shopfloor/docs/reference/code-map.md:1033
`CLAUDE.md` says a new concern gets a new Python file and a row in the code map, which covers `shopfloor/tests/` too. The change adds rows for the other new files, `tests/scripts/test_batch_failures.py` among them, but none for `tests/scripts/test_batch_features.py`. A search of the map for that name finds nothing. Fix: add its row beside this one.

### f5 Minor observation: the change is over the size limit
- item: -
- where: -
The range changes 43 files, +1708 -68, against a limit of 1500 changed lines. b1196 makes most of it: `batch_failures.py`, `batch_route_failures.py`, two scenario handler files, `test_batch_failures.py` and seven of the thirteen requirement lines' features and corpus blocks or more. b893 adds `batch_features.py`, `batches_handlers_rewritten.py` and `test_batch_features.py`.
