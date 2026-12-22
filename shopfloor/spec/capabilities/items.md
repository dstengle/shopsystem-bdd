---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/items
kind: capability
title: Items
narrator: the person
group: service
module: tracking
specifies: object item, service backlog, the readiness policy
language: codified-2
retired: [g3, r3, g18, r18, g33, r33, g64, r64, g73, r73, g29, r29, g12, r12, g103, r103, g104, r104, g22, r22, g81, r81, g79, r79, g134, r134, g14, r14, g15, r15, g27, r27, g19, r19, g38, r38, g42, r42, g44, r44, g48, r48, g89, r89, g133, r133, g139, r139, g140, r140, g141, r141, g142, r142, g152, r152, g143, r143, g175, r175, r10, r55, r74, r113, r131, r132, r173, r86, r111, r110, r205, r107, r176]
unbuilt: [r253]
---

# Items

## Purpose
The backlog's items through their lifecycle: noted as ideas, shaped, rated, linked, readied against the readiness bar,
declined, withdrawn, answered and listed.

## Behaviour

### [r1] A shaped item that meets the readiness bar is readied
While an item is `shaped` and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r2] An item that does not meet the readiness bar is refused, naming each bar check it does not meet
While an item is `shaped` and the item does not meet the readiness bar, if the person readies the item, then the backlog service shall refuse the request and name every bar check that the item does not meet.

### [r4] Readying an item asks the person nothing
When the person readies an item, the backlog service shall not ask a question.

### [r5] An item a term of which violates a rule is not readied
While an item is `shaped` and a term in the item violates a rule, if the person readies the item, then the backlog service shall refuse the request and name the term and the rule.

### [r6] An item a requirement of which has no translation is not readied
While an item is `shaped` and a requirement in the item has no translation, if the person readies the item, then the backlog service shall refuse the request and name the requirement.

### [r7] An item a universal condition of which has no translation is not readied
While `universal` does not exist and an item is `shaped` and a universal condition in the item has no translation, if the person readies the item, then the backlog service shall refuse the request and name the universal condition.

### [r8] Every requirement of an item that has no parse and every one that has no translation is named at once
While an item is `shaped` and a requirement in the item has no parse and a different requirement in the item has no translation, if the person readies the item, then the backlog service shall refuse the request and name every requirement in the item that has no parse and every requirement in the item that has no translation.

### [r9] A shaped item that holds a chore and no requirement is readied
While an item is `shaped` and the item holds a chore and the item holds no requirement, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r11] A dependency linked to an item is kept
When the person links an item, the backlog service shall keep a dependency on the item.

### [r13] An idea noted is kept as an item
When the person notes an idea, the backlog service shall keep an item whose status is `idea`.

### [r16] An item rated keeps its value, urgency and size
When the person rates an item with the value `high-value` and the urgency `low-urgency` and the size `small`, the backlog service shall set the value of the item to `high-value`, set the urgency of the item to `low-urgency`, set the size of the item to `small` and keep the item.

### [r17] The backlog gives an open item's dependencies
While an item is not `delivered` and a dependency on the item exists and another item has the dependency, when the person lists the backlog, the backlog service shall return the item and the dependency.

### [r20] An item that needs input answered becomes shaped
While the status of an item is `needs-input`, when the person answers the item, the backlog service shall set the status of the item to `shaped` and keep the item.

### [r21] The backlog gives the questions of an item that needs input
While the status of an item is `needs-input`, when the person lists the backlog, the backlog service shall return the item and every question on the item.

### [r23] An idea is kept while the shared store does not answer
While the shared store is `unreachable`, when the person notes an idea, the backlog service shall keep an item whose status is `idea`, name the shared store and complete the request.

### [r24] No idea is noted in the workspace of a task
While this repository is in the workspace of a task, if the person notes an idea, then the backlog service shall refuse the request and name the task.

### [r25] An idea noted in a workspace keeps its shared workspace of another name
While this repository is in a workspace that has a workspace name and the shared workspace of the workspace has a different workspace name, when the person notes an idea, the backlog service shall keep an item whose status is `idea` and keep the shared workspace.

### [r26] The backlog gives each item's title, status, provenance and ratings
While an item exists, when the person lists the backlog, the backlog service shall return the item, the title of the item, the status of the item, the provenance of the item, the value of the item, the urgency of the item and the size of the item.

### [r28] The backlog names the note an idea with no shaping note waits on
While the status of an item is `idea` and the item has no shaping note, when the person lists the backlog, the backlog service shall return the item and name the note.

### [r30] An item with a request line not settled is not readied
While an item is `shaped` and a request line of the item is not `accepted`, `refused` or `withdrawn`, if a session readies the item, then the backlog service shall refuse the request and name the request line.

### [r31] A ready item reopened becomes shaped
While an item is `ready`, when the person reopens the item, the backlog service shall set the status of the item to `shaped` and keep the item.

### [r32] Only a ready item is reopened
While an item is not `ready`, if the person reopens the item, then the backlog service shall refuse the request and name the item.

### [r39] A closed item takes no note
While the status of an item is one of `delivered`, `refused` or `withdrawn`, if the person annotates the item, then the backlog service shall refuse the request and name the item.

