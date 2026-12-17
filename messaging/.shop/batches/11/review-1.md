---
id: review/missingmass.io/shopsystem/messaging/batch-11/review-1
kind: review
batch: batch-11
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/490
head: f719c443cac98323c620c9f6bd1a0de9908e18d9
range: 2bd7229feb92f4062c21d97d922a9881e1305143..f719c443cac98323c620c9f6bd1a0de9908e18d9
result: clean
---

# batch-11 review 1

## Verdict

The batch builds all eight of i15's lines (r10, r11, r12, r13, r14, r16, r17 and r18). The runs pass at Head and at the base, and every Python file is within the 300-line limit. The scenarios and steps that were removed are only those of the retired r4 and r6, and the new scenarios r10 and r17 replace them. There is nothing to fix now, and there are four observations.

## Findings

### f1 Minor observation: a node's answer can now crash after the answer is written
- item: i15
- where: messaging/scripts/runs.py:223
`answer` now calls `checkpoint` after `store.add` and `log`. `checkpoints.keep` then runs `git check-ref-format --branch` on the conversation's branch (messaging/scripts/checkpoints.py:52) and `git init` when no repository is found. Either one raises `RuntimeError` when git fails. Examples: a conversation whose branch was set to a name git does not accept (`store.set_branch` takes any text), or a host with no `git`. In those cases the answer is already in the conversation and the log, but `answer` raises. Its caller cannot tell whether the message was answered, and the watcher may answer it again. Reproduction: give a conversation the branch `my branch`, start a run on it and call `runs.answer`. Hardening: check the branch name before the answer is written, or keep the checkpoint failure from undoing a done answer.

### f2 Minor observation: keeping a checkpoint makes a git repository, and gives the conversation a branch, when there is none
- item: i15
- where: messaging/scripts/checkpoints.py:38
When the run's repository is not inside a git repository, `_repository` runs `git init` in that folder, which is the context's folder or a participant's repository. Also, `runs.checkpoint` (messaging/scripts/runs.py:234) writes `conversations/<id>` as the conversation's branch when it has none, but no git branch of that name is created. A later r10 restart then returns that name as "the branch of the conversation". No line asks for either effect. The generated r17 scenario does need the conversation to have a branch after the answer, and today every real run's repository is a git repository. So this is recorded and does not hold the merge.

### f3 Minor observation: the first message, key outcomes and partial work are clipped when they alone overflow the budget
- item: i15
- where: messaging/scripts/handoff.py:117
r11, r13 and r14 say a handoff "always holds" these. r10 says the handoff fits the budget. When both cannot hold, `of` cuts each text to an equal share of the budget and lists the first message among the references to read on demand. `test_what_a_handoff_always_holds_is_clipped_to_a_share_of_the_budget_when_it_alone_overflows` asserts exactly this. It is a reasonable way to settle the conflict, but no line or design-decision records the choice. When there are more must-hold texts than budget tokens, `share` is 0 and every outcome is cut to an empty string. A design-decision or a line on which requirement wins would settle it.

### f4 Minor observation: partial work kept by an earlier lost run drops out of the handoff
- item: i15
- where: messaging/scripts/handoff.py:102
`_turns` reads partial work only from the checkpoints of the run that was lost last (`of_run(..., lost)`). Take this sequence: run A keeps partial work for the last turn and is lost; run B is started and is lost before keeping any checkpoint; run C is started. C's handoff then holds no partial work, although A's checkpoint for that same turn is still on the branch. The work can still be reached through `Started.checkpoints`, which r10 returns, but r13 asks the handoff itself to hold it. Hardening: gather the partial work of every run's checkpoint whose `message` is the interrupted turn's number.
