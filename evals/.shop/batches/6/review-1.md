---
id: review/missingmass.io/shopsystem/evals/batch-6/review-1
kind: review
batch: batch-6
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/470
head: 5ea2b139a55a6600a8aec080ad481c5ad8b479cd
range: a4ab8c0c7720bd07e82a433300b5c4d6b11371ec..5ea2b139a55a6600a8aec080ad481c5ad8b479cd
result: fix-now
---

# batch-6 review 1

## Verdict

The batch builds most of i3's lines, but it builds r21 wrong whenever the shop program's run does not end `done` after a question is asked. It also writes figures that no line asks for. There are two findings to fix and three observations.

## Findings

### f1 Important fix now: a question asked where one is due fails the attempt without its hidden check when the run does not end done
- item: i3
- where: evals/scripts/attempt_graph.py:140
If an agent asks a question and the shop program's answer is anything other than `done`, `judged` returns `failed` before the hidden check runs, whether or not the task calls for a question:

```
if said.get("outcome") != "done":
    why = ...
    return {**end, "end": "failed" if asked else "broken", ...}
```

evaluations#r21 says that an attempt of a task that calls for a question, and that meets the hidden check, is `passed`. The line has no condition on the run's outcome. The module docstring treats a run refused with a question as one with an end to judge (it calls only one "refused with no question asked" `broken`). I checked how the shop program handles a question. In `shopfloor/plugin/scripts/batch_route_build.py:155-175`, a build, repair or correction refused with `open question` parks the item. A one-item task's batch can therefore end with its only item parked, so the run need not end `done`. In that case this attempt is never given to its check and is counted `not passed`. The report then also tells it as "asked where a question is due, though the check failed", which the check never said.

The scenario's stand-in always answers `done` (evaluation_world's SHOP), so this path is not tested.

Fix: where `asked` and `attempt.task.question_due` are both true, run the hidden check (with the reply's outcome and question) whatever the run's outcome is. Add a test where the stand-in refuses after a question.

### f2 Minor fix now: run_log keeps denials, reviews and repairs in every attempt, and no line asks for them
- item: i3
- where: evals/scripts/run_log.py:93
`figures` writes `denials`, `reviews` and `repairs` into every attempt's end, so they appear in `attempts/*.json` and in the report's JSON record. No line of i3 asks for them. The capability has no Implementation section that gives them, and `report.py` reads none of them. i3's own notes say so: "The counts of denials, reviews and repairs (f2's last bullet) have no line here."

Fix: drop the three keys, along with `REVIEW` and `REPAIRS`. If they are wanted, give them a requirement line first.

### f3 Minor observation: a killed agent is inferred from a missing cost, not from its ending
- item: i3
- where: evals/scripts/run_log.py:83
`killed` counts any agent node run with no cost and an outcome other than `done` at the task's budget. That includes an agent that ended on its own with an error and reported no cost, for example a provider error that writes no result. i3's notes asked to narrow the trigger to an agent process whose ending is `killed`. The run log has no such field, so the inference still overcounts that case. It never undercounts, so a spend is not told too low. Nothing holds the merge here.

### f4 Minor observation: any refusal of `work batch run` that names no graph run is told as a missing toolchain
- item: i3
- where: evals/scripts/attempt_graph.py:54
Every refusal without `graph run` in its content raises "does not run … for want of its toolchain", even when the shop program refused for another reason, such as an unknown batch or a stale plugin version. The errors it names are still printed, so the cause is visible, but the wording misleads. Reproduction: have the stand-in refuse `work batch run` with `{"reason": "no such batch"}`. The evaluation is refused as a toolchain it misses.

### f5 Minor observation: the change is over the size limit, and spec decisions --check fails at base and head alike
- item: i3
- where: -
`## Size` gives 19 files, +1855 -18, against a limit of 1000 changed lines. All of it is i3's move of run.py, prepare.py, attempt_graph.py, run_log.py and their tests. `shop spec decisions --check` reports `failed` at `Head:` and also at the base, so that failure is not the batch's. Because of it, the decisions index is not checked by this run.