### [r34] A closed item is not merged
While the status of an item is one of `delivered`, `refused` or `withdrawn`, if the person merges the item, then the backlog service shall refuse the request and name the item.

### [r35] A ready item that meets the readiness bar is checked again
While an item is `ready` and the item meets the readiness bar, when the person readies the item, the backlog service shall complete the request and keep the item.

### [r36] A ready item that does not meet the readiness bar is refused, naming each bar check it does not meet
While an item is `ready` and the item does not meet the readiness bar, if the person readies the item, then the backlog service shall refuse the request and name every bar check that the item does not meet.

### [r37] An item that is neither shaped nor ready is not readied
While an item is not `shaped` and the item is not `ready`, if the person readies the item, then the backlog service shall refuse the request and name the item.

### [r40] An item a requirement of which uses a construct the construct catalogue does not define is not readied
While an item is `shaped` and a requirement in the item uses a construct that has no catalogue entry, if the person readies the item, then the backlog service shall refuse the request and name the requirement and the construct.

### [r41] An item a model line of which violates a rule is not readied
While an item is `shaped` and a model line in the item violates a rule, if the person readies the item, then the backlog service shall refuse the request and name the model line and the rule.

### [r45] An item is not merged into a closed successor
While the status of a successor is one of `delivered`, `refused` or `withdrawn` and the status of an item is one of `idea`, `shaped`, `ready` or `needs-input`, if the person merges the item with the successor and a reason, then the backlog service shall refuse the request and name the successor.

### [r43] An item is not merged into itself
If the person merges a successor with the successor and a reason, then the backlog service shall refuse the request and name the successor.

### [r46] An in-batch item is not merged
While the status of an item is `in-batch`, if the person merges the item, then the backlog service shall refuse the request and name the item.

### [r47] An in-batch item takes no note
While the status of an item is `in-batch`, if the person annotates the item, then the backlog service shall refuse the request and name the item.

### [r49] A closed item is not retitled
While the status of an item is one of `delivered`, `refused` or `withdrawn`, if the person retitles the item, then the backlog service shall refuse the request and name the item.

### [r50] An item split keeps a new item that holds the chosen requirement and derives from it
While the status of an item is one of `idea` or `shaped` and the item holds a requirement, when the person splits the item with the requirement, the backlog service shall keep another item that holds the requirement and name the item.

### [r51] An item is not split with a requirement of another item
While a requirement is in an item and the status of another item is one of `idea` or `shaped`, if the person splits the item with the requirement, then the backlog service shall refuse the request and name the requirement.

### [r52] An item that is neither an idea nor shaped is not split
While the status of an item is not `idea` or `shaped`, if the person splits the item, then the backlog service shall refuse the request and name the item.

### [r53] A shaped item whose only lines are universal conditions that have a translation is readied
While an item is `shaped` and the item holds a universal condition and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r54] An item whose only lines are universal conditions is checked, naming a universal condition that has no translation
While an item is `shaped` and the item holds no requirement and a universal condition in the item has no translation, if the person readies the item, then the backlog service shall refuse the request and name the universal condition.

### [r59] An item allocated to a batch is in-batch
While an item is `ready`, when a session allocates the item, the backlog service shall set the status of the item to `in-batch`.

### [r56] An item delivered is delivered
While an item is `in-batch`, when a session delivers the item, the backlog service shall set the status of the item to `delivered`.

### [r57] An item restored is ready again
While an item is `in-batch`, when a session restores the item, the backlog service shall set the status of the item to `ready`.

### [r58] An item suspended needs input and keeps its question
While an item is `in-batch`, when a session suspends the item with a question, the backlog service shall set the status of the item to `needs-input` and keep the question on the item.

### [r60] Only a ready item is allocated
While an item is not `ready`, if a session allocates the item, then the backlog service shall refuse the request and name the item and the `item not ready` reason.

### [r61] Only an item in a batch is delivered
While an item is not `in-batch`, if a session delivers the item, then the backlog service shall refuse the request and name the item and the `item not in-batch` reason.

### [r62] Only an item in a batch is restored
While an item is not `in-batch`, if a session restores the item, then the backlog service shall refuse the request and name the item and the `item not in-batch` reason.

### [r63] Only an item in a batch is suspended
While an item is not `in-batch`, if a session suspends the item with a question, then the backlog service shall refuse the request and name the item and the `item not in-batch` reason.

### [r65] A shaped item whose only lines are moved terms is readied
While an item is `shaped` and the item moves a term and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r66] A shaped item whose ids a capability holds is readied
While an item is `shaped` and the item meets the readiness bar and a capability holds a requirement id that the item holds, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r67] A ready item whose ids a capability holds is readied again
While an item is `ready` and the item meets the readiness bar and a capability holds a requirement id that the item holds, when the person readies the item, the backlog service shall complete the request and keep the item.

