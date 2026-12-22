---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/pages
kind: capability
title: Pages
narrator: the person
group: service
module: specification
specifies: service pages
language: codified-2
retired: [g6, r6, g24, r24, g35, r35, g40, r40, g44, r44, g54, r54, g60, r60, g63, r63, g64, r64, g66, r66, g67, r67, g68, r68, g69, r69, g70, r70, g71, r71, g65, r65, g62, r62, g1, r1, g85, r85, r17, r23, r48, r123]
unbuilt: [r131, r132, r133]
---

# Pages

## Purpose
An artifact of the shop opened by its name as a readable page that links every artifact it names, so the person follows the work from one artifact to the next.

## Behaviour
### [r2] The page of an artifact that has a status gives its status
While a text has an artifact status, when the person opens an artifact name that identifies the text, the pages service shall return a page that holds the artifact status.

### [r3] The page of a requirement links the capability it is in
While a capability has a requirement, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the capability.

### [r4] The page of an artifact links each artifact its text names
While an artifact mention identifies a text and another text holds the artifact mention, when the person opens an artifact name that identifies the text, the pages service shall return a link for the artifact mention.

### [r5] A name of nothing the shop holds is no link on a page
While an artifact mention identifies no text and a text holds the artifact mention, when the person opens an artifact name that identifies the text, the pages service shall not return a link for the artifact mention.

### [r7] The page of an artifact links back to each other artifact that names it
While a text holds an artifact mention that stands for an artifact name and the artifact name does not identify the text, when the person opens the artifact name, the pages service shall return a link back for the text.

### [r8] The page of an item links each requirement it holds
While an item holds a requirement, when the person opens an artifact name that identifies the item, the pages service shall return a link for the requirement.

### [r9] The page of a requirement links back to the item that holds it
While an item holds a requirement, when the person opens an artifact name that identifies the requirement, the pages service shall return a link back for the item.

### [r10] The page of a Python file links, beside each passage, the item whose commit last changed it
While a Python file holds a passage and a kept change that writes the passage cites an item, when the person opens an artifact name that identifies the Python file, the pages service shall return a link for the item that marks the passage.

### [r11] A passage whose last commit names no item has no link beside it
While a Python file holds a passage and no kept change that cites an item writes the passage, when the person opens an artifact name that identifies the Python file, the pages service shall not return a link that marks the passage.

### [r12] The page of an item links each Python file its commits changed
While a kept change that touches a Python file cites an item, when the person opens an artifact name that identifies the item, the pages service shall return a link for the Python file.

### [r13] The page of a capability links each requirement it has
While a capability has a requirement, when the person opens an artifact name that identifies the capability, the pages service shall return a link for the requirement.

### [r14] The page of a capability marks each requirement that is not built
While a capability has a requirement and the requirement is `unbuilt`, when the person opens an artifact name that identifies the capability, the pages service shall return a page that has an unbuilt mark for the requirement.

### [r15] The page of a capability does not mark a requirement that is built
While a capability has a requirement and the requirement is `built`, when the person opens an artifact name that identifies the capability, the pages service shall not return an unbuilt mark for the requirement.

### [r16] The page of a capability says how many requirements it has and how many are built
When the person opens an artifact name that identifies a capability, the pages service shall return the number of requirements of the capability and the number of requirements of the capability whose progress is `built`.

### [r21] The front page says what the product is for and who it is for
While the shop has a product, when the person opens the front page, the pages service shall return a page that holds the product, the purpose of the product and every product actor in the product.

### [r22] The front page says each job of the product in its own statement
While a job is in the product of the shop, when the person opens the front page, the pages service shall return a page that holds the job statement of the job.

### [r25] The front page of a shop with no product links its capabilities
While the shop has no product and the status of a capability is `live`, when the person opens the front page, the pages service shall return a link for the capability.

### [r18] The front page links each started epic
While an epic is `started`, when the person opens the front page, the pages service shall return a link for the epic.

### [r19] The front page links the batch that is open
While the status of a batch is not `merged` and the status of the batch is not `abandoned`, when the person opens the front page, the pages service shall return a link for the batch.

