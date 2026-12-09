---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-315/review-1
kind: review
batch: batch-315
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/337
head: c892f4185a27b1fa846e415957105fe678cfccf7
range: 32c64b02b297e10224adfde447bd74ac3af8f745..c892f4185a27b1fa846e415957105fe678cfccf7
result: fix-now
---

# batch-315 review 1

## Verdict

The batch builds the lines of b1185, i1336 and i1341, but three findings need fixing now. The batch's new scenario handler breaks ruff, so `tools check` fails at Head when it passed at the base. `shop features test` breaks decision 0156 on exit codes. i1336's new test file has no row in the code map.

## Findings

### f1 Important fix now: tools check fails at Head on ruff RUF059 in the changelog scenario handlers
- item: b1185
- where: tests/scenarios/batches_handlers_changelog.py:139
`## Runs` shows `tools check --base 32c64b02b` with `Outcome: failed (base: passed)`. Ruff reports one error:
```
tests/scenarios/batches_handlers_changelog.py:139:8: RUF059 Unpacked variable `name` is never used
```
The line is in `then_keeps`, which reads `k, name = parts(step)[-1]` and never uses `name`. The batch's own file is what breaks a check that was clean. Fix: write it as `k, _ = parts(step)[-1]`.

### f2 Important fix now: `shop features test` exits with pytest's code, against decision 0156
- item: i1341
- where: plugin/scripts/features_test.py:20
Decision 0156 (judgement) says every command exits 0 when it ran and gave its response, a failed check included, and 1 only when the program crashed; the outcome carries the meaning. `features_test.run` runs `os.execve` into pytest, so a failing test exits 1 and no outcome line is printed. The new test `test_a_failing_run_exits_as_pytest_does` asserts `returncode == 1`. `test_shop_run.py` gets a `MEANT` exemption so the command can be read "exit for exit". As a result, a new `shop` subcommand reports a failed check as if the program had crashed, and a caller that reads outcomes (decision 0181's shop-ci, or batch done, which reads tests by outcome) finds none. Line r297 only asks that the command hold no variable, so the exit code is not needed to meet it. Fix: run pytest as a subprocess. Print its output and then `outcome: passed` or `outcome: failed` (`broken` when pytest itself errors), and exit 0. Change the test and the `MEANT` entry to match. The other route is to record a design-decision that exempts this command.

### f3 Minor fix now: the new test file has no row in the code map
- item: i1336
- where: docs/reference/code-map.md:646
CLAUDE.md says "A new concern gets a new Python file and a row there". The batch adds `tests/scripts/test_spec_program_runtime_state.py`, but the code map has no row for it. Its siblings `test_spec_program_runtime_fans.py` and `_reads.py` have rows at lines 645-646. The chore's files do not name `docs/reference/code-map.md`, so the task could not add the row. Fix: add that path to the chore with `shop work chore i1336 --file ...`. Then add a row beside line 646: a state atom whose verb's frame has a preposition is evaluated by the roles the frame names (i1336), in the runtime and in a program's source run alone.

### f4 Minor observation: a fix that edits a task's changelog entry after the first review will likely conflict
- item: b1185
- where: plugin/scripts/batch_review.py:171
`gather` deletes each task's entry on the batch branch after `_merge_all`, and the task branch keeps the entry. On the next review, a fix commit on the task branch that changes that same `batch-<n>-t<k>.md` would be merged against the deletion. Git treats that as a modify/delete conflict, so `_merge_all` would refuse the merge. I read `review()` lines 167-171 and `gather`; I did not reproduce it. No line names this case. To make it work, `gather` could take the entry from the task branch again, or the batch-implementer text could say to correct the line in `CHANGELOG.md` during a fix.

### f5 Minor observation: new text still uses the word "program" for a compiled graph
- item: i1336
- where: tests/scripts/test_spec_program_runtime_state.py:1
The new test's docstring says "A langgraph program's state atom", and the test is named `test_a_program_run_takes_the_transition_only_while_its_precondition_holds`. The item's own title starts "A program evaluates a state atom...". The changelog entry says "A run of a graph compiled with `--target langgraph`" instead. Here the batch follows the existing module names (`spec_program_runtime`, `spec_program_source`), so the term is not this batch's to retire. A rename would need its own item, and a design-decision naming the replacement term (decision 0189 speaks of a graph's run through the graph runner).