### [r68] A shaped item whose only lines are pack imports is readied
While an item is `shaped` and the item imports a pack and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r69] A shaped item whose only lines are retired terms is readied
While an item is `shaped` and the item retires a term and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r70] An item that imports a pack and retires the term of the element a pack term spells is readied
While an item is `shaped` and the item imports a pack and the pack has a term and an element refers to the term and the term spells another element and the item retires another term that means the element and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r71] An item whose port line supports one of its core lines is readied
While an item is `shaped` and the item holds a port line and the item holds a core line and the port line supports the requirement id of the core line, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r72] An item whose port outcome no line handles is not readied
While an item is `shaped` and the item holds a port line that governs an operation and the operation has an operation outcome and no core line handles the operation outcome and no port line excludes the operation outcome, if the person readies the item, then the backlog service shall refuse the request and name the operation outcome and `v_pb2`.

### [r75] A shaped item whose only lines are model lines that move is readied
While an item is `shaped` and the item holds a model line that moves to a module and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r76] An item whose line performs another module's lifecycle transition is not readied
While an item is `shaped` and a module holds a lifecycle and the lifecycle has a transition and another module holds an operation that performs the transition and the item holds a core line that uses the operation, if the person readies the item, then the backlog service shall refuse the request and name the core line and `v_m9`.

### [r77] A layout file's shop directory holds the item an idea is noted as
While a context folder holds a layout file that has a shop directory, when the person notes an idea, the backlog service shall keep an item in the shop directory of the layout file.

### [r78] A shaped item whose requirement uses a term of a module the item imports is readied
While an item is `shaped` and the item imports a module and the module holds a term and the item holds a requirement that uses the term, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r80] A session that starts is not told of a delivered, refused or withdrawn item
While an item is one of `delivered`, `refused` or `withdrawn`, when a session starts, the backlog service shall not notify the session of the item.

### [r82] A session that starts is told every batch not merged or abandoned
While a batch is not `merged` or `abandoned`, when a session starts, the backlog service shall notify the session of the batch.

### [r83] A session that starts is not told of a merged or abandoned batch
While a batch is one of `merged` or `abandoned`, when a session starts, the backlog service shall not notify the session of the batch.

### [r84] An item linked to a report names the report, and the report names the item
When the person links an item to a report, the backlog service shall keep the item that refers to the report and keep the report that refers to the item.

### [r85] A report is not linked to an item that does not exist
If the person links an item that does not exist to a report, then the backlog service shall refuse the request and name the item.

### [r87] A report unlinked from an item no longer names the item
While a report refers to an item, when the person unlinks the item from the report, the backlog service shall keep a report that does not refer to the item.

### [r88] An item unlinked from a report no longer names the report
While an item refers to a report, when the person unlinks the item from the report, the backlog service shall keep an item that does not refer to the report.

### [r90] A report is told when an item it refers to is readied
While an item refers to a report and the item is `shaped` and the item meets the readiness bar, when the person readies the item, the backlog service shall keep an entry on the report.

### [r91] A report is told when an item it refers to goes into a batch
While an item refers to a report and the item is `ready`, when a session allocates the item, the backlog service shall keep an entry on the report.

### [r92] A report is told when an item it refers to is delivered
While an item refers to a report and the item is `in-batch`, when a session delivers the item, the backlog service shall keep an entry on the report.

### [r93] A report is told when an item it refers to is withdrawn, and why
While an item refers to a report and the status of the item is one of `idea`, `shaped`, `ready` or `needs-input`, when the person withdraws the item with a reason, the backlog service shall keep an entry on the report that holds the reason.

### [r94] A report is closed when the last item it waits on is delivered
While an item is `in-batch` and the item refers to a report and one item that the report refers to is not `delivered` or `withdrawn`, when a session delivers the item, the backlog service shall set the status of the report to `closed`.

### [r95] A report is closed when the last item it waits on is withdrawn
While the status of an item is one of `idea`, `shaped`, `ready` or `needs-input` and the item refers to a report and one item that the report refers to is not `delivered` or `withdrawn`, when the person withdraws the item with a reason, the backlog service shall set the status of the report to `closed`.

### [r96] A report stays open while another item it refers to is not delivered or withdrawn
While an item is `in-batch` and the item refers to a report and at least two items that the report refers to are not `delivered` or `withdrawn`, when a session delivers the item, the backlog service shall not set the status of the report to `closed`.

### [r97] The reports listed are every open report that no item refers to
While a report is `open` and the report refers to no item, when the person lists the reports, the backlog service shall return the report.

### [r98] A report answered holds the answer and stays open
While a report is `open`, when the person answers the report with an answer, the backlog service shall keep the answer of the report and not set the status of the report to `closed`.

### [r99] A report declined holds the reason and is closed
While a report is `open`, when the person declines the report with a reason, the backlog service shall set the status of the report to `closed` and keep the reason of the report.

### [r100] A report declined as a duplicate names its original
While a report is `open`, when the person declines the report with a reason and an original, the backlog service shall set the status of the report to `closed` and keep the report that duplicates the original.

### [r101] A report taken in as a new item and the item refer to each other
When the person takes in a report, the backlog service shall keep an item that refers to the report and keep the report that refers to the item.

### [r102] A report taken in to an item with a note and the item refer to each other
When the person takes in a report to an item with a shaping note, the backlog service shall keep the item that refers to the report, keep the report that refers to the item and keep the item that has the shaping note.

### [r105] A message a session displays is unchanged for an item that does not exist
While an item does not exist, when a session displays a message that mentions the item, the backlog service shall return the message and not change the message.