### [r20] The front page links each ready item
While an item is `ready`, when the person opens the front page, the pages service shall return a link for the item.

### [r26] The page of a requirement gives its scenario and links the test module that runs it
While a scenario refers to the requirement id of a requirement and a test module has a binding and the binding binds the scenario, when the person opens an artifact name that identifies the requirement, the pages service shall return a page that holds the scenario and a link for the test module.

### [r27] The page of a requirement links the item and the batch that brought it, apart from what only names it
While an item holds a requirement and a batch holds the item and the batch is `merged`, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the item and a link for the batch.

### [r28] The page of a requirement links each Python file the commits of its item changed
While an item holds a requirement and a kept change that touches a Python file cites the item, when the person opens an artifact name that identifies the requirement, the pages service shall return a page that holds the requirement and a link for the Python file.

### [r29] The page of a requirement links the requirement it replaced
While a requirement retires a requirement id, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the requirement id.

### [r30] The page of a replaced requirement links the requirement in its place
While a requirement retires a requirement id, when the person opens an artifact name that stands for the requirement id, the pages service shall return a link for the requirement.

### [r31] The page of a retired requirement gives its own words and links the capability that retires it
While a capability withdraws the requirement id of a requirement, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the capability and a page that holds the requirement.

### [r32] A search links each artifact the search phrase matches with its kind and its title
While a search phrase matches a text, when the person searches the pages for the search phrase, the pages service shall return a search box that holds the search phrase, a search result for the text, the artifact kind of the text and the artifact title of the text.

### [r33] A search that matches nothing says so
While a search phrase matches no text, when the person searches the pages for the search phrase, the pages service shall return a search box that holds the search phrase and `no matches`.

### [r34] A name of nothing the shop holds is not opened and is offered as a search
If the person opens an artifact name that identifies no text, then the pages service shall refuse the request, name the artifact name and return a search box that holds the artifact name and a link for the front page.

### [r36] The page of an epic links each of its items with its title and its status
While an epic holds an item, when the person opens an artifact name that identifies the epic, the pages service shall return a link for the item, the title of the item and the status of the item.

### [r37] The page of an epic gives the items still to deliver before the delivered ones
While an epic holds an item and the item is not `delivered`, `refused` or `withdrawn` and the epic holds another item whose status is `delivered`, when the person opens an artifact name that identifies the epic, the pages service shall return the item whose status is `delivered` that the item precedes.

### [r38] The page of an epic gives the withdrawn and the refused items last
While an epic holds an item and the item is one of `refused` or `withdrawn`, when the person opens an artifact name that identifies the epic, the pages service shall return the item that every item in the epic whose status is not `withdrawn` and whose status is not `refused` precedes.

### [r39] The page of an epic says how many items it has and how many are delivered
When the person opens an artifact name that identifies an epic, the pages service shall return the number of items in the epic whose status is not `withdrawn` and whose status is not `refused` and the number of items in the epic whose status is `delivered`.

### [r41] An old number in a note of an item's renumbering is no link on the page of the item
While a shaping note of an item holds an old number, when the person opens an artifact name that identifies the item, the pages service shall not return a link for the old number.

### [r42] An old number in a note of an item's renumbering gives no link back on the page of the requirement that has the number now
While a shaping note of an item holds an old number that stands for an artifact name and the artifact name identifies no requirement in the item and the item holds no artifact mention that stands for the artifact name, when the person opens the artifact name, the pages service shall not return a link back for the item.

### [r43] The front page links each capability beside its purpose, with how many requirements it has and how many are not built
While the status of a capability is `live`, when the person opens the front page, the pages service shall return a page that holds the purpose of the capability, a link for the capability that marks the purpose, the number of requirements of the capability and the number of requirements of the capability whose progress is `unbuilt`.

### [r45] The front page does not link a batch merged before the last five
While a batch is `merged` and the batch precedes at least five batches, when the person opens the front page, the pages service shall not return a link for the batch.

### [r46] The front page links each item the last five merged batches delivered, with its title
While a batch is `merged` and the batch precedes fewer than five batches and the batch holds an item and the item is `delivered`, when the person opens the front page, the pages service shall return a link for the item and the title of the item.

