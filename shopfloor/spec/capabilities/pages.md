---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/pages
kind: capability
title: Pages
narrator: the person
group: service
module: specification
specifies: service pages
language: codified-2
retired: []
unbuilt: [r21, r22, r23, r24, r25, r18, r19, r20]
---

# Pages

## Purpose
An artifact of the shop opened by its name as a readable page that links every artifact it names, so the person follows the work from one artifact to the next.

## Behaviour
### [g1] An artifact opened by its name gives its page with its kind, its title and its whole text
- [r1] When the person opens an artifact name that identifies a text, the pages service shall change nothing and return a page that holds the text, the artifact name, the artifact kind of the text and the artifact title of the text.

### [g2] The page of an artifact that has a status gives its status
- [r2] While a text has an artifact status, when the person opens an artifact name that identifies the text, the pages service shall return a page that holds the artifact status.

### [g3] The page of a requirement links the capability it is in
- [r3] While a capability has a requirement, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the capability.

### [g4] The page of an artifact links each artifact its text names
- [r4] While an artifact mention identifies a text and another text holds the artifact mention, when the person opens an artifact name that identifies the text, the pages service shall return a link for the artifact mention.

### [g5] A name of nothing the shop holds is no link on a page
- [r5] While an artifact mention identifies no text and a text holds the artifact mention, when the person opens an artifact name that identifies the text, the pages service shall not return a link for the artifact mention.

### [g6] A name of nothing the shop holds is not opened
- [r6] If the person opens an artifact name that identifies no text, then the pages service shall refuse the request and name the artifact name.

### [g7] The page of an artifact links back to each other artifact that names it
- [r7] While a text holds an artifact mention that stands for an artifact name and the artifact name does not identify the text, when the person opens the artifact name, the pages service shall return a link back for the text.

### [g8] The page of an item links each requirement it holds
- [r8] While an item holds a requirement, when the person opens an artifact name that identifies the item, the pages service shall return a link for the requirement.

### [g9] The page of a requirement links back to the item that holds it
- [r9] While an item holds a requirement, when the person opens an artifact name that identifies the requirement, the pages service shall return a link back for the item.

### [g10] The page of a Python file links, beside each passage, the item whose commit last changed it
- [r10] While a Python file holds a passage and a kept change that writes the passage cites an item, when the person opens an artifact name that identifies the Python file, the pages service shall return a link for the item that marks the passage.

### [g11] A passage whose last commit names no item has no link beside it
- [r11] While a Python file holds a passage and no kept change that cites an item writes the passage, when the person opens an artifact name that identifies the Python file, the pages service shall not return a link that marks the passage.

### [g12] The page of an item links each Python file its commits changed
- [r12] While a kept change that touches a Python file cites an item, when the person opens an artifact name that identifies the item, the pages service shall return a link for the Python file.

### [g13] The page of a capability links each requirement it has
- [r13] While a capability has a requirement, when the person opens an artifact name that identifies the capability, the pages service shall return a link for the requirement.

### [g14] The page of a capability marks each requirement that is not built
- [r14] While a capability has a requirement and the requirement is `unbuilt`, when the person opens an artifact name that identifies the capability, the pages service shall return a page that has an unbuilt mark for the requirement.

### [g15] The page of a capability does not mark a requirement that is built
- [r15] While a capability has a requirement and the requirement is `built`, when the person opens an artifact name that identifies the capability, the pages service shall not return an unbuilt mark for the requirement.

### [g16] The page of a capability says how many requirements it has and how many are built
- [r16] When the person opens an artifact name that identifies a capability, the pages service shall return the number of requirements of the capability and the number of requirements of the capability whose progress is `built`.

### [g17] The page of a capability says the statement of each job it serves
- [r17] While a capability has a requirement group and the requirement group serves a job and the job has a job statement, when the person opens an artifact name that identifies the capability, the pages service shall return a page that holds the job statement.

### [g21] The front page says what the product is for and who it is for
- [r21] While the shop has a product, when the person opens the front page, the pages service shall return a page that holds the product, the purpose of the product and every product actor in the product.

### [g22] The front page says each job of the product in its own statement
- [r22] While a job is in the product of the shop, when the person opens the front page, the pages service shall return a page that holds the job statement of the job.

### [g23] The front page links, beside each job, each capability that serves it
- [r23] While a job is in the product of the shop and a requirement group of a capability serves the job, when the person opens the front page, the pages service shall return a link for the capability that marks the job statement of the job.

### [g24] The front page links each capability with how many requirements it has and how many are not built
- [r24] While the status of a capability is `live`, when the person opens the front page, the pages service shall return a link for the capability, the number of requirements of the capability and the number of requirements of the capability whose progress is `unbuilt`.

### [g25] The front page of a shop with no product links its capabilities
- [r25] While the shop has no product and the status of a capability is `live`, when the person opens the front page, the pages service shall return a link for the capability.

### [g18] The front page links each started epic
- [r18] While an epic is `started`, when the person opens the front page, the pages service shall return a link for the epic.

### [g19] The front page links the batch that is open
- [r19] While the status of a batch is not `merged` and the status of the batch is not `abandoned`, when the person opens the front page, the pages service shall return a link for the batch.

### [g20] The front page links each ready item
- [r20] While an item is `ready`, when the person opens the front page, the pages service shall return a link for the item.

