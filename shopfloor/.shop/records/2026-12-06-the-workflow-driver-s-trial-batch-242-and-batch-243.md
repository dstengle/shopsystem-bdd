---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-06-the-workflow-driver-s-trial-batch-242-and-batch-243
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-06
---

# The workflow driver's trial: batch-242 and batch-243

# The workflow driver's trial: batch-242 and batch-243

The person asked whether the batch driver could be a workflow script (quote-186) and to shape it and run the trial (quote-185). Decision 0177. The script (plugin/workflows/batch.js once b1159 merged) loops over `work batch advance --json`: a Haiku runner per command, `shopfloor:batch-implementer` per task, `shopfloor:pr-reviewer` per review, a Haiku runner concluding the review with `work batch reviewed --reply <the reviewer's transcript found by its meta file>`, and a stronger agent only for a judgement.

## Trial 1, batch-242 (b1158): three faults found

- The envelope: `advance --json` prints `{outcome, content, ...}`; the script read `instruction` from the envelope, so every step went to the judge, which has no tool to start a typed subagent: one judge built the task itself (0.67), one could not start a reviewer (0.24).
- The harness refuses a subagent's write of a report file, so the reviewer's reply could not be saved to findings.md.
- A workflow agent's prompt is wrapped by the harness, so the reviewer's transcript cannot be found by its first message; it is found by its meta file (agentType shopfloor:pr-reviewer, description `<batch> review <k> <tag>`).
- The review was concluded by hand with the reviewer's transcript. Cost 2.97, wall time 8 minutes 20 seconds.

## Trial 2, batch-243 (b1159): clean

3 rounds, 6 agents, the workflow ran 5 minutes 12 seconds. Measurement .shop/records/measurements/2026-12-06-batch-243.md:

| session | role | requests | cost |
|---|---|---|---|
| the starting session | planning | 2 | 0.24 |
| three Haiku runners (advance twice, conclude) | planning | 2-3 each | 0.01 together |
| batch-implementer | implementing | 18 | 0.52 |
| pr-reviewer | review | 4 | 0.22 |

Total 0.99; wall time 5 minutes 35 seconds; tests: done 21 seconds, review 1 minute 21 seconds.

## Against the agent driver

The agent drivers of batch-228 to batch-241 cost 0.66 to 1.59 a batch over 20 to 54 requests (read by agent id). The workflow's orchestration cost 0.01 over three runners. batch-241, a one-item docs chore driven by an agent, cost 2.39 in 9 minutes; batch-243, a one-item chore driven by the workflow, cost 0.99 in 5 minutes 35 seconds. No completion notice was missed and no monitor was needed.

## Not counted

One clean run only; a batch with several tasks, a refused done, a fix round or a park has not been run through the workflow yet. The measurement files the runners under planning (b1156).
