---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/items
kind: capability
title: Items
narrator: the person
group: service
module: tracking
specifies: object item, service backlog, the readiness policy
language: codified-2
retired: [g3, r3, g18, r18, g33, r33, g64, r64, g73, r73, g29, r29, g12, r12, g103, r103, g104, r104, g22, r22, g81, r81, g79, r79, g134, r134, g14, r14, g15, r15, g27, r27, g19, r19, g38, r38, g42, r42, g44, r44, g48, r48, g89, r89, g133, r133]
unbuilt: [r173]
---

# Items

## Purpose
The backlog's items through their lifecycle: noted as ideas, shaped, rated, linked, readied against the readiness bar,
declined, withdrawn, answered and listed.

## Behaviour

### [g1] A shaped item that meets the readiness bar is readied
- [r1] While an item is `shaped` and the item meets the readiness bar, when the person readies the item, the backlog
  service shall set the status of the item to `ready`.

### [g2] An item that does not meet the readiness bar is refused, naming each bar check it does not meet
- [r2] While an item is `shaped` and the item does not meet the readiness bar, if the person readies the item, then the
  backlog service shall refuse the request and name every bar check that the item does not meet.

### [g4] Readying an item asks the person nothing
- [r4] When the person readies an item, the backlog service shall not ask a question.

### [g5] An item a term of which violates a rule is not readied
- [r5] While an item is `shaped` and a term in the item violates a rule, if the person readies the item, then the
  backlog service shall refuse the request and name the term and the rule.

### [g6] An item a requirement of which has no translation is not readied
- [r6] While an item is `shaped` and a requirement in the item has no translation, if the person readies the item, then
  the backlog service shall refuse the request and name the requirement.

### [g7] An item a universal condition of which has no translation is not readied
- [r7] While `universal` does not exist and an item is `shaped` and a universal condition in the item has no
  translation, if the person readies the item, then the backlog service shall refuse the request and name the universal
  condition.

### [g8] Every requirement of an item that has no parse and every one that has no translation is named at once
- [r8] While an item is `shaped` and a requirement in the item has no parse and a different requirement in the item has
  no translation, if the person readies the item, then the backlog service shall refuse the request and name every
  requirement in the item that has no parse and every requirement in the item that has no translation.

### [g9] A shaped item that holds a chore and no requirement is readied
- [r9] While an item is `shaped` and the item holds a chore and the item holds no requirement, when the person readies
  the item, the backlog service shall set the status of the item to `ready`.

### [g10] An item a requirement group of which violates a rule is not readied
- [r10] While an item is `shaped` and a requirement group in the item violates a rule, if the person readies the item,
  then the backlog service shall refuse the request and name the requirement group and the rule.

### [g11] A dependency linked to an item is kept
- [r11] When the person links an item, the backlog service shall keep a dependency on the item.

### [g13] An idea noted is kept as an item
- [r13] When the person notes an idea, the backlog service shall keep an item whose status is `idea`.

### [g16] An item rated keeps its value, urgency and size
- [r16] When the person rates an item with the value `high-value` and the urgency `low-urgency` and the size `small`,
  the backlog service shall set the value of the item to `high-value`, set the urgency of the item to `low-urgency`, set
  the size of the item to `small` and keep the item.

### [g17] The backlog gives an open item's dependencies
- [r17] While an item is not `delivered` and a dependency on the item exists and another item has the dependency, when
  the person lists the backlog, the backlog service shall return the item and the dependency.

### [g20] An item that needs input answered becomes shaped
- [r20] While the status of an item is `needs-input`, when the person answers the item, the backlog service shall set
  the status of the item to `shaped` and keep the item.

### [g21] The backlog gives the questions of an item that needs input
- [r21] While the status of an item is `needs-input`, when the person lists the backlog, the backlog service shall
  return the item and every question on the item.

### [g23] An idea is kept while the shared store does not answer
- [r23] While the shared store is `unreachable`, when the person notes an idea, the backlog service shall keep an item
  whose status is `idea`, name the shared store and complete the request.

