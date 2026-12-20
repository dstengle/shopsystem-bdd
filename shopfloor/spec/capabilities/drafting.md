---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/drafting
kind: capability
title: Drafting
narrator: the person
group: service
module: tracking
specifies: service drafting
language: codified-2
retired: [g99, r99, g100, r100, g49, r49, g14, r14, g69, r69, g72, r72, g78, r78, g114, r114, g115, r115, g116, r116, g117, r117, g118, r118]
unbuilt: []
---

# Drafting

## Purpose
An item's lines drafted: requirement lines, relation rows, given blocks, universal conditions, upstream entries, new
capabilities, retirements, rewordings and chores.

## Behaviour

### [r1] A relation row drafted into an item is kept
When the person drafts an item with a relation row, the drafting service shall keep the relation row in the item.

### [r2] A relation row that does not conform to its form is refused
If the person drafts an item with a relation row that does not conform to the relation-row form, then the drafting service shall refuse the request and name the relation row.

### [r3] A universal condition drafted into an item is kept
When the person drafts an item with a universal condition, the drafting service shall keep the universal condition in the item.

### [r4] An upstream entry drafted into an item is kept
When the person drafts an item with an upstream entry, the drafting service shall keep the upstream entry in the item.

### [r5] An upstream entry that does not conform to its form is refused
If the person drafts an item with an upstream entry that does not conform to the upstream-entry form, then the drafting service shall refuse the request and name the upstream entry.

### [r6] A given block drafted into an item is kept
When the person drafts an item with a given block, the drafting service shall keep the given block in the item.

### [r7] A given block that does not conform to the example-data form is refused
If the person drafts an item with a given block that does not conform to the example-data form, then the drafting service shall refuse the request and name the given block.

### [r8] A line that retires a requirement is kept in the item
When the person drafts an item with a requirement id, the drafting service shall keep a requirement in the item.

### [r9] Retiring a requirement id that no requirement has is refused
If the person drafts an item with a requirement id that no requirement has, then the drafting service shall refuse the request and name the requirement id.

### [r10] Recodifying a capability in an item sets its language
When the person recodifies a capability in an item, the drafting service shall set the language of the capability in the item to `codified-2` and keep the item.

### [r11] Recodifying the universal conditions in an item sets their language
When the person recodifies `universal` in an item, the drafting service shall set the language of the capability in the item to `codified-2` and keep the item.

### [r12] A universal condition that retires another is kept in the item
When the person drafts an item with a universal condition id, the drafting service shall keep a universal condition in the item.

### [r13] Retiring a universal condition id that no universal condition has is refused
If the person drafts an item with a universal condition id that no universal condition has, then the drafting service shall refuse the request and name the universal condition id.

### [r15] Rewording a requirement of a capability is refused
If the person rewords a requirement of a capability, then the drafting service shall refuse the request and name the requirement.

### [r16] Removing a requirement of a capability is refused
If the person removes a requirement of a capability, then the drafting service shall refuse the request and name the requirement.

### [r17] Retiring a requirement with no line replacing it keeps only the requirement id
When the person drafts an item with a requirement id and without a requirement, the drafting service shall keep the requirement id in the item and not keep a requirement in the item.

### [r18] Retiring with no line a requirement id that no requirement has is refused
If the person drafts an item with a requirement id that no requirement has and without a requirement, then the drafting service shall refuse the request and name the requirement id.

### [r19] A chore assigned to an item is kept
When the person assigns a chore to an item, the drafting service shall keep the chore in the item.

### [r20] A chore is not assigned to an item that holds a requirement
If the person assigns a chore to an item that holds a requirement, then the drafting service shall refuse the request and name the requirement.

### [r21] An item that holds a chore is not drafted
If the person drafts an item that holds a chore, then the drafting service shall refuse the request and name the chore.

### [r22] A new capability drafted into an item is kept
When the person drafts an item with a capability, the drafting service shall keep the capability in the item.