### [r106] A message a session displays gives the short title of each item it mentions after its first mention only
While an item exists and a message holds a first mention of the item, when a session displays the message, the backlog service shall return the message and one short title of the item that follows the first mention.

### [r108] An item's term that violates a rule is named though a term already in the specification violates the rule alike
While an item is `shaped` and a term in the item violates a rule and a module holds a different term that violates the rule, if the person readies the item, then the backlog service shall refuse the request and name the term and the rule.

### [r109] A shaped item whose requirement uses a term of the shared vocabulary that it holds is readied
While an item is `shaped` and the item holds a term of the shared vocabulary and the item holds a requirement that uses the term and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r114] A session that starts is told every context request not delivered, refused or withdrawn with its title
While a context request is not `delivered`, `refused` or `withdrawn`, when a session starts, the backlog service shall notify the session of the context request and every title of the context request.

### [r116] A message a session displays gives the short title of each context request it mentions after its first mention only
While a context request exists and a message holds a first mention of the context request, when a session displays the message, the backlog service shall return the message and one short title of the context request that follows the first mention.

### [r117] No idea is noted while this repository has no git identity
While the git identity does not exist, if the person notes an idea, then the backlog service shall refuse the request and name the git identity.

### [r119] A message a session displays keeps each code span it holds as written, with no title added
When a session displays a message that holds a code span, the backlog service shall return the message and not change the code span.

### [r118] A message a session displays keeps each code block it holds as written, with no title added
When a session displays a message that holds a code block, the backlog service shall return the message and not change the code block.

### [r120] An idea is kept while the shared store rejects a change, naming the store's rejection
While the shared store is `rejecting`, when the person notes an idea, the backlog service shall keep an item whose status is `idea`, name the shared store and the rejection of the shared store and complete the request.

### [r121] An idea kept while the shared store holds a change this repository lacks names pull first
While the shared store is `rejecting` and the shared store holds a kept change that this repository does not hold, when the person notes an idea, the backlog service shall keep an item whose status is `idea`, name the shared store, the rejection of the shared store and `pull first` and complete the request.

### [r122] An open item placed in a capability belongs to it
While a capability exists and the status of an item is one of `idea`, `shaped`, `ready`, `in-batch` or `needs-input`, when the person places the item in the capability, the backlog service shall keep the item that belongs to the capability.

### [r123] An item is not placed in a capability that does not exist
If the person places an item in a capability that does not exist, then the backlog service shall refuse the request and name the capability.

### [r124] A closed item is not placed in a capability
While the status of an item is one of `delivered`, `refused` or `withdrawn`, if the person places the item in a capability, then the backlog service shall refuse the request and name the item.

### [r125] The backlog gives the capability each item belongs to
While an item belongs to a capability, when the person lists the backlog, the backlog service shall return the item and the capability that the item belongs to.

### [r126] An item shown gives the capability it belongs to
While an item belongs to a capability, when the person shows the item, the backlog service shall return the capability that the item belongs to.

### [r128] A new item's id has a number above every item id of the backlog, of either form, so no number is taken twice
While an item has an item id, when the person notes an idea, the backlog service shall keep another item whose item id exceeds the item id of the item.

### [r129] An item whose id takes the item id form is shown
While an item has an item id that conforms to the item id form, when the person shows the item, the backlog service shall return the item.

### [r130] After an item of the earlier id form, b<n>, a new item takes the item id form, i<n>, and the earlier item keeps its id
While an item has an item id that conforms to the earlier item id form, when the person notes an idea, the backlog service shall keep another item whose item id conforms to the item id form and not change the item id of the item.

### [r135] A readied item's line that an If line takes precedence over is named with every If line over it
While the status of an item is one of `shaped` or `ready` and the item meets the readiness bar and a requirement overrides another requirement and the requirement is in the item, when the person readies the item, the backlog service shall name the requirement and every requirement that overrides the requirement and complete the request.

### [r136] A line that an If line of a readied item takes precedence over is named with every If line of the item over it
While the status of an item is one of `shaped` or `ready` and the item meets the readiness bar and a requirement in the item overrides another requirement, when the person readies the item, the backlog service shall name the requirement and every requirement in the item that overrides the requirement and complete the request.

### [r137] An item whose line could never apply, since an If line over it holds in its every state, is refused, naming both lines
While the status of an item is one of `shaped` or `ready` and a requirement covers another requirement and the requirement is in the item, if the person readies the item, then the backlog service shall refuse the request and name the requirement and every requirement that covers the requirement.

### [r138] An item whose If line holds in every state of a line it takes precedence over, so that line could never apply, is refused, naming both lines
While the status of an item is one of `shaped` or `ready` and a requirement in the item covers another requirement, if the person readies the item, then the backlog service shall refuse the request and name the requirement and every requirement in the item that covers the requirement.

### [r144] A session that starts is told every shaped or ready item within the names limit
While the status of an item is one of `shaped`, `ready` or `needs-input` and the item does not overflow the names limit, when a session starts, the backlog service shall notify the session of the item and every title of the item.

### [r145] A session that starts is told the names listing in place of a shaped or ready item past the names limit
While the status of an item is one of `shaped`, `ready` or `needs-input` and the item overflows the names limit, when a session starts, the backlog service shall not notify the session of the item and notify the session of the names listing.