### [g24] No idea is noted in the workspace of a task
- [r24] While this repository is in the workspace of a task, if the person notes an idea, then the backlog service shall
  refuse the request and name the task.

### [g25] An idea noted in a workspace keeps its shared workspace of another name
- [r25] While this repository is in a workspace that has a workspace name and the shared workspace of the workspace has
  a different workspace name, when the person notes an idea, the backlog service shall keep an item whose status is
  `idea` and keep the shared workspace.

### [g26] The backlog gives each item's title, status, provenance and ratings
- [r26] While an item exists, when the person lists the backlog, the backlog service shall return the item, the title of
  the item, the status of the item, the provenance of the item, the value of the item, the urgency of the item and the
  size of the item.

### [g28] The backlog names the note an idea with no shaping note waits on
- [r28] While the status of an item is `idea` and the item has no shaping note, when the person lists the backlog, the
  backlog service shall return the item and name the note.

### [g30] An item with a request line not settled is not readied
- [r30] While an item is `shaped` and a request line of the item is not `accepted`, `refused` or `withdrawn`, if a
  session readies the item, then the backlog service shall refuse the request and name the request line.

### [g31] A ready item reopened becomes shaped
- [r31] While an item is `ready`, when the person reopens the item, the backlog service shall set the status of the item to `shaped` and keep the item.

### [g32] Only a ready item is reopened
- [r32] While an item is not `ready`, if the person reopens the item, then the backlog service shall refuse the request and name the item.

### [g39] A closed item takes no note
- [r39] While the status of an item is one of `delivered`, `refused` or `withdrawn`, if the person annotates the item, then the backlog service shall refuse the request and name the item.

### [g34] A closed item is not merged
- [r34] While the status of an item is one of `delivered`, `refused` or `withdrawn`, if the person merges the item, then the backlog service shall refuse the request and name the item.

### [g35] A ready item that meets the readiness bar is checked again
- [r35] While an item is `ready` and the item meets the readiness bar, when the person readies the item, the backlog service shall complete the request and keep the item.

### [g36] A ready item that does not meet the readiness bar is refused, naming each bar check it does not meet
- [r36] While an item is `ready` and the item does not meet the readiness bar, if the person readies the item, then the backlog service shall refuse the request and name every bar check that the item does not meet.

### [g37] An item that is neither shaped nor ready is not readied
- [r37] While an item is not `shaped` and the item is not `ready`, if the person readies the item, then the backlog service shall refuse the request and name the item.

### [g40] An item a requirement of which uses a construct the construct catalogue does not define is not readied
- [r40] While an item is `shaped` and a requirement in the item uses a construct that has no catalogue entry, if the person readies the item, then the backlog service shall refuse the request and name the requirement and the construct.

### [g41] An item a model line of which violates a rule is not readied
- [r41] While an item is `shaped` and a model line in the item violates a rule, if the person readies the item, then the backlog service shall refuse the request and name the model line and the rule.

### [g45] An item is not merged into a closed successor
- [r45] While the status of a successor is one of `delivered`, `refused` or `withdrawn` and the status of an item is one of `idea`, `shaped`, `ready` or `needs-input`, if the person merges the item with the successor and a reason, then the backlog service shall refuse the request and name the successor.

### [g43] An item is not merged into itself
- [r43] If the person merges a successor with the successor and a reason, then the backlog service shall refuse the request and name the successor.

### [g46] An in-batch item is not merged
- [r46] While the status of an item is `in-batch`, if the person merges the item, then the backlog service shall refuse the request and name the item.

### [g47] An in-batch item takes no note
- [r47] While the status of an item is `in-batch`, if the person annotates the item, then the backlog service shall refuse the request and name the item.

### [g49] A closed item is not retitled
- [r49] While the status of an item is one of `delivered`, `refused` or `withdrawn`, if the person retitles the item, then the backlog service shall refuse the request and name the item.