### [r23] Drafting a capability that exists is refused
If the person drafts an item with a capability that exists, then the drafting service shall refuse the request and name the capability.

### [r24] Removing a requirement of an item keeps the requirement ids it does not retire
When the person removes a requirement in an item, the drafting service shall keep every requirement id in the item that the requirement does not retire.

### [r25] A term written for a new capability of an item is kept
While an item holds a capability that does not exist, when the person writes a term into the item, the drafting service shall keep the term in the item.

### [r26] A model line declared for a new capability of an item is kept
While an item holds a capability that does not exist, when the person declares a model line in the item, the drafting service shall keep the model line in the item.

### [r27] Removing the last requirement of a new capability of an item keeps the capability
While an item holds a capability that does not exist, when the person removes a requirement of the capability, the drafting service shall keep the capability in the item.

### [r28] `work line --retires` names the decisions the retired requirement enforces
When the person drafts an item with a requirement id of a requirement that enforces a design-decision, the drafting service shall keep a requirement in the item and name the design-decision.

### [r29] A retirement list applied to an item keeps every requirement it holds
When the person applies a retirement list to an item, the drafting service shall keep the item and every requirement that the retirement list holds.

### [r30] A retirement list that names a requirement id no requirement has is refused whole
If the person applies a retirement list that holds a requirement id that no requirement has to an item, then the drafting service shall refuse the request, name the requirement id and not keep the item.

### [r31] An operation table exposed in an item is kept
When the person exposes an operation table in an item, the drafting service shall keep the operation table in the item.

### [r32] An operation table of an operation that does not exist is refused
While an operation does not exist, if the person exposes an operation table of the operation in an item, then the drafting service shall refuse the request and name the operation table.

### [r33] An operation exposed again keeps only its new operation table
While an item holds an operation table of an operation, when the person exposes another operation table of the operation in the item, the drafting service shall keep only one operation table of the operation in the item.

### [r34] An operation withheld in an item is kept
When the person withholds an operation in an item, the drafting service shall keep the operation in the item.

### [r35] Removing a capability from an item takes it and its model lines out
While an item holds a capability and the item holds a model line, when the person removes the capability from the item, the drafting service shall not keep the capability in the item and not keep the model line in the item.

### [r36] Drafting a new capability that another item holds is refused naming that item
While an item holds a capability that does not exist, if the person drafts another item with the capability, then the drafting service shall refuse the request and name another item that holds the capability.

### [r37] Drafting into a new capability an in-batch item holds is refused naming the item and its batch
While a batch holds an item and the item holds a capability that does not exist, if the person drafts another item with a requirement of the capability, then the drafting service shall refuse the request and name the batch and another item that holds the capability.

### [r38] A requirement of an in-batch item is reworded
While an item is `in-batch`, when the person rewords a requirement in the item, the drafting service shall keep a different requirement in the item.

### [r39] A requirement drafted into an in-batch item is kept
While an item is `in-batch`, when the person drafts the item with a requirement, the drafting service shall keep the requirement in the item.

### [r40] A requirement removed from an in-batch item is not kept
While an item is `in-batch`, when the person removes a requirement in the item, the drafting service shall not keep the requirement in the item.

### [r41] A model line that restates an operation is kept in the item
While a model line restates an operation, when the person declares the model line in an item, the drafting service shall keep the model line in the item.

### [r42] An operation exposed in an item without a table given gets its table from the domain model
When the person exposes the operation table of an operation in an item, the drafting service shall keep the operation table that conforms to the operation-table form and keep the operation table in the item.

### [r43] A model line removed from an item leaves it
When the person removes a model line from an item, the drafting service shall not keep the model line in the item.

### [r44] Removing a model line that an item does not hold is refused
If the person removes a model line from an item that does not hold the model line, then the drafting service shall refuse the request and name the model line.

