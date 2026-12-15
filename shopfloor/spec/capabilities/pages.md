---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/pages
kind: capability
title: Pages
narrator: the person
group: service
module: specification
specifies: service pages
language: codified-2
retired: [g6, r6, g24, r24, g35, r35, g40, r40, g44, r44]
unbuilt: [r76, r77, r78, r79]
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

### [g25] The front page of a shop with no product links its capabilities
- [r25] While the shop has no product and the status of a capability is `live`, when the person opens the front page, the pages service shall return a link for the capability.

### [g18] The front page links each started epic
- [r18] While an epic is `started`, when the person opens the front page, the pages service shall return a link for the epic.

### [g19] The front page links the batch that is open
- [r19] While the status of a batch is not `merged` and the status of the batch is not `abandoned`, when the person opens the front page, the pages service shall return a link for the batch.

### [g20] The front page links each ready item
- [r20] While an item is `ready`, when the person opens the front page, the pages service shall return a link for the item.

### [g26] The page of a requirement gives its scenario and links the test module that runs it
- [r26] While a scenario refers to the requirement id of a requirement and a test module has a binding and the binding binds the scenario, when the person opens an artifact name that identifies the requirement, the pages service shall return a page that holds the scenario and a link for the test module.

### [g27] The page of a requirement links the item and the batch that brought it, apart from what only names it
- [r27] While an item holds a requirement and a batch holds the item and the batch is `merged`, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the item and a link for the batch.

### [g28] The page of a requirement links each Python file the commits of its item changed
- [r28] While an item holds a requirement and a kept change that touches a Python file cites the item, when the person opens an artifact name that identifies the requirement, the pages service shall return a page that holds the requirement and a link for the Python file.

### [g29] The page of a requirement links the requirement it replaced
- [r29] While a requirement retires a requirement id, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the requirement id.

### [g30] The page of a replaced requirement links the requirement in its place
- [r30] While a requirement retires a requirement id, when the person opens an artifact name that stands for the requirement id, the pages service shall return a link for the requirement.

### [g31] The page of a retired requirement gives its own words and links the capability that retires it
- [r31] While a capability withdraws the requirement id of a requirement, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the capability and a page that holds the requirement.

### [g32] A search links each artifact the search phrase matches with its kind and its title
- [r32] While a search phrase matches a text, when the person searches the pages for the search phrase, the pages service shall return a search box that holds the search phrase, a search result for the text, the artifact kind of the text and the artifact title of the text.

### [g33] A search that matches nothing says so
- [r33] While a search phrase matches no text, when the person searches the pages for the search phrase, the pages service shall return a search box that holds the search phrase and `no matches`.

### [g34] A name of nothing the shop holds is not opened and is offered as a search
- [r34] If the person opens an artifact name that identifies no text, then the pages service shall refuse the request, name the artifact name and return a search box that holds the artifact name and a link for the front page.

### [g36] The page of an epic links each of its items with its title and its status
- [r36] While an epic holds an item, when the person opens an artifact name that identifies the epic, the pages service shall return a link for the item, the title of the item and the status of the item.

### [g37] The page of an epic gives the items still to deliver before the delivered ones
- [r37] While an epic holds an item and the item is not `delivered`, `refused` or `withdrawn` and the epic holds another item whose status is `delivered`, when the person opens an artifact name that identifies the epic, the pages service shall return the item whose status is `delivered` that the item precedes.

### [g38] The page of an epic gives the withdrawn and the refused items last
- [r38] While an epic holds an item and the item is one of `refused` or `withdrawn`, when the person opens an artifact name that identifies the epic, the pages service shall return the item that every item in the epic whose status is not `withdrawn` and whose status is not `refused` precedes.

### [g39] The page of an epic says how many items it has and how many are delivered
- [r39] When the person opens an artifact name that identifies an epic, the pages service shall return the number of items in the epic whose status is not `withdrawn` and whose status is not `refused` and the number of items in the epic whose status is `delivered`.

### [g41] An old number in a note of an item's renumbering is no link on the page of the item
- [r41] While a shaping note of an item holds an old number, when the person opens an artifact name that identifies the item, the pages service shall not return a link for the old number.