### [g50] An item split keeps a new item that holds the chosen requirement and derives from it
- [r50] While the status of an item is one of `idea` or `shaped` and the item holds a requirement, when the person splits the item with the requirement, the backlog service shall keep another item that holds the requirement and name the item.

### [g51] An item is not split with a requirement of another item
- [r51] While a requirement is in an item and the status of another item is one of `idea` or `shaped`, if the person splits the item with the requirement, then the backlog service shall refuse the request and name the requirement.

### [g52] An item that is neither an idea nor shaped is not split
- [r52] While the status of an item is not `idea` or `shaped`, if the person splits the item, then the backlog service shall refuse the request and name the item.

### [g53] A shaped item whose only lines are universal conditions that have a translation is readied
- [r53] While an item is `shaped` and the item holds a universal condition and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g54] An item whose only lines are universal conditions is checked, naming a universal condition that has no translation
- [r54] While an item is `shaped` and the item holds no requirement and a universal condition in the item has no translation, if the person readies the item, then the backlog service shall refuse the request and name the universal condition.

### [g55] An item whose requirement group shares a group title with another of its capability is not readied
- [r55] While an item is `shaped` and a requirement group of a capability has a group title and the item holds another requirement group of the capability that has the group title, if the person readies the item, then the backlog service shall refuse the request and name the group title.

### [g59] An item allocated to a batch is in-batch
- [r59] While an item is `ready`, when a session allocates the item, the backlog service shall set the status of the item to `in-batch`.

### [g56] An item delivered is delivered
- [r56] While an item is `in-batch`, when a session delivers the item, the backlog service shall set the status of the item to `delivered`.

### [g57] An item restored is ready again
- [r57] While an item is `in-batch`, when a session restores the item, the backlog service shall set the status of the item to `ready`.

### [g58] An item suspended needs input and keeps its question
- [r58] While an item is `in-batch`, when a session suspends the item with a question, the backlog service shall set the status of the item to `needs-input` and keep the question on the item.

### [g60] Only a ready item is allocated
- [r60] While an item is not `ready`, if a session allocates the item, then the backlog service shall refuse the request and name the item and the `item not ready` reason.

### [g61] Only an item in a batch is delivered
- [r61] While an item is not `in-batch`, if a session delivers the item, then the backlog service shall refuse the request and name the item and the `item not in-batch` reason.

### [g62] Only an item in a batch is restored
- [r62] While an item is not `in-batch`, if a session restores the item, then the backlog service shall refuse the request and name the item and the `item not in-batch` reason.

### [g63] Only an item in a batch is suspended
- [r63] While an item is not `in-batch`, if a session suspends the item with a question, then the backlog service shall refuse the request and name the item and the `item not in-batch` reason.

### [g65] A shaped item whose only lines are moved terms is readied
- [r65] While an item is `shaped` and the item moves a term and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g66] A shaped item whose ids a capability holds is readied
- [r66] While an item is `shaped` and the item meets the readiness bar and a capability holds a requirement id that the item holds, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g67] A ready item whose ids a capability holds is readied again
- [r67] While an item is `ready` and the item meets the readiness bar and a capability holds a requirement id that the item holds, when the person readies the item, the backlog service shall complete the request and keep the item.

### [g68] A shaped item whose only lines are pack imports is readied
- [r68] While an item is `shaped` and the item imports a pack and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g69] A shaped item whose only lines are retired terms is readied
- [r69] While an item is `shaped` and the item retires a term and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g70] An item that imports a pack and retires the term of the element a pack term spells is readied
- [r70] While an item is `shaped` and the item imports a pack and the pack has a term and an element refers to the term and the term spells another element and the item retires another term that means the element and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g71] An item whose port line supports one of its core lines is readied
- [r71] While an item is `shaped` and the item holds a port line and the item holds a core line and the port line supports the requirement id of the core line, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g72] An item whose port outcome no line handles is not readied
- [r72] While an item is `shaped` and the item holds a port line that governs an operation and the operation has an operation outcome and no core line handles the operation outcome and no port line excludes the operation outcome, if the person readies the item, then the backlog service shall refuse the request and name the operation outcome and `v_pb2`.

