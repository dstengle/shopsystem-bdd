---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-242/review-1
kind: review
batch: batch-242
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/264
head: 636ad14a44a57c588815b6a9fc403ea590fbc8f9
range: 5d37abec923b9a274fa3533d9600d2967e45e092..636ad14a44a57c588815b6a9fc403ea590fbc8f9
result: clean
---

# batch-242 review 1

## Verdict

The batch builds b1158. `plugin/workflows/batch.js` begins with a pure literal `meta`. It runs `work batch advance --json` through a runner agent, unwraps the envelope's `content`, names both shipped agent types and branches on the four instructions. It never uses `Date.now` or `Math.random`. building-a-batch's step 2 now starts the workflow with the Workflow tool and keeps the agent driver only as the fallback. The test file and the code-map row are as the item's notes ask. Every commit stays inside the chore's files, and all runs pass. Nothing needs fixing now. There are three observations against the judgement decisions and the skill's wording.

## Findings

### f1 Minor observation: a refused finish task goes to an implementer, not to the judging agent decision 0177 names
- item: b1158
- where: plugin/workflows/batch.js:124
Decision 0177 lists "a refused finish task" among the judgement steps that go to "one stronger agent with the step's report". The script sends `finish task` with `refused` to `refusedTask`, a `shopfloor:batch-implementer`. That matches step 5 of the skill ("back to the task's subagent"), so the decision and the code disagree, and one of them should be brought into line. Either route the refusal through `judge`, or record that step 5's routing wins when the decision is next revised.

### f2 Minor observation: the workflow dispatches three agents with no shipped agent type (decision 0176)
- item: b1158
- where: plugin/workflows/batch.js:68
Decision 0176 says no plugin text "dispatches an agent without naming its type". The advance runner (line 68), the reply saver (line 96) and the judge (line 109) pass no `agentType`. The building-a-batch fallback still names `general-purpose` (SKILL.md:22). Decision 0177 asks for a cheap runner and a stronger judging agent, but names no types for them. 0176's scope lists skills, agent definitions and briefs, not workflow scripts. `tests/scripts/test_agent_types.py` reads only those, and its general-purpose test is an `expectedFailure` waiting on b1098. So nothing fails, but the rule's intent is not met. b1098 should give the runner and the judge types of their own and extend the check to `plugin/workflows/`.

### f3 Minor observation: `root` is called "the base checkout", but the script expects the context folder
- item: b1158
- where: plugin/skills/building-a-batch/SKILL.md:22
The fix brief points at `${ROOT}/.shop/batches/${N}/`, and every `shop` command runs "from ${ROOT}" (batch.js:65, 104). In this shop, `.shop/` is under `shopfloor/`, not at the repository's root. A session that passes the repository root as `root`, which is what "the base checkout" reads as here, would send the fixer to a folder that does not exist. The skill should say `root` is the base checkout's context folder, where `.shop/` is.