### [r45] Rewording a model line of an item keeps the new model line
When the person rewords a model line in an item, the drafting service shall keep a different model line in the item.

### [r46] Rewording a model line that an item does not hold is refused
If the person rewords a model line in an item that does not hold the model line, then the drafting service shall refuse the request and name the model line.

### [r47] A term removed from an item leaves it
When the person removes a term from an item, the drafting service shall not keep the term in the item.

### [r48] Removing a term that an item does not hold is refused
If the person removes a term from an item that does not hold the term, then the drafting service shall refuse the request and name the term.

### [r50] Rewording a term that an item does not hold is refused
If the person rewords a term in an item that does not hold the term, then the drafting service shall refuse the request and name the term.

### [r51] A term written into a pack for an item is kept
When the person writes a term into a pack with an item, the drafting service shall keep the term in the item.

### [r52] A term that its pack has already is refused
While a pack has a term, if the person writes the term into the pack with an item, then the drafting service shall refuse the request and name the term.

### [r53] A universal condition removed from an item is no longer kept
When the person removes a universal condition from an item, the drafting service shall not keep the universal condition in the item.

### [r54] An upstream entry removed from an item is no longer kept
When the person removes an upstream entry from an item, the drafting service shall not keep the upstream entry in the item.

### [r55] A given block removed from an item is no longer kept
When the person removes a given block from an item, the drafting service shall not keep the given block in the item.

### [r56] Removing a universal condition that the item does not hold is refused
If the person removes a universal condition from an item that does not hold the universal condition, then the drafting service shall refuse the request and name the universal condition.

### [r57] Removing an upstream entry that the item does not hold is refused
If the person removes an upstream entry from an item that does not hold the upstream entry, then the drafting service shall refuse the request and name the upstream entry.

### [r58] Removing a given block that the item does not hold is refused
If the person removes a given block from an item that does not hold the given block, then the drafting service shall refuse the request and name the given block.

### [r59] A universal condition replaced in an item keeps the new one
When the person replaces a universal condition in an item, the drafting service shall keep a different universal condition in the item.

### [r60] An upstream entry replaced in an item keeps the new one
When the person replaces an upstream entry in an item, the drafting service shall keep a different upstream entry in the item.

### [r61] A given block replaced in an item keeps the new one
When the person replaces a given block in an item, the drafting service shall keep a different given block in the item.

### [r62] Replacing a universal condition that the item does not hold is refused
If the person replaces a universal condition in an item that does not hold the universal condition, then the drafting service shall refuse the request and name the universal condition.

### [r63] Replacing an upstream entry that the item does not hold is refused
If the person replaces an upstream entry in an item that does not hold the upstream entry, then the drafting service shall refuse the request and name the upstream entry.

### [r64] Replacing a given block that the item does not hold is refused
If the person replaces a given block in an item that does not hold the given block, then the drafting service shall refuse the request and name the given block.

### [r65] A requirement drafted into an item joins its group of the same group title
While an item holds a requirement group of a capability and the requirement group has a group title, when the person drafts the item with a requirement of the capability, the drafting service shall keep only one requirement group that has the group title.

### [r66] A model line moved in an item is kept
When the person moves a model line in an item, the drafting service shall keep the model line in the item.

### [r67] Moving a model line that the domain model does not hold is refused
If the person moves a model line that the domain model does not hold in an item, then the drafting service shall refuse the request and name the model line.

### [r68] A term moved in an item is kept
When the person moves a term in an item, the drafting service shall keep the term in the item.

### [r70] A restatement that leaves out a member line of its element names the member line
While a model line restates an element and the element holds a member line that the model line does not hold, when the person declares the model line in an item, the drafting service shall keep the model line in the item and name the member line.

### [r71] A requirement group dedicated to a job serves the job in the item
When the person dedicates a requirement group to a job with an item, the drafting service shall keep the item that holds the requirement group that serves the job.