### [r146] A session that starts is told the names listing in place of an idea, an item in a batch or an item that needs input
While the status of an item is one of `idea` or `in-batch`, when a session starts, the backlog service shall not notify the session of the item and notify the session of the names listing.

### [r147] An item described with a plain title and a benefit keeps both
When the person describes an item with a plain title and a benefit, the backlog service shall keep the plain title of the item and the benefit of the item.

### [r148] An item described with a plain title over the plain title limit is refused
If the person describes an item with a plain title that exceeds the plain title limit, then the backlog service shall refuse the request and name the plain title and the plain title limit.

### [r149] An item shown gives its plain title and its benefit
While an item has a plain title and the item has a benefit, when the person shows the item, the backlog service shall return the plain title of the item and the benefit of the item.

### [r150] An item given the go-ahead has its go-ahead granted
When the person gives the go-ahead to an item, the backlog service shall set the go-ahead of the item to `granted` and complete the request.

### [r151] An item whose go-ahead is withdrawn has its go-ahead withheld
While the go-ahead of an item is `granted`, when the person withdraws the go-ahead of the item, the backlog service shall set the go-ahead of the item to `withheld` and complete the request.

### [r163] A refined item shaped becomes shaped
While an item is `refined`, when a session shapes the item, the backlog service shall set the status of the item to `shaped`.

### [r164] Only a refined item is shaped
While an item is not `refined`, if a session shapes the item, then the backlog service shall refuse the request and name the item.

### [r165] An idea refined with a note becomes refined
While the status of an item is `idea`, when a session refines the item with a note, the backlog service shall set the status of the item to `refined` and keep the item.

### [r153] Only an idea is refined
While the status of an item is not `idea`, if a session refines the item, then the backlog service shall refuse the request and name the item.

### [r154] An idea is not refined without a note
While the status of an item is `idea`, if a session refines the item without a note, then the backlog service shall refuse the request and name the note.

### [r155] A refined or shaped item sent back with a question becomes an idea that keeps the question
While the status of an item is one of `refined` or `shaped`, when a session sends back the item with a question, the backlog service shall set the status of the item to `idea` and keep the question on the item.

### [r156] Only a refined or shaped item is sent back
While the status of an item is not `refined` or `shaped`, if a session sends back the item, then the backlog service shall refuse the request and name the item.

### [r157] An idea, a refined item or a shaped item declined becomes refused
While the status of an item is one of `idea`, `refined` or `shaped`, when the person declines the item, the backlog service shall set the status of the item to `refused`.

### [r158] A note on an open item, a refined one among them, is kept
While the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person annotates the item with a note, the backlog service shall keep the item.

### [r159] An open item withdrawn, a refined one among them, becomes withdrawn
While the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person withdraws the item with a reason, the backlog service shall set the status of the item to `withdrawn` and keep the item.

### [r160] An open item merged into a successor, a refined one among them, becomes withdrawn
While a successor exists and the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person merges the item with the successor and a reason, the backlog service shall set the status of the item to `withdrawn` and keep the item.

### [r161] An open item retitled, a refined one among them, keeps the new title
While the status of an item is one of `idea`, `refined`, `shaped`, `ready`, `in-batch` or `needs-input`, when the person retitles the item with a title, the backlog service shall keep the item and the title of the item.

### [r162] A refined item shaped that refers to a report keeps an entry on the report
While an item refers to a report and the item is `refined`, when a session shapes the item, the backlog service shall keep an entry on the report.

### [r166] A shaped item whose only line is an upstream entry is readied
While an item is `shaped` and the item holds an upstream entry and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r167] An item whose model line adds an operation it neither exposes nor withholds is not readied, in a bounded context with a command line
While an item is `shaped` and the cli of this bounded context is `present` and the item holds a model line that specifies an operation and the domain model does not hold the operation and the item holds no operation table of the operation and the item does not hold the operation, if the person readies the item, then the backlog service shall refuse the request and name the operation.

### [r168] In a bounded context with no command line, an item whose model line adds an operation is readied with no table and no withholding
While an item is `shaped` and the item meets the readiness bar and the cli of this bounded context is `absent` and the item holds a model line that specifies an operation and the domain model does not hold the operation and the item holds no operation table of the operation, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r169] A shaped item readied while another request changes it keeps that change
While an item is `shaped` and the item meets the readiness bar and an intervening change touches the item, when the person readies the item, the backlog service shall set the status of the item to `ready` and keep the intervening change.

### [r170] A ready item readied again while another request changes it keeps that change
While an item is `ready` and the item meets the readiness bar and an intervening change touches the item, when the person readies the item, the backlog service shall complete the request and keep the intervening change.

### [r171] An item that exposes an operation neither its model lines nor the domain model hold is not readied
While an item is `shaped` and the item holds an operation table of an operation and the domain model does not hold the operation and the item holds no model line that specifies the operation, if the person readies the item, then the backlog service shall refuse the request and name the operation.

### [r172] An item that withholds an operation neither its model lines nor the domain model hold is not readied
While an item is `shaped` and the item holds an operation and the domain model does not hold the operation and the item holds no model line that specifies the operation, if the person readies the item, then the backlog service shall refuse the request and name the operation.