### [g74] A shaped item whose only lines dedicate requirement groups to jobs is readied
- [r74] While an item is `shaped` and the item holds a requirement group that serves a job and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g75] A shaped item whose only lines are model lines that move is readied
- [r75] While an item is `shaped` and the item holds a model line that moves to a module and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g76] An item whose line performs another module's lifecycle transition is not readied
- [r76] While an item is `shaped` and a module holds a lifecycle and the lifecycle has a transition and another module holds an operation that performs the transition and the item holds a core line that uses the operation, if the person readies the item, then the backlog service shall refuse the request and name the core line and `v_m9`.

### [g77] A layout file's shop directory holds the item an idea is noted as
- [r77] While a context folder holds a layout file that has a shop directory, when the person notes an idea, the backlog service shall keep an item in the shop directory of the layout file.

### [g78] A shaped item whose requirement uses a term of a module the item imports is readied
- [r78] While an item is `shaped` and the item imports a module and the module holds a term and the item holds a requirement that uses the term, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g80] A session that starts is not told of a delivered, refused or withdrawn item
- [r80] While an item is one of `delivered`, `refused` or `withdrawn`, when a session starts, the backlog service shall not notify the session of the item.

### [g82] A session that starts is told every batch not merged or abandoned
- [r82] While a batch is not `merged` or `abandoned`, when a session starts, the backlog service shall notify the session of the batch.

### [g83] A session that starts is not told of a merged or abandoned batch
- [r83] While a batch is one of `merged` or `abandoned`, when a session starts, the backlog service shall not notify the session of the batch.

### [g84] An item linked to a report names the report, and the report names the item
- [r84] When the person links an item to a report, the backlog service shall keep the item that refers to the report and keep the report that refers to the item.

### [g85] A report is not linked to an item that does not exist
- [r85] If the person links an item that does not exist to a report, then the backlog service shall refuse the request and name the item.

### [g86] An item shown gives its title and its reports
- [r86] When the person shows an item, the backlog service shall return the title of the item and every report that the item refers to.

### [g87] A report unlinked from an item no longer names the item
- [r87] While a report refers to an item, when the person unlinks the item from the report, the backlog service shall keep a report that does not refer to the item.

### [g88] An item unlinked from a report no longer names the report
- [r88] While an item refers to a report, when the person unlinks the item from the report, the backlog service shall keep an item that does not refer to the report.

### [g90] A report is told when an item it refers to is readied
- [r90] While an item refers to a report and the item is `shaped` and the item meets the readiness bar, when the person readies the item, the backlog service shall keep an entry on the report.

### [g91] A report is told when an item it refers to goes into a batch
- [r91] While an item refers to a report and the item is `ready`, when a session allocates the item, the backlog service shall keep an entry on the report.

### [g92] A report is told when an item it refers to is delivered
- [r92] While an item refers to a report and the item is `in-batch`, when a session delivers the item, the backlog service shall keep an entry on the report.

### [g93] A report is told when an item it refers to is withdrawn, and why
- [r93] While an item refers to a report and the status of the item is one of `idea`, `shaped`, `ready` or `needs-input`, when the person withdraws the item with a reason, the backlog service shall keep an entry on the report that holds the reason.

### [g94] A report is closed when the last item it waits on is delivered
- [r94] While an item is `in-batch` and the item refers to a report and one item that the report refers to is not `delivered` or `withdrawn`, when a session delivers the item, the backlog service shall set the status of the report to `closed`.

### [g95] A report is closed when the last item it waits on is withdrawn
- [r95] While the status of an item is one of `idea`, `shaped`, `ready` or `needs-input` and the item refers to a report and one item that the report refers to is not `delivered` or `withdrawn`, when the person withdraws the item with a reason, the backlog service shall set the status of the report to `closed`.

### [g96] A report stays open while another item it refers to is not delivered or withdrawn
- [r96] While an item is `in-batch` and the item refers to a report and at least two items that the report refers to are not `delivered` or `withdrawn`, when a session delivers the item, the backlog service shall not set the status of the report to `closed`.