### [r47] The front page of a shop with no product says that no product is described
While the shop has no product, when the person opens the front page, the pages service shall return a page that holds `no product`.

### [r49] The page of a requirement links each quote its item cites, with the first words of the quote
While an item holds a requirement and the item cites a quote, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the quote and the artifact title of the quote.

### [r50] The page of a requirement links each design-decision its item cites, with its title
While an item holds a requirement and the item cites a design-decision, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the design-decision and the artifact title of the design-decision.

### [r51] The page of a requirement links each review of the batch that built it
While an item holds a requirement and a batch holds the item and the batch is `merged` and the batch has a review, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the review.

### [r52] The page of a batch gives the status of the batch
When the person opens an artifact name that identifies a batch, the pages service shall return the status of the batch.

### [r53] The page of a batch links each of its items with its title and its status
While a batch holds an item, when the person opens an artifact name that identifies the batch, the pages service shall return a link for the item, the title of the item and the status of the item.

### [r55] The page of a batch gives each item that waits on the person with its question
While a batch holds an item and the status of the item is `needs-input`, when the person opens an artifact name that identifies the batch, the pages service shall return the item and every question on the item.

### [r56] The page of a batch whose items wait on nobody says that nothing waits on the person
While a batch holds no item whose status is `needs-input`, when the person opens an artifact name that identifies the batch, the pages service shall return `nothing waits on the person`.

### [r58] The work page links the batch being built with its status
While the status of a batch is not `merged` and the status of the batch is not `abandoned`, when the person opens the work page, the pages service shall change nothing and return a link for the batch and the status of the batch.

### [r59] The work page links each item of the batch being built with its title and its status
While the status of a batch is not `merged` and the status of the batch is not `abandoned` and the batch holds an item, when the person opens the work page, the pages service shall return a link for the item, the title of the item and the status of the item.

### [r61] The work page links each of the last three merged batches
While a batch is `merged` and the batch precedes fewer than three batches, when the person opens the work page, the pages service shall return a link for the batch.

### [r57] The work page of a shop with no open batch says that no batch is being built
While every batch is one of `merged` or `abandoned`, when the person opens the work page, the pages service shall change nothing and return a page that holds `no batch being built`.

### [r72] A page shows each item that has a plain title by its plain title
While an item has a plain title and a page has a link for the item, when the person opens an artifact name, the pages service shall return a page that holds the plain title of the item.

### [r73] A page shows each item that has no plain title by its title
While an item has no plain title and a page has a link for the item, when the person opens an artifact name, the pages service shall return a page that holds the title of the item.

### [r74] The page of an item gives its benefit
While an item has a benefit, when the person opens an artifact name that identifies the item, the pages service shall return a page that holds the benefit of the item.

### [r75] The front page links each of the last five merged batches with the day the merge commit of its branch was made
While a batch is `merged` and the batch precedes fewer than five batches and a kept change merges the branch of the batch, when the person opens the front page, the pages service shall return a link for the batch and the merge date of the kept change.

### [r76] Each artifact that a range or a list of names names links back to the artifact that names it
While an item holds a mention list and the mention list holds an artifact mention that stands for an artifact name and the artifact name does not identify the item, when the person opens the artifact name, the pages service shall return a link back for the item.

### [r77] The page of a requirement links each quote that a range or a list of quotes in its item names, with the first words of the quote
While an item holds a requirement and the item holds a mention list and the mention list holds an artifact mention and the artifact mention identifies a quote, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the quote and the artifact title of the quote.

### [r78] The page of a requirement links each design-decision that a list of decisions in its item names, with its title
While an item holds a requirement and the item holds a mention list and the mention list holds an artifact mention and the artifact mention identifies a design-decision, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the design-decision and the artifact title of the design-decision.

### [r79] The page of an item links each quote that a range or a list of quotes in the item names
While an item holds a mention list and the mention list holds an artifact mention and the artifact mention identifies a quote, when the person opens an artifact name that identifies the item, the pages service shall return a link for the quote.

### [r80] The work page gives each item of a started epic still to deliver under its epic
While an epic is `started` and the epic holds an item and the item is not `delivered`, `refused` or `withdrawn`, when the person opens the work page, the pages service shall return the item and the epic that holds the item.