### [r174] The backlog gives each item not yet delivered under its epic
While an epic holds an item whose status is not `delivered`, when the person lists the backlog, the backlog service shall return the item and the epic that holds the item.

### [r177] An item is not readied while a capability is still in requirement groups, naming the capability
While an item is `shaped` and a requirement group has a requirement of a capability, if the person readies the item, then the backlog service shall refuse the request and name the capability.

### [r178] An item a requirement of which violates a rule is not readied, naming the requirement and the rule
While an item is `shaped` and a requirement in the item violates a rule, if the person readies the item, then the backlog service shall refuse the request and name the requirement and the rule.

### [r179] An item whose requirement shares a requirement title with another of its capability is not readied
While an item is `shaped` and a requirement of a capability has a requirement title and the item holds another requirement of the capability that has the requirement title, if the person readies the item, then the backlog service shall refuse the request and name the requirement title.

### [r180] A shaped item whose only lines dedicate requirements to jobs is readied
While an item is `shaped` and a requirement serves a job and the item holds the requirement id of the requirement and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r181] A message a session displays gives the requirement title of each requirement it mentions
While a capability has a requirement, when a session displays a message that mentions the requirement, the backlog service shall return the message and the requirement title of the requirement.

### [r182] A readied item's requirement that acts on a node of an operation's graph and joins no operation is refused, naming the requirement and the graph declaration
While an item is `shaped` and a requirement in the item joins no operation and the requirement requests an operation and the requirement has a replied operation and a graph declaration holds another requirement that requests the replied operation, if the person readies the item, then the backlog service shall refuse the request and name the requirement and the graph declaration.

### [r183] A readied item's requirement that reaches an outcome of an operation's graph and joins no operation is refused, naming the requirement and the graph declaration
While an item is `shaped` and a requirement in the item joins no operation and the requirement reaches an operation outcome of an operation that has a graph declaration, if the person readies the item, then the backlog service shall refuse the request and name the requirement and the graph declaration.

### [r184] An item a requirement of which has no scenario is not readied, naming the requirement and its construct
While an item is `shaped` and a requirement in the item has no scenario and the requirement uses a construct, if the person readies the item, then the backlog service shall refuse the request and name the requirement, the construct and `v_s3`.

### [r185] The items a shaped item depends on are laid in the order of their dependencies when it is readied
While an item is not `delivered` and the item holds a term and a dependency on the item exists and a prerequisite has the dependency and the prerequisite is not `delivered` and the prerequisite holds a requirement that uses the term and another item has a dependency on the prerequisite and the item is `shaped` and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r186] A shaped item whose port line supports a core line of an undelivered item it depends on is readied
While a prerequisite is not `delivered` and the prerequisite holds a core line and an item has a dependency on the prerequisite and the item is `shaped` and the item holds a port line and the port line supports the requirement id of the core line and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r187] An item that depends on an undelivered item that does not meet the readiness bar is refused naming that item
While a prerequisite is not `delivered` and the prerequisite does not meet the readiness bar and an item has a dependency on the prerequisite and the status of the item is one of `shaped` or `ready`, if the person readies the item, then the backlog service shall refuse the request and name the prerequisite.

### [r188] A line of an undelivered item that a readied item depends on is not named with an If line over it
While a prerequisite is not `delivered` and an item has a dependency on the prerequisite and the status of the item is one of `shaped` or `ready` and the item meets the readiness bar and no requirement in the item overrides a requirement in the prerequisite and no requirement in the prerequisite overrides a requirement in the item and a requirement overrides a requirement in the prerequisite and the item does not hold the requirement, when the person readies the item, the backlog service shall not name the requirement.

### [r189] A shaped item whose requirement uses a term of an undelivered item it depends on is readied
While a prerequisite is not `delivered` and the prerequisite holds a term and an item has a dependency on the prerequisite and the item is `shaped` and the item holds a requirement that uses the term and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [r190] A readied item's line that relates a thing to itself is named with the words
While the status of an item is one of `shaped` or `ready` and the item meets the readiness bar and a requirement in the item has a self-relation, when the person readies the item, the backlog service shall name the requirement and every self-relation of the requirement and complete the request.

### [r191] A readied item's line that compares a value with itself is named with the words
While the status of an item is one of `shaped` or `ready` and the item meets the readiness bar and a requirement in the item has a self-comparison, when the person readies the item, the backlog service shall name the requirement and every self-comparison of the requirement and complete the request.

### [r192] An item split takes each list entry of the chosen requirement into the new item
While the status of an item is one of `idea` or `shaped` and the item holds a requirement and the item holds a list entry for the requirement, when the person splits the item with the requirement, the backlog service shall not keep the list entry in the item and keep another item that holds the list entry.

### [r193] An item split keeps each list entry of a requirement that stays, in the item alone
While the status of an item is one of `idea` or `shaped` and the item holds a requirement and the item holds a list entry for the requirement, when the person splits the item with another requirement in the item, the backlog service shall keep the list entry in the item and keep another item that does not hold the list entry.

