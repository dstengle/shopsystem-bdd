---
id: vocabulary/missingmass.io/shopsystem/shopsystem-bdd/agents
kind: vocabulary
module: agents
---

# The words of agents

## Terms

- **build** (verb, action) → operation implementers.build. An implementer writes a task's code in its workspace with the batch brief and commits it citing the task's item. Forms: builds, built. Frame: <actor> builds <task>.
- **correct** (verb, action) → operation implementers.correct. An implementer changes a batch's code so that a review finding to fix now no longer holds, and commits the fix citing the finding's item. Forms: corrects, corrected. Frame: <actor> corrects <review finding>.
- **repair** (verb, action) → operation implementers.repair. An implementer changes the code of a task whose finish or submit was refused until the task can be finished or submitted. Forms: repairs, repaired. Frame: <actor> repairs <task>.
- **the implementers service** (proper noun) → service implementers. The agents that write a batch's code, each building a task, repairing a task whose finish or submit was refused or correcting a review finding, any of which can fail, whichever adapter dispatches them.
- **look at** (verb, action) → operation implementers.look at. An implementer finds why a scenario that no item of a batch holds breaks in the batch's workspace and commits a fix on the batch's branch or a task's. Forms: looks at, looked at. Frame: <actor> looks at <failure> in <workspace>.
