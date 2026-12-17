---
id: review/missingmass.io/shopsystem/messaging/batch-17/review-1
kind: review
batch: batch-17
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/496
head: 6aa45d01788e9685c27a59bcede6ea3df05b9978
range: 973e4c010f0a479f5be21b49586fa65749df9a18..6aa45d01788e9685c27a59bcede6ea3df05b9978
result: fix-now
---

# batch-17 review 1

## Verdict

The batch binds the four scenarios r11 to r14 and widens the handoff so it holds the partial work of more than one interrupted turn. There is one finding to fix: for an earlier turn, the new loop sets the status `interrupted` without checking that the run that marked the work was lost.

## Findings

### f1 Important fix now: an earlier turn is set interrupted whatever became of the run that marked its work
- item: i16
- where: scripts/handoff.py:107
The vocabulary defines `interrupted` as "The turn's run was lost before its work was done" (spec/vocabulary/conversations.md:107). The module docstring and `_turns`' docstring say the same: "on which a run marked partial work in a checkpoint and was lost before answering". The loop does not do this for a turn that is not the last. It takes every checkpoint with work on the branch, from any run, keeps only those whose `message` is the turn's number, and sets the turn `interrupted` whenever one exists and no agent message comes right after the turn. It never checks that the run which kept the checkpoint was lost.

Reproduction from the code:
1. The person sends message 1.
2. Run R starts and calls `runs.checkpoint(R, work=...)`, which is kept with `message=1`.
3. The person sends message 2 while R is still running.
4. R answers, and `runs.answer` answers the last message, number 2. R then finishes.
5. A later run starts. Its handoff marks message 1 `interrupted` and puts R's partial work into `partial`, though R was never lost and answered the person.

The result is a wrong turn status, and stale partial work takes up the handoff's budget. The budget is split evenly between the first message, the outcomes and the partial work when they overflow it.

The r13 scenario does not catch this because `interrupted_handoff` adds no agent answers and marks every turn interrupted. Fix: count an earlier turn's checkpoints only when they come from a run that was lost on it. For example, keep only checkpoints whose run is not followed by an answer in its log, or whose run was retired as lost by a later `start`, since `status()` alone cannot tell a finished run from a lost one. Then add a case to the scenario's steps where a run checkpoints one message and answers a later one, and assert the earlier turn stays `ended`.

### f2 Minor observation: r11's step never checks that one handoff holds both first messages
- item: -
- where: tests/scenarios/test_runs.py:269
The scenario says `the handoff h1 holds the first message f1` and `... f2`. `holds_first` builds a new conversation and handoff for each first message through `handoff_of(rw, h, first=f)`. It ignores `h` and the `firsts` list that `has_part` collects. Each step passes, but no single handoff is checked against the line's "every first message". The docstring's explanation is sound, since a conversation has one first message, so this only records that the scenario's wording is weaker than its binding.