### [g97] The reports listed are every open report that no item refers to
- [r97] While a report is `open` and the report refers to no item, when the person lists the reports, the backlog service shall return the report.

### [g98] A report answered holds the answer and stays open
- [r98] While a report is `open`, when the person answers the report with an answer, the backlog service shall keep the answer of the report and not set the status of the report to `closed`.

### [g99] A report declined holds the reason and is closed
- [r99] While a report is `open`, when the person declines the report with a reason, the backlog service shall set the status of the report to `closed` and keep the reason of the report.

### [g100] A report declined as a duplicate names its original
- [r100] While a report is `open`, when the person declines the report with a reason and an original, the backlog service shall set the status of the report to `closed` and keep the report that duplicates the original.

### [g101] A report taken in as a new item and the item refer to each other
- [r101] When the person takes in a report, the backlog service shall keep an item that refers to the report and keep the report that refers to the item.

### [g102] A report taken in to an item with a note and the item refer to each other
- [r102] When the person takes in a report to an item with a shaping note, the backlog service shall keep the item that refers to the report, keep the report that refers to the item and keep the item that has the shaping note.

### [g105] A message a session displays is unchanged for an item that does not exist
- [r105] While an item does not exist, when a session displays a message that mentions the item, the backlog service shall return the message and not change the message.

### [g106] A message a session displays gives the short title of each item it mentions after its first mention only
- [r106] While an item exists and a message holds a first mention of the item, when a session displays the message, the backlog service shall return the message and one short title of the item that follows the first mention.

### [g107] A message a session displays gives the number of items and the item id of each item of a batch it mentions, not their titles
- [r107] While a batch holds an item, when a session displays a message that mentions the batch, the backlog service shall return the message and the item id of the item, not return a title of the item and return the number of items that the batch holds.

### [g108] An item's term that violates a rule is named though a term already in the specification violates the rule alike
- [r108] While an item is `shaped` and a term in the item violates a rule and a module holds a different term that violates the rule, if the person readies the item, then the backlog service shall refuse the request and name the term and the rule.

### [g109] A shaped item whose requirement uses a term of the shared vocabulary that it holds is readied
- [r109] While an item is `shaped` and the item holds a term of the shared vocabulary and the item holds a requirement that uses the term and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g111] An item taken in from another context and not fully rated ranks ahead of this context's own items
- [r111] While every item is `shaped` and the provenance of an item is one of `peer` or `product` and the item has no value or the item has no urgency or the item has no size, when the person lists the backlog, the backlog service shall return the item that every item whose provenance is `own` follows.

### [g110] An item taken in from another context rated with no urgency takes high urgency
- [r110] While the provenance of an item is one of `peer` or `product` and the item has no urgency, when the person rates the item with the value `high-value` and the size `small`, the backlog service shall set the urgency of the item to `high-urgency` and keep the item.

### [g114] A session that starts is told every context request not delivered, refused or withdrawn with its title
- [r114] While a context request is not `delivered`, `refused` or `withdrawn`, when a session starts, the backlog service shall notify the session of the context request and every title of the context request.

### [g116] A message a session displays gives the short title of each context request it mentions after its first mention only
- [r116] While a context request exists and a message holds a first mention of the context request, when a session displays the message, the backlog service shall return the message and one short title of the context request that follows the first mention.

### [g113] A message a session displays gives the group title of each requirement it mentions
- [r113] While a requirement group has a requirement, when a session displays a message that mentions the requirement, the backlog service shall return the message and the group title of the requirement group.

### [g117] No idea is noted while this repository has no git identity
- [r117] While the git identity does not exist, if the person notes an idea, then the backlog service shall refuse the request and name the git identity.

### [g119] A message a session displays keeps each code span it holds as written, with no title added
- [r119] When a session displays a message that holds a code span, the backlog service shall return the message and not change the code span.

### [g118] A message a session displays keeps each code block it holds as written, with no title added
- [r118] When a session displays a message that holds a code block, the backlog service shall return the message and not change the code block.