### [r194] An item linked to a quote names the quote
When the person links an item to a quote, the backlog service shall keep the item that refers to the quote.

### [r195] An item linked to a decision names the decision
When the person links an item to a design-decision, the backlog service shall keep the item that refers to the design-decision.

### [r196] A dependency is kept in the item that has it, never in the prerequisite too
When the person links an item with a prerequisite, the backlog service shall not change the prerequisite.

### [r197] An item is not linked to a quote that does not exist
If the person links an item to a quote that does not exist, then the backlog service shall refuse the request and name the quote.

### [r198] An item is not linked to a decision that does not exist
If the person links an item to a design-decision that does not exist, then the backlog service shall refuse the request and name the design-decision.

### [r199] An item is not linked to a report that does not exist
If the person links an item to a report that does not exist, then the backlog service shall refuse the request and name the report.

### [r200] A quote is not linked to an item that does not exist
If the person links an item that does not exist to a quote, then the backlog service shall refuse the request and name the item.

### [r201] A decision is not linked to an item that does not exist
If the person links an item that does not exist to a design-decision, then the backlog service shall refuse the request and name the item.

### [r202] An item is not made to depend on an item that does not exist
If the person links an item with a prerequisite that does not exist, then the backlog service shall refuse the request and name the prerequisite.

### [r203] An item unlinked from a quote no longer names the quote
While an item refers to a quote, when the person unlinks the item from the quote, the backlog service shall keep an item that does not refer to the quote.

### [r204] An item unlinked from a decision no longer names the decision
While an item refers to a design-decision, when the person unlinks the item from the design-decision, the backlog service shall keep an item that does not refer to the design-decision.

### [r206] An item shown gives every item that depends on it
While an item has a dependency on a prerequisite, when the person shows the prerequisite, the backlog service shall return every item that has a dependency on the prerequisite.

### [r207] A merged item shown gives the item it was merged into
While a successor replaces an item, when the person shows the item, the backlog service shall return the successor.

### [r208] An item shown gives the epic that holds it
While an epic holds an item, when the person shows the item, the backlog service shall return the epic that holds the item.

### [r209] An item shown gives every batch that holds it
While a batch holds an item, when the person shows the item, the backlog service shall return every batch that holds the item.

### [r210] An idea noted as coming from a quote keeps it as the item's origin
While an origin names a quote, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.

### [r211] An idea noted as coming from a report keeps it as the item's origin
While an origin names a report, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.

### [r212] An idea noted as coming from a review finding keeps it as the item's origin
While an origin names a review finding, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.

### [r213] An idea noted as coming from a batch keeps it as the item's origin
While an origin names a batch, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.

### [r214] An idea noted as coming from an observation keeps it as the item's origin
While an origin names an observation, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.

### [r216] An idea noted as coming from a context request keeps it as the item's origin
While an origin names a context request, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.

### [r217] An idea noted as coming from a job of the product keeps it as the item's origin
While an origin names a job, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.

### [r218] An idea noted as coming from a slice of the product's work keeps it as the item's origin
While an origin names a slice, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.

### [r219] An idea noted as coming from another item keeps it as the item's origin
While an origin names an item, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.

### [r220] An idea is not noted with an origin that does not exist
If the person notes an idea with an origin that does not exist, then the backlog service shall refuse the request and name the origin.

### [r221] An open item is given its origin after it was noted
While the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person links the item to an origin, the backlog service shall keep the item that has the origin.