### [g42] An old number in a note of an item's renumbering gives no link back on the page of the requirement that has the number now
- [r42] While a shaping note of an item holds an old number that stands for an artifact name and the artifact name identifies no requirement in the item and the item holds no artifact mention that stands for the artifact name, when the person opens the artifact name, the pages service shall not return a link back for the item.

### [g43] The front page links each capability beside its purpose, with how many requirements it has and how many are not built
- [r43] While the status of a capability is `live`, when the person opens the front page, the pages service shall return a page that holds the purpose of the capability, a link for the capability that marks the purpose, the number of requirements of the capability and the number of requirements of the capability whose progress is `unbuilt`.

### [g45] The front page does not link a batch merged before the last five
- [r45] While a batch is `merged` and the batch precedes at least five batches, when the person opens the front page, the pages service shall not return a link for the batch.

### [g46] The front page links each item the last five merged batches delivered, with its title
- [r46] While a batch is `merged` and the batch precedes fewer than five batches and the batch holds an item and the item is `delivered`, when the person opens the front page, the pages service shall return a link for the item and the title of the item.

### [g47] The front page of a shop with no product says that no product is described
- [r47] While the shop has no product, when the person opens the front page, the pages service shall return a page that holds `no product`.

### [g48] The page of a requirement says the statement of each job its group serves
- [r48] While a requirement group has a requirement and the requirement group serves a job and the job has a job statement, when the person opens an artifact name that identifies the requirement, the pages service shall return a page that holds the job statement.

### [g49] The page of a requirement links each quote its item cites, with the first words of the quote
- [r49] While an item holds a requirement and the item cites a quote, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the quote and the artifact title of the quote.

### [g50] The page of a requirement links each design-decision its item cites, with its title
- [r50] While an item holds a requirement and the item cites a design-decision, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the design-decision and the artifact title of the design-decision.

### [g51] The page of a requirement links each review of the batch that built it
- [r51] While an item holds a requirement and a batch holds the item and the batch is `merged` and the batch has a review, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the review.

### [g52] The page of a batch gives the status of the batch
- [r52] When the person opens an artifact name that identifies a batch, the pages service shall return the status of the batch.

### [g53] The page of a batch links each of its items with its title and its status
- [r53] While a batch holds an item, when the person opens an artifact name that identifies the batch, the pages service shall return a link for the item, the title of the item and the status of the item.

### [g54] The page of a batch gives, beside each item, the product feature the item moves forward
- [r54] While a batch holds an item and the item moves forward a product feature, when the person opens an artifact name that identifies the batch, the pages service shall return the item and the product feature.

### [g55] The page of a batch gives each item that waits on the person with its question
- [r55] While a batch holds an item and the status of the item is `needs-input`, when the person opens an artifact name that identifies the batch, the pages service shall return the item and every question on the item.

### [g56] The page of a batch whose items wait on nobody says that nothing waits on the person
- [r56] While a batch holds no item whose status is `needs-input`, when the person opens an artifact name that identifies the batch, the pages service shall return `nothing waits on the person`.

### [g58] The work page links the batch being built with its status
- [r58] While the status of a batch is not `merged` and the status of the batch is not `abandoned`, when the person opens the work page, the pages service shall change nothing and return a link for the batch and the status of the batch.

### [g59] The work page links each item of the batch being built with its title and its status
- [r59] While the status of a batch is not `merged` and the status of the batch is not `abandoned` and the batch holds an item, when the person opens the work page, the pages service shall return a link for the item, the title of the item and the status of the item.

### [g60] The work page gives, beside each item of the batch being built, the product feature it moves forward
- [r60] While the status of a batch is not `merged` and the status of the batch is not `abandoned` and the batch holds an item and the item moves forward a product feature, when the person opens the work page, the pages service shall return the product feature.

### [g61] The work page links each of the last three merged batches
- [r61] While a batch is `merged` and the batch precedes fewer than three batches, when the person opens the work page, the pages service shall return a link for the batch.

### [g62] The work page does not link a batch merged before the last three
- [r62] While a batch is `merged` and the batch precedes at least three batches, when the person opens the work page, the pages service shall not return a link for the batch.