### [g120] An idea is kept while the shared store rejects a change, naming the store's rejection
- [r120] While the shared store is `rejecting`, when the person notes an idea, the backlog service shall keep an item whose status is `idea`, name the shared store and the rejection of the shared store and complete the request.

### [g121] An idea kept while the shared store holds a change this repository lacks names pull first
- [r121] While the shared store is `rejecting` and the shared store holds a kept change that this repository does not hold, when the person notes an idea, the backlog service shall keep an item whose status is `idea`, name the shared store, the rejection of the shared store and `pull first` and complete the request.

### [g122] An open item placed in a capability belongs to it
- [r122] While a capability exists and the status of an item is one of `idea`, `shaped`, `ready`, `in-batch` or `needs-input`, when the person places the item in the capability, the backlog service shall keep the item that belongs to the capability.

### [g123] An item is not placed in a capability that does not exist
- [r123] If the person places an item in a capability that does not exist, then the backlog service shall refuse the request and name the capability.

### [g124] A closed item is not placed in a capability
- [r124] While the status of an item is one of `delivered`, `refused` or `withdrawn`, if the person places the item in a capability, then the backlog service shall refuse the request and name the item.

### [g125] The backlog gives the capability each item belongs to
- [r125] While an item belongs to a capability, when the person lists the backlog, the backlog service shall return the item and the capability that the item belongs to.

### [g126] An item shown gives the capability it belongs to
- [r126] While an item belongs to a capability, when the person shows the item, the backlog service shall return the capability that the item belongs to.

### [g128] A new item's id has a number above every item id of the backlog, of either form, so no number is taken twice
- [r128] While an item has an item id, when the person notes an idea, the backlog service shall keep another item whose item id exceeds the item id of the item.

### [g129] An item whose id takes the item id form is shown
- [r129] While an item has an item id that conforms to the item id form, when the person shows the item, the backlog service shall return the item.

### [g130] After an item of the earlier id form, b<n>, a new item takes the item id form, i<n>, and the earlier item keeps its id
- [r130] While an item has an item id that conforms to the earlier item id form, when the person notes an idea, the backlog service shall keep another item whose item id conforms to the item id form and not change the item id of the item.

### [g131] A readied item's group that acts on a node of an operation's graph and joins no operation is refused, naming the group and the graph declaration
- [r131] While an item is `shaped` and a requirement group in the item joins no operation and a requirement of the requirement group requests an operation and the requirement has a replied operation and a graph declaration holds a requirement that requests the replied operation, if the person readies the item, then the backlog service shall refuse the request and name the requirement group and the graph declaration.

### [g132] A readied item's group that reaches an outcome of an operation's graph and joins no operation is refused, naming the group and the graph declaration
- [r132] While an item is `shaped` and a requirement group in the item joins no operation and a requirement of the requirement group reaches an operation outcome of an operation that has a graph declaration, if the person readies the item, then the backlog service shall refuse the request and name the requirement group and the graph declaration.

### [g135] A readied item's line that an If line takes precedence over is named with every If line over it
- [r135] While the status of an item is one of `shaped` or `ready` and the item meets the readiness bar and a requirement overrides another requirement and the requirement is in the item, when the person readies the item, the backlog service shall name the requirement and every requirement that overrides the requirement and complete the request.

### [g136] A line that an If line of a readied item takes precedence over is named with every If line of the item over it
- [r136] While the status of an item is one of `shaped` or `ready` and the item meets the readiness bar and a requirement in the item overrides another requirement, when the person readies the item, the backlog service shall name the requirement and every requirement in the item that overrides the requirement and complete the request.

### [g137] An item whose line could never apply, since an If line over it holds in its every state, is refused, naming both lines
- [r137] While the status of an item is one of `shaped` or `ready` and a requirement covers another requirement and the requirement is in the item, if the person readies the item, then the backlog service shall refuse the request and name the requirement and every requirement that covers the requirement.