### [r73] A plugin pack imported into an item is kept
When the person imports a pack into an item, the drafting service shall keep the item that imports the pack.

### [r74] Importing a pack that does not exist is refused
If the person imports a pack that does not exist into an item, then the drafting service shall refuse the request and name the pack.

### [r75] A model line retired in an item is kept
When the person retires a model line in an item, the drafting service shall keep the model line in the item.

### [r76] Retiring a model line that the domain model does not hold is refused
If the person retires a model line that the domain model does not hold in an item, then the drafting service shall refuse the request and name the model line.

### [r77] A term retired in an item is kept
When the person retires a term in an item, the drafting service shall keep the term in the item.

### [r79] A model line reinstated in an item is no longer retired
When the person reinstates a model line in an item, the drafting service shall keep an item that does not retire the model line.

### [r80] Reinstating a model line that the item does not retire is refused
If the person reinstates a model line in an item that does not retire the model line, then the drafting service shall refuse the request and name the model line.

### [r81] A term reinstated in an item is no longer retired
When the person reinstates a term in an item, the drafting service shall keep an item that does not retire the term.

### [r82] Reinstating a term that the item does not retire is refused
If the person reinstates a term in an item that does not retire the term, then the drafting service shall refuse the request and name the term.

### [r83] A pack import removed from an item is no longer imported
When the person removes a pack from an item, the drafting service shall keep an item that does not import the pack.

### [r84] Removing a pack that the item does not import is refused
If the person removes a pack from an item that does not import the pack, then the drafting service shall refuse the request and name the pack.

### [r85] A capability drafted with a driven port keeps the port in the item
When the person drafts an item with a capability and a driven port, the drafting service shall keep the capability in the item and keep the driven port that holds the capability in the item.

### [r86] A port line drafted with the core lines it supports is kept in the item
When the person drafts an item with a requirement that supports a requirement id, the drafting service shall keep the requirement in the item.

### [r87] A port line drafted as supporting a requirement id no requirement has is refused
If the person drafts an item with a requirement that supports a requirement id that no requirement has, then the drafting service shall refuse the request and name the requirement id.

### [r88] A port line drafted with the core lines it supports keeps the requirement id it retires
While a requirement supports a requirement id, when the person drafts an item with the requirement and a different requirement id, the drafting service shall keep the requirement in the item and keep the requirement id in the item.

### [r90] A requirement id reinstated in an item is no longer retired by it
When the person reinstates a requirement id in an item, the drafting service shall keep an item that does not hold the requirement id.

### [r89] Reinstating a requirement id that the item does not retire is refused
If the person reinstates a requirement id in an item that does not hold the requirement id, then the drafting service shall refuse the request and name the requirement id.

### [r91] Reinstating a requirement id takes the retirement of the item's own requirement out
When the person reinstates a requirement id in an item that holds a requirement that retires the requirement id, the drafting service shall keep an item that holds no requirement that retires the requirement id.

### [r92] Dedicating a requirement group to a job the product does not hold is refused
While the product exists, if the person dedicates a requirement group to a job that the product does not hold with an item, then the drafting service shall refuse the request and name the job.

### [r93] A requirement drafted for a job is named with the job
When the person dedicates a requirement group to a job with an item and a requirement, the drafting service shall keep the requirement in the item and name the requirement, the requirement group and the job.

### [r94] A term that violates v_t6 is kept and the rule named
While a term violates `v_t6`, when the person writes the term into an item, the drafting service shall keep the term in the item, name `v_t6` and complete the request.

### [r95] Rewording a term of an item in a capability keeps the new term
When the person rewords a term in an item with a capability, the drafting service shall keep a different term in the item.

### [r96] A requirement group dedicated to a job of a product not of the product form is kept and the product named
While this product does not conform to the product form, when the person dedicates a requirement group to a job with an item, the drafting service shall keep the item that holds the requirement group that serves the job and name this product.

