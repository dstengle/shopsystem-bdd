---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-534/review-1
kind: review
batch: batch-534
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/582
head: ee07b5b1e5da7e22ac6aed528cb5d891bfec0624
range: c55b03a027413ae11a94e0d0d67387d5716df2d4..ee07b5b1e5da7e22ac6aed528cb5d891bfec0624
result: clean
---

# batch-534 review 1

## Verdict

The batch builds the requirement lines of both items, and no check in the brief's runs fails. I found nothing to fix before the merge. The observations are edges of the new settling step, two judgement decisions the change strains, and the size.

## Findings

### f1 Important observation: a settler's amendment can reopen a finished dependent task that the run never finishes again
- item: i1815
- where: shopfloor/plugin/agents/question-settler.md:21
The risk was what `work batch amend` does to other tasks while the graph is running. I read this in the code and did not run it.

- `amend` in `batch_amend.py` sets every `done` task that depends on the amended item back to `running` (`reopened`, from `_followed`).
- Tasks are built side by side. `_buildable` in `batch_route_resume.py` does not hold back a dependent item, so a dependent can already be `done` when the settler amends the item it depends on.
- No routing decision makes a request for the reopened task. When the repaired task finishes, `_submit` finds a task that is not done and returns nothing.
- `ended` in `langgraph_runtime.py` then refuses the run for ending with no exit. A resumed run recovers, because r397 finishes the reopened task.

A second case has the same cause. While the dependent task is still being built, `_followed` refuses the amendment because that task's worktree has uncommitted changes. The settler's definition covers uncommitted changes only in its own task's workspace.

Fix, in an item of its own: have the settle's routing also finish the tasks the amendment reopened, and tell the settler what to do when a dependent's workspace is dirty.

### f2 Minor observation: a settler that breaks, or refuses with no reason, stops the whole run instead of parking the item
- item: i1815
- where: shopfloor/plugin/scripts/langgraph_reply.py:17
r542 parks the item when the settler's outcome is `failed`, and that is built. Two nearby endings are not covered:

- A settler that times out, or whose final result is an error, gets the outcome `broken` from `run_agent`. No decision leaving `settlers.settle` takes it.
- The reply schema requires only `outcome`, so `refused` with no `reason` is a valid reply. It matches neither r538 nor r540.

In both cases `work batch route` refuses the node run, and the run ends refused for every task. A broken implementer ends the run in the same way today, so this is consistent with the other nodes. It does go against the item's aim that a question should not cost the batch.

Fix: require a reason when the outcome is `refused`, and consider a line that parks the item when the settler breaks.

### f3 Minor observation: the skill says the question and answer are kept on the item, but names no command that keeps them
- item: i1815
- where: shopfloor/plugin/skills/building-a-batch/SKILL.md:33
Step 5 tells a session driving a batch by hand to dispatch `question-settler`, and says the question and its answer "are kept in the item's notes". Nothing on that path keeps them:

- The agent's definition tells the settler not to write them, because "the batch's run keeps the question and your answer".
- `work annotate` refuses an `in-batch` item (`OPEN` in `backlog_note.py`).
- Only `work batch route --from settlers.settle --open-question ...` writes the note, and the step does not mention it.

Without the note, a later routed run would not see that the task already has an answer. Fix: name that route command in the step.

### f4 Minor observation: the settler's node is granted python3 and git, which decision 0201 keeps for other nodes
- item: i1815
- where: shopfloor/spec/adapters/graph.toml:122
Decision 0201 (a program's agents may run read-only search and slice tools) says only the nodes that build, repair, correct or look at a task also hold `Bash(python3:*)` and `Bash(git:*)`. The settler's node holds both.

It needs python3 for `shop work`, and the designer nodes already hold the same grants, so the decision's text is behind the practice. The effect is that r547 (no other item, specification or workspace file changed) rests on the agent's instructions. Either tool can write a file, and the r547 scenario checks only that Edit and Write are absent.

Fix: supersede 0201 with a decision that names the settler and designer nodes.

### f5 Minor observation: the settler's role is kept out of the contract to suit an older plugin
- item: i1815
- where: shopfloor/spec/adapters/graph.toml:117
The comment says the role is not named because "a plugin from before that role refuses a contract that names it". `AGENT_ROLES` in `agent_models.py` exists to supply the role in its place. Every other agent node of `batches.run` names its role in the contract.

This is a compatibility path of the kind decision 0097 (no compatibility path while alpha) rules out, and it leaves two places that can give a node its role. The reason is practical: the plugin running this batch has to read the branch's contract.

Fix, once a plugin with the role is released: name `role = "settler"` in the node binding and remove `AGENT_ROLES`.

### f6 Minor observation: a settler's answer reaches the implementer with its line breaks removed
- item: i1815
- where: shopfloor/plugin/scripts/batch_route_settle.py:45
`said` collapses all whitespace in the answer to single spaces. The item's note needs one line, but `repair_settled` uses the same value for the repair request. An answer that holds a list, a code block or several requirement lines therefore arrives in the implementer's prompt as one run-on line.

Fix: collapse the text only when writing the note, and pass the answer unchanged to the repair.

### f7 Minor observation: no line says which activity a settler's cost counts under
- item: i1815
- where: shopfloor/plugin/scripts/measure_batch_graph.py:17
The change counts `settlers.settle` as `implementing`. Measurement r18 to r20 name only a build, a repair and a look at a failure for that activity, and the vocabulary's entry for `implementing` says the same. Some role is sensible, since r23 wants no node run counted as a digression, but the choice of activity is unstated. I found no test that covers this mapping.

Fix: add a measurement line for the settle operation, with its scenario.

### f8 Minor observation: the change is over the size limit
- item: i1815
- where: -
The range changes 1518 lines (+1313 -205) in 53 files, against a limit of 1500. i1815 makes most of it: its generated feature and corpus, `batch_route_settle.py`, `batches_handlers_open_question.py` and `test_batch_route_settle.py`. i1462 is a small part.
