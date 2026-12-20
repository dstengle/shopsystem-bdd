---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-497/review-1
kind: review
batch: batch-497
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/542
head: e5a6b93187b5a60aae8559084b2438b083d6620a
range: c22a707482a0190ce9b72005c151da48e5bffda4..e5a6b93187b5a60aae8559084b2438b083d6620a
result: fix-now
---

# batch-497 review 1

## Verdict

Both items are built: `finish` lets through only a `v_s3` group that another item of the batch holds and the task's own does not, and building-a-batch step 7 follows decision 0226. There is one finding to fix: the live line batches#r505 still requires the refusal that batches#r516 forbids.

## Findings

### f1 Important fix now: r516 contradicts r505, which is still in force
- item: i1758
- where: shopfloor/spec/capabilities/batches.md:746
The new line r516 says that a finish sets the task to `done` while a group in its workspace violates `v_s3` and another item of the batch holds that group. r505, at line 712 of the same file, is live and not retired. It says that while the specification of the task's workspace "holds a violation of a rule", a session's finish is refused.

A `v_s3` violation is a violation of a rule, so in r516's state both lines apply and ask for opposite responses. The code now goes against r505 there: `batch_violations.finish` drops the `v_s3` row and raises nothing.

Decision 0085 (requirements-retired-never-edited) rules this out: "no requirement overrides or edits another". Its rejected alternative is a later line that overrides an earlier one, because "two lines then hold for the same case and the reader must know which wins". The r505 scenario does not show the clash, since it uses a violation of another rule.

i1713 made the same kind of change the right way: to except `v_graph_unbound` from the readiness refusal, it retired items#r175 for a narrower line.

Fix: on i1758, retire r505 for a new line that refuses every violation except a `v_s3` violation of a requirement group that another item in the batch holds. Keep r516 and r517. Then regenerate the feature, and move the citations of r505 in `batch_violations.py`, `batch_tasks.py`, `readiness_bar.py`, the test docstrings and the code map to the new id.

### f2 Minor observation: a refusal over more than three groups does not name them all
- item: i1758
- where: shopfloor/plugin/scripts/batch_violations.py:64
r517 says the refusal names the requirement group. The risk I checked was whether every one of the task's own groups is named. `said` prints only the first `SHOWN = 3` details of a rule, then "and N more", and the refusal's `names` holds only `rule:v_s3`. By reading, a task whose own item has four groups with no scenario is refused without the fourth being named. The truncation was there before this batch, and the message points to `shop spec check`, which lists them. A fix would add each group in `own` to `names`, as `batch_scenarioless.check` does.

### f3 Minor observation: other texts still cite 0225 or ask for the look before the merge
- item: i1757
- where: -
Step 7 now cites decision 0226, but the superseded 0225 is still cited in `plugin/scripts/batch_driver.py:191`, which is text the driver's brief prints, and in the docstring of `plugin/scripts/batch_close.py:5`.

`plugin/skills/reviewing-an-interface/SKILL.md` also still makes "Look before the merge" step 1 "for every batch that changes what is drawn", says to fix a defect before the merge, and answers "The tests and the review are clean, merge it" with "look first". A session that loads both skills gets two different instructions.

The chore's file list allows only building-a-batch, and the item's note leaves the look untouched, so this is outside the batch. It is worth an item of its own.