### [r97] A requirement group dedicated to a job the product holds, given by the job's id, is kept
While this product holds a job and the job has an id, when the person dedicates a requirement group to the job with an item, the drafting service shall keep the item that holds the requirement group that serves the job.

### [r98] A requirement drafted into an item is returned with its id
When the person drafts an item with a requirement, the drafting service shall return the requirement id of the requirement and the requirement.

### [r101] work line --term refuses a verb with no aspect, no Frame: or a Frame: that does not read
While a term violates `v_t4`, `v_t7`, `v_t11`, `v_t13`, `v_t14` or `v_t19`, if the person writes the term into an item, then the drafting service shall refuse the request and name the term and every rule that the term violates.

### [r102] Rewording a term into one that breaks a lexicon rule is refused naming each rule
While a term violates `v_t4`, `v_t7`, `v_t11`, `v_t13`, `v_t14` or `v_t19`, if the person rewords the term in an item, then the drafting service shall refuse the request and name the term and every rule that the term violates.

### [r108] A term whose part of speech does not fit the element it means is refused
While a term means an element that the term does not fit, if the person writes the term into an item, then the drafting service shall refuse the request and name the term.

### [r109] Rewording a term into one whose part of speech does not fit the element it means is refused
While a term means an element that the term does not fit, if the person rewords the term in an item, then the drafting service shall refuse the request and name the term.

### [r107] Rewording a requirement to the text the item holds changes nothing
While an item holds a requirement, if the person rewords the requirement in the item with the same text, then the drafting service shall change nothing and name the requirement.

### [r103] A term written into an item is returned
When the person writes a term into an item, the drafting service shall return the term.

### [r105] A reworded term is kept, returned and the request completed
When the person rewords a term in an item, the drafting service shall keep a different term in the item, return the term and complete the request.

### [r106] A reworded requirement is kept and returned with its id
When the person rewords a requirement in an item, the drafting service shall keep a different requirement in the item and return the requirement id of the requirement and the requirement.

### [r110] work line --term refuses a frame that text other than a frame follows in its entry, naming the frame
While a term has a frame that does not end the term, if the person writes the term into an item, then the drafting service shall refuse the request and name the frame.

### [r111] work line --term refuses a slot of a frame that names no kind, no actor and no parameter, naming the slot
While a frame of a term has a slot and the slot refers to no term whose part of speech is `noun` and the slot refers to no term whose part of speech is `proper noun` and the slot refers to no parameter, if the person writes the term into an item, then the drafting service shall refuse the request and name the slot.

### [r112] spec check --item reports the item's lexicon problems as work ready does, and --reword-term warns as --term does
While a term violates `v_t6`, when the person rewords the term in an item, the drafting service shall keep the term in the item, name `v_t6` and complete the request.

### [r113] A line drafted into one capability that retires a requirement of another is kept in the item
When the person drafts an item with the requirement id of a requirement of a capability and another capability, the drafting service shall keep an item that holds a requirement of the capability that retires the requirement id.

### [r119] Moving a term that no module holds is refused
If the person moves a term that no module holds in an item, then the drafting service shall refuse the request and name the term.

### [r120] A new capability drafted with a module is kept in that module
When the person drafts an item with a capability and a module, the drafting service shall keep the capability in the item and keep the module that holds the capability in the item.

### [r121] Retiring a term that no module holds is refused
If the person retires a term that no module holds in an item, then the drafting service shall refuse the request and name the term.

### [r122] A module retired in an item is kept
When the person retires a module in an item, the drafting service shall keep an item that retires the module.

### [r123] Retiring a module that the domain model does not hold is refused
If the person retires a module that the domain model does not hold in an item, then the drafting service shall refuse the request and name the module.

### [r124] Retiring a module that holds a model line is refused
If the person retires a module that holds a model line in an item, then the drafting service shall refuse the request and name the model line.