### [g138] An item whose If line holds in every state of a line it takes precedence over, so that line could never apply, is refused, naming both lines
- [r138] While the status of an item is one of `shaped` or `ready` and a requirement in the item covers another requirement, if the person readies the item, then the backlog service shall refuse the request and name the requirement and every requirement in the item that covers the requirement.

### [g139] An item placed under a product feature moves it forward
- [r139] When the person places an item under a product feature, the backlog service shall keep the item that moves forward the product feature and complete the request.

### [g140] An item placed under a product feature the product does not hold is refused
- [r140] If the person places an item under a product feature that is not in the product, then the backlog service shall refuse the request and name the product feature.

### [g141] An item placed under a second product feature moves only that one forward
- [r141] While an item moves forward a product feature, when the person places the item under a different product feature, the backlog service shall keep the item that moves forward the product feature and complete the request.

### [g142] The backlog gives each item not yet delivered under its epic and the product feature it moves forward
- [r142] While an epic holds an item whose status is not `delivered` and the item moves forward a product feature, when the person lists the backlog, the backlog service shall return the item, the epic that holds the item and the product feature that the item moves forward.

### [g143] The backlog gives an item not yet delivered that moves no product feature forward under its epic alone
- [r143] While an epic holds an item whose status is not `delivered` and the item moves forward no product feature, when the person lists the backlog, the backlog service shall return the item and the epic that holds the item.

### [g144] A session that starts is told every shaped or ready item within the names limit
- [r144] While the status of an item is one of `shaped`, `ready` or `needs-input` and the item does not overflow the names limit, when a session starts, the backlog service shall notify the session of the item and every title of the item.

### [g145] A session that starts is told the names listing in place of a shaped or ready item past the names limit
- [r145] While the status of an item is one of `shaped`, `ready` or `needs-input` and the item overflows the names limit, when a session starts, the backlog service shall not notify the session of the item and notify the session of the names listing.

### [g146] A session that starts is told the names listing in place of an idea, an item in a batch or an item that needs input
- [r146] While the status of an item is one of `idea` or `in-batch`, when a session starts, the backlog service shall not notify the session of the item and notify the session of the names listing.

### [g147] An item described with a plain title and a benefit keeps both
- [r147] When the person describes an item with a plain title and a benefit, the backlog service shall keep the plain title of the item and the benefit of the item.

### [g148] An item described with a plain title over the plain title limit is refused
- [r148] If the person describes an item with a plain title that exceeds the plain title limit, then the backlog service shall refuse the request and name the plain title and the plain title limit.

### [g149] An item shown gives its plain title and its benefit
- [r149] While an item has a plain title and the item has a benefit, when the person shows the item, the backlog service shall return the plain title of the item and the benefit of the item.

### [g150] An item given the go-ahead has its go-ahead granted
- [r150] When the person gives the go-ahead to an item, the backlog service shall set the go-ahead of the item to `granted` and complete the request.

### [g151] An item whose go-ahead is withdrawn has its go-ahead withheld
- [r151] While the go-ahead of an item is `granted`, when the person withdraws the go-ahead of the item, the backlog service shall set the go-ahead of the item to `withheld` and complete the request.

### [g152] An item split from an item that moves forward a product feature moves it forward too
- [r152] While the status of an item is one of `idea` or `shaped` and the item holds a requirement and the item moves forward a product feature, when the person splits the item with the requirement, the backlog service shall keep another item that moves forward the product feature.

### [g163] A refined item shaped becomes shaped
- [r163] While an item is `refined`, when a session shapes the item, the backlog service shall set the status of the item to `shaped`.

### [g164] Only a refined item is shaped
- [r164] While an item is not `refined`, if a session shapes the item, then the backlog service shall refuse the request and name the item.

### [g165] An idea refined with a note becomes refined
- [r165] While the status of an item is `idea`, when a session refines the item with a note, the backlog service shall set the status of the item to `refined` and keep the item.

### [g153] Only an idea is refined
- [r153] While the status of an item is not `idea`, if a session refines the item, then the backlog service shall refuse the request and name the item.