### [r222] An item given another origin has that one alone
While the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input` and the item has an origin, when the person links the item to another origin, the backlog service shall keep an item that has one origin.

### [r223] An item that is not open is not given an origin
While the status of an item is one of `in-batch`, `delivered`, `refused` or `withdrawn`, if the person links the item to an origin, then the backlog service shall refuse the request and name the item.

### [r224] An item is not given an origin that does not exist
If the person links an item to an origin that does not exist, then the backlog service shall refuse the request and name the origin.

### [r225] An origin is not given to an item that does not exist
If the person links an item that does not exist to an origin, then the backlog service shall refuse the request and name the item.

### [r226] An item split from another has that item as its origin
While the status of an item is one of `idea` or `shaped` and the item holds a requirement, when the person splits the item with the requirement, the backlog service shall keep another item that has an origin that names the item.

### [r227] An item written from a report taken in has the report as its origin
When the person takes in a report, the backlog service shall keep an item that has an origin that names the report.

### [r228] An item another is merged into keeps its own origin
While a successor has an origin and the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person merges the item with the successor and a reason, the backlog service shall not change the origin of the successor.

### [r229] An item shown gives its origin
While an item has an origin, when the person shows the item, the backlog service shall return the origin of the item.

### [r230] An item shown that came from another item gives the chain of origins back from that item
While an item has an origin that names another item, when the person shows the item, the backlog service shall return the origin of the item and every origin that the origin leads back to.

### [r231] An item shown that came from a review finding gives the finding's item and the chain of origins back from it
While an item has an origin that names a review finding and the review finding cites another item, when the person shows the item, the backlog service shall return the origin of the item, the item that the review finding cites and every origin that the origin leads back to.

### [r232] An item that came from a quote or a report is human
While an item has an origin and the origin names a quote or the origin names a report, when the person shows the item, the backlog service shall return the item whose provenance is `human`.

### [r233] An item that came from a review finding, a batch or an observation is self
While an item has an origin and the origin names a review finding or the origin names a batch or the origin names an observation, when the person shows the item, the backlog service shall return the item whose provenance is `self`.

### [r234] An item that came from a context request is of the other bounded context
While an item has an origin and the origin names a context request, when the person shows the item, the backlog service shall return the item whose provenance is `other-bounded-context`.

### [r235] An item that came from a job or a slice is of the product
While an item has an origin and the origin names a job or the origin names a slice, when the person shows the item, the backlog service shall return the item whose provenance is `product`.

### [r236] An item that came from a human item is human
While the provenance of a source item is `human` and an item has an origin that names the source item, when the person shows the item, the backlog service shall return the item whose provenance is `human`.

### [r237] An item that came from a self item is self
While the provenance of a source item is `self` and an item has an origin that names the source item, when the person shows the item, the backlog service shall return the item whose provenance is `self`.

### [r238] An item that came from an item of another bounded context is of the other bounded context
While the provenance of a source item is `other-bounded-context` and an item has an origin that names the source item, when the person shows the item, the backlog service shall return the item whose provenance is `other-bounded-context`.

### [r239] An item that came from an item of the product is of the product
While the provenance of a source item is `product` and an item has an origin that names the source item, when the person shows the item, the backlog service shall return the item whose provenance is `product`.

### [r240] An idea a session notes as self is kept as self
When a session notes an idea with the provenance `self`, the backlog service shall keep an item whose provenance is `self`.

### [r241] An idea noted with no origin that no one says is self has a provenance not known
When the person notes an idea without an origin and a provenance, the backlog service shall keep an item whose provenance is `not-known`.

### [r242] An idea is not noted with the product chosen as its provenance
If the person notes an idea with the provenance `product`, then the backlog service shall refuse the request and name the provenance.

### [r243] An item from another bounded context or the product, not fully rated, ranks ahead of every other item
While every item is `shaped` and the provenance of an item is one of `other-bounded-context` or `product` and the item has no value or the item has no urgency or the item has no size, when the person lists the backlog, the backlog service shall return the item that every item whose provenance is not `other-bounded-context` and whose provenance is not `product` follows.

### [r244] An item from another bounded context or the product rated with no urgency takes high urgency
While the provenance of an item is one of `other-bounded-context` or `product` and the item has no urgency, when the person rates the item with the value `high-value` and the size `small`, the backlog service shall set the urgency of the item to `high-urgency` and keep the item.

### [r245] An item shown gives its title, its provenance and every link it holds, by type
When the person shows an item, the backlog service shall return the title of the item, the provenance of the item, every quote that the item refers to, every design-decision that the item refers to, every report that the item refers to, every context request that the item refers to and every dependency of the item.

### [r246] An item a new line of which has a scenario that passes before the item is built is not readied, the line named
While the status of an item is one of `shaped` or `ready` and the item meets the readiness bar and a requirement in the item retires no requirement id and no graph declaration holds the requirement and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a scratch copy of the item, if the person readies the item, then the backlog service shall refuse the request and name the requirement and the scenario.

### [r247] Two ideas noted at once are both kept, each under an item id of its own
While a concurrent change touches an item and the item has an item id, when the person notes an idea, the backlog service shall keep the concurrent change and keep another item that has a different item id.

### [r248] A message a session displays gives a batch it mentions with a context name the items of that bounded context's batch
While a context folder has a context name and the context folder holds a batch and the batch holds an item and a batch mention mentions the batch and the batch mention has the context name, when a session displays a message that holds the batch mention, the backlog service shall return the message and the item id of the item, not return a title of the item and return the number of items that the batch holds.

### [r249] A message a session displays gives a batch it mentions with no context name the items of the batch of the context the session works in
While a session works in a context folder and the context folder holds a batch and the batch holds an item and a batch mention mentions the batch and the batch mention has no context name, when the session displays a message that holds the batch mention, the backlog service shall return the message and the item id of the item, not return a title of the item and return the number of items that the batch holds.

### [r251] A message a session displays in a shop folder is unchanged for a batch it mentions with no context name
While a session works in a shop folder and a record context records the shop folder and the shop folder holds a shop file that holds a context folder and the context folder holds a batch and the batch holds an item and a batch mention mentions the batch and the batch mention has no context name, when the session displays a message that holds the batch mention, the backlog service shall return the message and not change the message.

### [r252] A message a session displays is unchanged for a batch it mentions with the context name of a bounded context that holds no such batch
While a session works in a context folder and the context folder holds a batch and the batch holds an item and a batch mention mentions the batch and another context folder that holds no batch has a context name and the batch mention has the context name, when the session displays a message that holds the batch mention, the backlog service shall return the message and not change the message.

### [r253] An item whose specification with its lines laid in holds a violation is not readied, naming the rule and the violation detail; a graph node binding missing, or left of an operation the item retires, is the batch's
While an item is `shaped` and the specification of the item holds a violation of a rule and the cause of the violation is not `unbound graph node` or `node binding of a retired operation`, if the person readies the item, then the backlog service shall refuse the request and name the rule and the violation detail of the violation.