### [r125] Retiring a module that holds a term is refused
If the person retires a module that holds a term in an item, then the drafting service shall refuse the request and name the term.

### [r126] Retiring a module that holds a capability with a requirement is refused
If the person retires a module that holds a capability that has a requirement in an item, then the drafting service shall refuse the request and name the requirement.

### [r127] A module imported into an item with a capability is kept
When the person imports a module into an item with a capability, the drafting service shall keep the item that imports the module.

### [r128] Importing a module that the domain model does not hold is refused
If the person imports a module that the domain model does not hold into an item, then the drafting service shall refuse the request and name the module.

### [r129] Importing a module that the module of the capability imports already is refused
While a capability is in the `watering` module and the `watering` module imports the `plots` module, if the person imports the `plots` module into an item with the capability, then the drafting service shall refuse the request and name the `plots` module.

### [r130] A chore assigned to an in-batch item that holds a chore is kept in place of it
While an item is `in-batch` and the item holds a chore, when the person assigns a chore to the item, the drafting service shall keep the chore in the item.

### [r132] A term written into the shared vocabulary for an item is kept
When the person writes a term into the shared vocabulary with an item, the drafting service shall keep the term in the item.

### [r131] A term that the shared vocabulary has already is refused
While the shared vocabulary has a term, if the person writes the term into the shared vocabulary with an item, then the drafting service shall refuse the request and name the term.

### [r133] work line retires a capability in an item
When the person retires a capability in an item with a design-decision, the drafting service shall keep an item that retires the capability.

### [r134] work line refuses to retire a capability with a live requirement
If the person retires a capability that has a requirement in an item, then the drafting service shall refuse the request and name the requirement.

### [r135] work line refuses to retire a capability without a design-decision
If the person retires a capability in an item without a design-decision, then the drafting service shall refuse the request and name the capability.

### [r136] Rewording a term meaning no element of an item in a capability keeps the new term
When the person rewords a term that means no element in an item with a capability, the drafting service shall keep a different term in the item.

### [r137] A term meaning no element retired in an item is kept
When the person retires a term that means no element in an item, the drafting service shall keep the term in the item.

### [r138] A requirement group joined to an operation's graph on an item is kept with its graph line
When the person joins a requirement group to an operation with an item, the drafting service shall keep the item that holds the requirement group that joins the operation.

### [r139] A chore assigned to a ready item that holds a chore is kept in place of it
While an item is `ready` and the item holds a chore, when the person assigns a chore to the item, the drafting service shall keep the chore in the item.

### [r140] A requirement group in no capability and not in the item is refused when joined to an operation's graph, naming the group
If the person joins a requirement group that no capability has to an operation with an item that does not hold the requirement group, then the drafting service shall refuse the request and name the requirement group.

### [r141] Removing the last requirement of a group takes the group's graph line out of the item
While an item holds a requirement of a requirement group and the requirement group has one requirement and the item holds a graph line for the requirement group, when the person removes the requirement, the drafting service shall not keep the graph line in the item.

### [r142] A graph line removed from an item is no longer kept
When the person removes a graph line from an item, the drafting service shall not keep the graph line in the item.

### [r143] Removing a graph line that the item does not hold is refused
If the person removes a graph line from an item that does not hold the graph line, then the drafting service shall refuse the request and name the graph line.

### [r144] A term meaning no element retired in an item is kept when another term has its word
While a term has a word and another term that means no element has the word, when the person retires the term in an item, the drafting service shall keep the term in the item.

### [r145] A model line of one operation retired in an item is kept
When the person retires a model line that specifies an operation in an item, the drafting service shall keep the model line in the item.

### [r146] Retiring a model line of an operation that the domain model does not hold is refused
While a model line specifies an operation and the domain model does not hold the operation, if the person retires the model line in an item, then the drafting service shall refuse the request and name the model line.

### [r147] Recodifying a capability with no language sets its language
While a capability has no language, when the person recodifies the capability in an item, the drafting service shall set the language of the capability in the item to `codified-2` and keep the item.