### [r81] The work page links each ready and each shaped item with its title
While an item is one of `ready` or `shaped`, when the person opens the work page, the pages service shall return a link for the item and the title of the item.

### [r82] The work page gives the ready and the shaped items in the backlog's rank order
While an item is one of `ready` or `shaped` and the item follows an item, when the person opens the work page, the pages service shall return the item that precedes the item.

### [r83] The work page gives the ready items before the shaped items
While an item is `ready` and another item is `shaped`, when the person opens the work page, the pages service shall return the item whose status is `shaped` that the item whose status is `ready` precedes.

### [r86] The work page gives the delivered items newest first
While a batch holds an item whose status is `delivered` and a batch that precedes the batch holds an item whose status is `delivered`, when the person opens the work page, the pages service shall return the item in the batch that the item precedes.

### [r87] The front page links the work page
When the person opens the front page, the pages service shall return a link for the work page.

### [r88] An artifact opened by its name gives its page with its kind, its title, its whole text and a link for the work page
When the person opens an artifact name that identifies a text, the pages service shall change nothing, return a link for the work page and return a page that holds the text, the artifact name, the artifact kind of the text and the artifact title of the text.

### [r89] The work page links each item the last five merged batches delivered with its title, its batch and the day its merge commit was made
While a batch is `merged` and the batch precedes fewer than five batches and the batch holds an item and the item is `delivered` and a kept change merges the branch of the batch, when the person opens the work page, the pages service shall return a link for the item, the title of the item, a link for the batch and the merge date of the kept change.

### [r90] The page of an item shows each note under its Notes as an entry of its own, in the order the notes were written
While an item has a shaping note, when the person opens an artifact name that identifies the item, the pages service shall return a page that has a note entry for the shaping note that precedes every note entry for a shaping note of the item that the shaping note precedes.

### [r91] The page of a capability says the statement of each job a requirement of it serves
While a capability has a requirement and the requirement serves a job and the job has a job statement, when the person opens an artifact name that identifies the capability, the pages service shall return a page that holds the job statement.

### [r92] The front page links, beside each job, each capability a requirement of which serves it
While a job is in the product of the shop and a requirement of a capability serves the job, when the person opens the front page, the pages service shall return a link for the capability that marks the job statement of the job.

### [r93] The page of a requirement says the statement of each job it serves
While a requirement serves a job and the job has a job statement, when the person opens an artifact name that identifies the requirement, the pages service shall return a page that holds the job statement.

### [r94] A number a later note of an item's renumbering has as an old number is no link on the page of the item
While a shaping note of an item holds an old number that stands for an artifact name and the shaping note precedes another shaping note of the item that holds an old number that stands for the artifact name, when the person opens an artifact name that identifies the item, the pages service shall not return a link for the old number.

### [r95] The data of the work page conforms to its form and gives every list of the page, changing nothing
When the person reads the data of the work page, the pages service shall change nothing, return a data object that conforms to the data object form and return every work list of the work page.

### [r96] The data of the work page gives the items of each list in the order the page has them
While a work list of the work page holds an item and the item precedes an item in the work list, when the person reads the data of the work page, the pages service shall return the item that the item precedes.

### [r97] The data of the work page gives each ready and each shaped item with its title, its status and its epic
While an item is one of `ready` or `shaped`, when the person reads the data of the work page, the pages service shall return the item, the title of the item, the status of the item and every epic that holds the item.

### [r98] The data of the work page gives each started epic with its title and its items still to deliver
While an epic is `started` and the epic holds an item and the item is not `delivered`, `refused` or `withdrawn`, when the person reads the data of the work page, the pages service shall return the epic, the title of the epic, the item, the title of the item and the status of the item.

### [r99] The data of the work page gives the batch being built with its title, its status, its pull request and its items
While the status of a batch is not `merged` and the status of the batch is not `abandoned`, when the person reads the data of the work page, the pages service shall return the batch, the artifact title of the batch, the status of the batch, every proposed change of the batch, every item in the batch, the title of every item in the batch and the status of every item in the batch.

