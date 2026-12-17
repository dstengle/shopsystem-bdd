---
id: review/missingmass.io/shopsystem/messaging/batch-17/review-2
kind: review
batch: batch-17
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/496
head: c432b9afc737ce9cf1c0ea326600ac5b1d74aa75
range: 6aa45d01788e9685c27a59bcede6ea3df05b9978..c432b9afc737ce9cf1c0ea326600ac5b1d74aa75
result: clean
---

# batch-17 review 2

## Verdict

Commit 655cdd506 fixes f1. A checkpoint now counts only when its run kept no answer to that message or a later one. The new test reproduces the finding's case and checks that the earlier turn stays `ended` with no partial work. There is no new `fix now` finding; one hardening observation is below.

## Findings

### f3 Minor observation: a run that finishes without answering still marks its earlier turn interrupted
- item: i16
- where: scripts/handoff.py:108
`_answered` tells a run that answered apart from one that did not. It does not tell a run that was lost apart from one that ended cleanly with `runs.finish` without answering. Take a run that calls `runs.checkpoint(run, work=...)` on message 1 and then `runs.finish(run)`, with no `runs.answer`. `finish` clears the conversation's current run, so the next `start` has `previous=None` and nothing marks that run as lost. Even so, `_turns` keeps its checkpoint, because the run's log holds no `response`. If the person then sent message 2, message 1 is set `interrupted` and its work goes into `partial`. That goes against the vocabulary's "The turn's run was lost before its work was done".

I verified this by reading `runs.finish` (scripts/runs.py:195-200), `runs.start` (scripts/runs.py:146-160) and `runs.responses` (scripts/runs.py:211-214). No client finishes a run without answering today, so this is hardening. One fix would be to keep a `finished` mark in the run's folder and count only runs without one.

## Earlier findings
- f1: fixed