### [g57] The work page of a shop with no open batch says that no batch is being built
- [r57] While every batch is one of `merged` or `abandoned`, when the person opens the work page, the pages service shall change nothing and return a page that holds `no batch being built`.

### [g64] The work page gives each item of a started epic still to deliver under its epic and the product feature it moves forward
- [r64] While an epic is `started` and the epic holds an item and the item is not `delivered`, `refused` or `withdrawn` and the item moves forward a product feature, when the person opens the work page, the pages service shall return the item, the epic that holds the item and the product feature that the item moves forward.

### [g65] The work page gives each item of a started epic still to deliver that moves no product feature forward together under its epic alone
- [r65] While an epic is `started` and the epic holds an item and the item is not `delivered`, `refused` or `withdrawn` and the item moves forward no product feature, when the person opens the work page, the pages service shall return the item and the epic that holds the item.

### [g63] The work page links, under each started epic, each product feature an item of the epic moves forward, with how many items it has, how many are delivered and how many are in a batch
- [r63] While an epic is `started` and the epic holds an item and the item moves forward a product feature, when the person opens the work page, the pages service shall return the epic, a link for the product feature, the number of items that move forward the product feature, the number of items that move forward the product feature whose status is `delivered` and the number of items that move forward the product feature whose status is `in-batch`.

### [g66] The page of a product feature gives its progress, its delivered items of all its items
- [r66] When the person opens a product feature, the pages service shall return the product feature, the number of items that move forward the product feature and the number of items that move forward the product feature whose status is `delivered`.

### [g67] The page of a product feature gives each job it serves with the job statement
- [r67] While a product feature serves a job and the job has a job statement, when the person opens the product feature, the pages service shall return the job and the job statement of the job.

### [g68] The page of a product feature gives each query it is made of by name
- [r68] While a product feature has a query name, when the person opens the product feature, the pages service shall return the query name.

### [g69] The page of a product feature links each item that moves it forward with its title and its status
- [r69] While an item moves forward a product feature, when the person opens the product feature, the pages service shall return a link for the item, the title of the item and the status of the item.

### [g70] A product feature the product does not hold has no page
- [r70] If the person opens a product feature that is not in the product, then the pages service shall refuse the request and name the product feature.

### [g71] The page of a product feature gives each use case it is made of by name
- [r71] While a product feature has a use case name, when the person opens the product feature, the pages service shall return the use case name.

### [g72] A page shows each item that has a plain title by its plain title
- [r72] While an item has a plain title and a page has a link for the item, when the person opens an artifact name, the pages service shall return a page that holds the plain title of the item.

### [g73] A page shows each item that has no plain title by its title
- [r73] While an item has no plain title and a page has a link for the item, when the person opens an artifact name, the pages service shall return a page that holds the title of the item.

### [g74] The page of an item gives its benefit
- [r74] While an item has a benefit, when the person opens an artifact name that identifies the item, the pages service shall return a page that holds the benefit of the item.

### [g75] The front page links each of the last five merged batches with the day the merge commit of its branch was made
- [r75] While a batch is `merged` and the batch precedes fewer than five batches and a kept change merges the branch of the batch, when the person opens the front page, the pages service shall return a link for the batch and the merge date of the kept change.

### [g76] Each artifact that a range or a list of names names links back to the artifact that names it
- [r76] While a text holds a mention list and the mention list holds an artifact mention that stands for an artifact name and the artifact name does not identify the text, when the person opens the artifact name, the pages service shall return a link back for the text.

### [g77] The page of a requirement links each quote that a range or a list of quotes in its item names, with the first words of the quote
- [r77] While an item holds a requirement and the item holds a mention list and the mention list holds an artifact mention and the artifact mention identifies a quote, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the quote and the artifact title of the quote.

### [g78] The page of a requirement links each design-decision that a list of decisions in its item names, with its title
- [r78] While an item holds a requirement and the item holds a mention list and the mention list holds an artifact mention and the artifact mention identifies a design-decision, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the design-decision and the artifact title of the design-decision.

### [g79] The page of an artifact links each quote that a range or a list of quotes in its text names
- [r79] While a text holds a mention list and the mention list holds an artifact mention and the artifact mention identifies a quote, when the person opens an artifact name that identifies the text, the pages service shall return a link for the quote.