### [r148] A line drafted with a 0.29 id goes into the group that restates the id
While a requirement group of a capability restates a requirement id and the requirement group has no requirement, when the person drafts an item with the requirement id and a requirement, the drafting service shall keep the requirement group that has the requirement in the item.

### [r149] An operation exposed in an item and removed from it leaves no operation table in the item
While an item holds an operation table of an operation, when the person removes the operation from the item, the drafting service shall not keep the operation table in the item.

### [r150] An operation withheld in an item and removed from it is no longer withheld in the item
While an item holds an operation, when the person removes the operation from the item, the drafting service shall not keep the operation in the item.

### [r151] A line form drafted into an item is kept as the requirement it composes, never as the form
When the person drafts an item with a line form, the drafting service shall keep a requirement in the item that has the tree of the line form and not keep the line form.

### [r152] A requirement of an item reworded from a line form is kept as the requirement it composes, never as the form
When the person rewords a requirement in an item with a line form, the drafting service shall keep a different requirement in the item that has the tree of the line form and not keep the line form.

### [r153] A line form drafted into an item with a slot that holds nothing the slot accepts is refused as its composition is
While a form slot of a line form holds no element that the form slot accepts, if the person drafts an item with the line form, then the drafting service shall refuse the request and name the form slot and every element that the form slot accepts.

### [r154] A requirement reworded from a line form with a slot that holds nothing the slot accepts is refused as its composition is
While a form slot of a line form holds no element that the form slot accepts, if the person rewords a requirement in an item with the line form, then the drafting service shall refuse the request and name the form slot and every element that the form slot accepts.

### [r155] A line drafted into a capability whose requirements no group has is kept as a requirement with its own title, in no group
While a capability has a requirement and no requirement group has a requirement of the capability, when the person drafts an item with a requirement of the capability, the drafting service shall keep the item that holds a requirement that has a requirement title and not keep a requirement group in the item.

### [r156] A line drafted into a new capability is kept as a requirement with its own title, in no group
When the person drafts an item with a capability and a requirement, the drafting service shall keep the item that holds a requirement that has a requirement title and not keep a requirement group in the item.

### [r157] A line drafted into a capability whose requirements groups have is kept in a group, as before
While a requirement group has a requirement of a capability, when the person drafts an item with a requirement of the capability, the drafting service shall keep a requirement group that has the requirement in the item.

### [r158] A given block drafted for a requirement no group has, named by its id, is kept as the requirement's
While an item holds a requirement that no requirement group has, when the person drafts the item with a given block and the requirement id of the requirement, the drafting service shall keep the item that holds the requirement that has the given block.

### [r159] A requirement dedicated to a job serves the job in the item
When the person dedicates a requirement to a job with an item, the drafting service shall keep the item that holds the requirement that serves the job.

### [r160] A reworded requirement keeps the job it serves
While an item holds a requirement that serves a job, when the person rewords the requirement in the item, the drafting service shall keep the item that holds a different requirement that serves the job.

### [r161] A reworded requirement keeps its title
While an item holds a requirement that has a requirement title, when the person rewords the requirement in the item, the drafting service shall keep the item that holds a different requirement that has the requirement title.

### [r162] A reworded requirement keeps its given block
While an item holds a requirement that has a given block, when the person rewords the requirement in the item, the drafting service shall keep the item that holds a different requirement that has the given block.

### [r163] A removed requirement takes its given block out of the item
While an item holds a requirement that has a given block, when the person removes the requirement, the drafting service shall not keep the given block in the item.

### [r164] A line that retires a requirement no group has is kept as a requirement with its own title
While a capability has a requirement and no requirement group has the requirement, when the person drafts an item with the requirement id of the requirement and a requirement, the drafting service shall keep the item that holds a requirement that retires the requirement id and keep the item that holds a requirement that has a requirement title.
