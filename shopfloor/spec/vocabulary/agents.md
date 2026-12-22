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
- **the designers service** (proper noun) → service designers. The agents that design how a bounded context implements the use case a transaction asks of it, whichever adapter dispatches them.
- **design** (verb, action) → operation designers.design. A designer makes the design call for a transaction, the call the person makes when the run is involved, and keeps it as a design-decision with its reasons (decision 0219). Forms: designs, designed. Frame: <actor> designs <transaction>.
- **the shapers service** (proper noun) → service shapers. The agents that shape a bounded context's items for a transaction, as the shaping workflow's agents shape an item, whichever adapter dispatches them.
- **shape** (verb, action) → operation shapers.shape. A shaper writes and readies, from the design-decision of a transaction, the items that serve the transaction, each naming it. Forms: shapes, shaped. Frame: <actor> shapes <transaction>.
- **remedy** (verb, action) → operation shapers.remedy. A shaper writes and readies a new item that fixes the defect an integration found in a delivered item, serving the transaction the delivered item serves, and leaves the delivered item as it is (decision 0219). Forms: remedies, remedied. Frame: <actor> remedies <item>.
- **the shop agent** (proper noun) → service shop agent. The shop's agent, a driven port that answers a conversation message in a fresh agent run in the shop's repository, whichever adapter runs it.
- **answer** (verb, action) → operation shop agent.answer. The shop agent reads a conversation message with the conversation handoff of its conversation, acts on the shop as the message asks and writes the conversation answer. Forms: answers, answered. Frame: <actor> answers <conversation message>.
- **design** (verb, action) → operation designers.design slice. A designer decides the behaviour of the entry use case of a slice, the call the person makes when the slice run is involved, and keeps it as a design-decision with its reasons. Forms: designs, designed. Frame: <actor> designs <slice>.
- **the settlers service** (proper noun) → service settlers. The agents that settle an open question of an implementer, each a fresh agent that reads the item, the question, the specification and the workspace of the task, whichever adapter dispatches them.
- **settle** (verb, action) → operation settlers.settle. A settler answers an open question on a task or a review finding, corrects the item and amends it in its batch where the answer changes it, or refuses with a prior change or with the answer left for the person to give. Forms: settles, settled. Frame: <actor> settles <open question>.
- **judge** (verb, action) → operation shop agent.judge. The shop agent reads a conversation message with the conversation handoff of its conversation, changes nothing and names the one conversation route of the message, or fails when it names none. Forms: judges, judged. Frame: <actor> judges <conversation message>.
- **shape** (verb, action) → operation shop agent.shape items. The shop agent reads a conversation message with the conversation handoff of its conversation, refines, shapes and readies the items the message is about, as the shaping of an item goes, and writes the conversation answer: what became ready, or its one question for the person. Forms: shapes, shaped. Frame: <actor> shapes the items of <conversation message>.
- **pick** (verb, action) → operation shop agent.pick items. The shop agent reads a conversation message with the conversation handoff of its conversation, changes nothing and names every item the message asks to be built or gives the go-ahead to, or asks its one question where the items are unclear. Forms: picks, picked. Frame: <actor> picks the items of <conversation message>.