### [g154] An idea is not refined without a note
- [r154] While the status of an item is `idea`, if a session refines the item without a note, then the backlog service shall refuse the request and name the note.

### [g155] A refined or shaped item sent back with a question becomes an idea that keeps the question
- [r155] While the status of an item is one of `refined` or `shaped`, when a session sends back the item with a question, the backlog service shall set the status of the item to `idea` and keep the question on the item.

### [g156] Only a refined or shaped item is sent back
- [r156] While the status of an item is not `refined` or `shaped`, if a session sends back the item, then the backlog service shall refuse the request and name the item.

### [g157] An idea, a refined item or a shaped item declined becomes refused
- [r157] While the status of an item is one of `idea`, `refined` or `shaped`, when the person declines the item, the backlog service shall set the status of the item to `refused`.

### [g158] A note on an open item, a refined one among them, is kept
- [r158] While the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person annotates the item with a note, the backlog service shall keep the item.

### [g159] An open item withdrawn, a refined one among them, becomes withdrawn
- [r159] While the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person withdraws the item with a reason, the backlog service shall set the status of the item to `withdrawn` and keep the item.

### [g160] An open item merged into a successor, a refined one among them, becomes withdrawn
- [r160] While a successor exists and the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person merges the item with the successor and a reason, the backlog service shall set the status of the item to `withdrawn` and keep the item.

### [g161] An open item retitled, a refined one among them, keeps the new title
- [r161] While the status of an item is one of `idea`, `refined`, `shaped`, `ready`, `in-batch` or `needs-input`, when the person retitles the item with a title, the backlog service shall keep the item and the title of the item.

### [g162] A refined item shaped that refers to a report keeps an entry on the report
- [r162] While an item refers to a report and the item is `refined`, when a session shapes the item, the backlog service shall keep an entry on the report.

### [g166] A shaped item whose only line is an upstream entry is readied
- [r166] While an item is `shaped` and the item holds an upstream entry and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g167] An item whose model line adds an operation it neither exposes nor withholds is not readied, in a bounded context with a command line
- [r167] While an item is `shaped` and the cli of this bounded context is `present` and the item holds a model line that specifies an operation and the domain model does not hold the operation and the item holds no operation table of the operation and the item does not hold the operation, if the person readies the item, then the backlog service shall refuse the request and name the operation.

### [g168] In a bounded context with no command line, an item whose model line adds an operation is readied with no table and no withholding
- [r168] While an item is `shaped` and the item meets the readiness bar and the cli of this bounded context is `absent` and the item holds a model line that specifies an operation and the domain model does not hold the operation and the item holds no operation table of the operation, when the person readies the item, the backlog service shall set the status of the item to `ready`.

### [g169] A shaped item readied while another request changes it keeps that change
- [r169] While an item is `shaped` and the item meets the readiness bar and an intervening change touches the item, when the person readies the item, the backlog service shall set the status of the item to `ready` and keep the intervening change.

### [g170] A ready item readied again while another request changes it keeps that change
- [r170] While an item is `ready` and the item meets the readiness bar and an intervening change touches the item, when the person readies the item, the backlog service shall complete the request and keep the intervening change.

### [g171] An item that exposes an operation neither its model lines nor the domain model hold is not readied
- [r171] While an item is `shaped` and the item holds an operation table of an operation and the domain model does not hold the operation and the item holds no model line that specifies the operation, if the person readies the item, then the backlog service shall refuse the request and name the operation.

### [g172] An item that withholds an operation neither its model lines nor the domain model hold is not readied
- [r172] While an item is `shaped` and the item holds an operation and the domain model does not hold the operation and the item holds no model line that specifies the operation, if the person readies the item, then the backlog service shall refuse the request and name the operation.

### [g173] An item a group of which has no scenario is not readied, naming the requirement and its construct
- [r173] While an item is `shaped` and a requirement group in the item has no scenario and a requirement of the requirement group uses a construct, if the person readies the item, then the backlog service shall refuse the request and name the requirement, the construct and `v_s3`.