### [r100] The data of the work page gives each item the last five merged batches delivered with its title, its batch and the merge date
While a batch is `merged` and the batch precedes fewer than five batches and the batch holds an item and the item is `delivered`, when the person reads the data of the work page, the pages service shall return the item, the title of the item, the batch and every merge date of the batch.

### [r101] The data of the work page gives each of the last three merged batches with its title and its merge date
While a batch is `merged` and the batch precedes fewer than three batches, when the person reads the data of the work page, the pages service shall return the batch, the artifact title of the batch and every merge date of the batch.

### [r102] The work page is answered with the front end the plugin holds
When the person opens the work page, the pages service shall return the front end of the work page.

### [r103] The work page says so when its data cannot be read
While the work page has no data object, if the person opens the work page, then the pages service shall return a page that holds `work not read`.

### [r104] The data of an artifact gives its kind, its name, its title, all its fields and its text, in the one form, changing nothing
When the person reads the data of an artifact name that identifies a text, the pages service shall change nothing, return an artifact data object that conforms to the artifact data form and return the text, the artifact name, the artifact kind of the text, the artifact title of the text and every artifact field of the text.

### [r105] The data of an artifact that has a status gives its status
While a text has an artifact status, when the person reads the data of an artifact name that identifies the text, the pages service shall return the artifact status.

### [r106] The data of a name of nothing the shop holds is refused
If the person reads the data of an artifact name that identifies no text, then the pages service shall refuse the request and name the artifact name.

### [r107] The data of an item gives where it came from, the chain of origins back to the first
While an item has an origin, when the person reads the data of an artifact name that identifies the item, the pages service shall return the origin of the item and every origin that the origin leads back to.

### [r108] The data of an artifact gives each connection with its kind and the name, kind, title and status of the connected thing
While a text has a connection, when the person reads the data of an artifact name that identifies the text, the pages service shall return the connection, the connection kind of the connection, the artifact name of the connection, the artifact kind of the connection, the artifact title of the connection and every artifact status of the connection.

### [r124] A text too long for one answer is shown by its first part, with how to get the next
While a text does not fit in the answer limit, when the person shows the words of the text without a text part, the pages service shall return the first part of the text and a part notice for the next part of the first part.

### [r125] A part of a text that is not the last says how to get the next
While a text part of a text has a next part, when the person shows the words of the text with the text part, the pages service shall return a part notice for the next part.

### [r126] A listing too long for one answer is given by its first part, with how to get the next
While an artifact listing does not fit in the answer limit, when the person reads the artifact listing without a text part, the pages service shall return the first part of the artifact listing and a part notice for the next part of the first part.

### [r127] A part of a listing that is not the last says how to get the next
While a text part of an artifact listing has a next part, when the person reads the artifact listing with the text part, the pages service shall return a part notice for the next part.

### [r128] A listing read with words to look for gives each artifact that has them
While an artifact listing holds a listing entry that a search phrase matches, when the person reads the artifact listing with the search phrase, the pages service shall return the listing entry.

### [r129] A listing read with words to look for leaves out each artifact that lacks them
While an artifact listing holds a listing entry that a search phrase does not match, when the person reads the artifact listing with the search phrase, the pages service shall not return the listing entry.

### [r130] The page of an item, a batch, a review, an epic, a quote, a directive, a handoff, a decision or a record is answered with the front end the plugin holds
When the person opens an artifact name that identifies a batch, a review, an epic, a quote, a directive, a handoff, a design-decision, a record or an item, the pages service shall return the front end of the artifact page.

### [r131] A search of the whole shop gives each artifact found, with its kind, its title and the words around the hit
While a search phrase matches a text, when the person reads the shop listing with the search phrase, the pages service shall return the artifact kind of the text, the artifact title of the text, every matched passage of the text and a listing entry for the text.

### [r132] A search of the whole shop gives the best match first
When the person reads the shop listing with a search phrase, the pages service shall return every listing entry that the search phrase matches, ordered by closeness, in ascending order.

### [r133] A search of the whole shop that matches nothing says so
While a search phrase matches no text, when the person reads the shop listing with the search phrase, the pages service shall return `no matches`.

