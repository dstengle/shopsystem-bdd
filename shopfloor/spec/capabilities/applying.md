---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/applying
kind: capability
title: Applying
narrator: the batches service
group: service
module: specification
specifies: service language
language: codified-2
retired: [g1, r1, g5, r5, g18, r18, g19, r19, g20, r20, g21, r21, g22, r22, g23, r23, g24, r24, g25, r25, g48, r48, g49, r49, g50, r50, g51, r51, g65, r65, g12, r12]
unbuilt: [r80]
---

# Applying

## Purpose
An item applied to a specification: its requirements, groups, capabilities, model lines, terms, packs and operation tables kept in the specification, whichever service applies it.

## Behaviour
### [g2] An item applied that holds a universal condition where none exists keeps universal in the new language
- [r2] While `universal` does not exist and a universal condition is in an item, when the batches service applies the item to a specification, the specification service shall keep `universal` and set the language of `universal` to `codified-2`.

### [g3] An item applied that holds a capability keeps the capability of the capability form
- [r3] While an item holds a capability, when the batches service applies the item to a specification, the specification service shall keep the capability that conforms to the capability form.

### [g4] An item applied that holds a requirement group serving a job keeps the group serving the job
- [r4] While an item holds a requirement group that serves a job, when the batches service applies the item to a specification, the specification service shall keep a capability that has a requirement group that serves the job.

### [g6] An item applied that holds a capability in a driven port keeps the capability in the driven port
- [r6] While an item holds a capability and the item holds a driven port that holds the capability, when the batches service applies the item to a specification, the specification service shall keep the driven port that holds the capability.

### [g7] An item applied that holds a term of a pack keeps the pack with the term and imports it
- [r7] While an item holds a term of a pack, when the batches service applies the item to a specification, the specification service shall keep the pack that has the term and keep the pack that this bounded context imports.

### [g8] An item applied that holds a term of a pack beside its requirements keeps the pack with the term
- [r8] While an item holds a term of a pack and a capability holds a requirement id that the item holds, when the batches service applies the item to a specification, the specification service shall keep the pack that has the term.

### [g9] An item applied that imports a pack keeps the pack imported
- [r9] While an item imports a pack, when the batches service applies the item to a specification, the specification service shall keep the pack that this bounded context imports.

### [g10] An item applied that holds an operation table keeps it in the adapter contract
- [r10] While an item holds an operation table, when the batches service applies the item to a specification, the specification service shall keep an adapter contract that holds the operation table.

### [g11] An item applied that holds an operation keeps no operation table of it
- [r11] While an item holds an operation, when the batches service applies the item to a specification, the specification service shall keep an adapter contract and keep no operation table of the operation.

### [g13] An item applied that holds an operation table beside its requirements keeps it in the adapter contract
- [r13] While an item holds an operation table and a capability holds a requirement id that the item holds, when the batches service applies the item to a specification, the specification service shall keep an adapter contract that holds the operation table.

### [g14] An item applied whose model line restates an operation keeps the model line in place of the operation
- [r14] While an item holds a model line that restates an operation, when the batches service applies the item to a specification, the specification service shall keep the model line in the domain model and keep a domain model that does not hold the operation.

### [g15] An item applied whose model line restates an element keeps the model line in place of the element
- [r15] While an item holds a model line that restates an element, when the batches service applies the item to a specification, the specification service shall keep the model line in the domain model and keep a domain model that does not hold the element.

### [g16] An item applied whose model line restates an event keeps the model line in place of the event
- [r16] While an item holds a model line that restates an event, when the batches service applies the item to a specification, the specification service shall keep the model line in the domain model and keep a domain model that does not hold the event.

### [g17] An item applied whose model line restates an actor keeps the model line in place of the actor
- [r17] While an item holds a model line that restates an actor, when the batches service applies the item to a specification, the specification service shall keep the model line in the domain model and keep a domain model that does not hold the actor.

### [g37] Applying an item prepares the specification: scenarios, corpus, catalogues and index
- [r37] While an item holds a requirement, when the batches service applies the item to a specification, the specification service shall keep the specification that holds the requirement and keep a scenario that refers to the requirement id of the requirement.

### [g38] An item applied keeps the logical form of each of its requirements in the corpus
- [r38] While a requirement of an item has a logical form, when the batches service applies the item to a specification, the specification service shall keep the logical form in the corpus.

### [g39] An item applied keeps no corpus block of a requirement id it retires
- [r39] While a requirement id is in an item and a requirement in the corpus has the requirement id, when the batches service applies the item to a specification, the specification service shall keep a corpus that does not hold the requirement.

### [g40] An item applied keeps the catalogue entry of a rule its requirements use
- [r40] While a requirement of an item uses a rule, when the batches service applies the item to a specification, the specification service shall keep the catalogue entry of the rule.

### [g41] An item applied keeps the construct catalogue when its requirements use a construct
- [r41] While an item holds a requirement that uses a construct, when the batches service applies the item to a specification, the specification service shall keep the construct catalogue.

### [g42] An item applied whose requirements use no construct keeps no construct catalogue
- [r42] While an item holds no requirement that uses a construct and no construct catalogue exists, when the batches service applies the item to a specification, the specification service shall keep no construct catalogue.

### [g43] An item applied keeps an index file of the index form
- [r43] When the batches service applies an item to a specification, the specification service shall keep an index file that conforms to the index form.

### [g44] An item applied keeps a capability with no requirement out of the index file
- [r44] While a capability has no requirement, when the batches service applies an item to a specification, the specification service shall keep an index file that does not hold the capability.

### [g45] An item applied keeps a capability with a requirement in the index file
- [r45] While a capability has a requirement, when the batches service applies an item to a specification, the specification service shall keep an index file that holds the capability.

### [g46] An item applied generates the feature of a capability whose operation its model lines specify
- [r46] While an item holds a model line that specifies an operation and a requirement of a capability governs the operation and the item holds no requirement id that is in the capability, when the batches service applies the item to a specification, the specification service shall generate the feature of the capability and keep the logical form of the requirement in the corpus.

### [g47] An item applied keeps in the corpus the logical form of a requirement that uses a verb it gives a sense
- [r47] While an item holds a verb that has a sense and a requirement of a capability uses the verb and the item holds no requirement id that is in the capability, when the batches service applies the item to a specification, the specification service shall keep the logical form of the requirement in the corpus.

### [g52] An item applied that holds a capability in a module keeps the capability in the module
- [r52] While an item holds a capability and the item holds a module that holds the capability, when the batches service applies the item to a specification, the specification service shall keep the capability that the module holds.

### [g53] An item applied whose model line moves to a module keeps the module holding the model line
- [r53] While an item holds a model line that moves to a module, when the batches service applies the item to a specification, the specification service shall keep the module that holds the model line.

### [g54] An item applied that moves a term keeps the term in the module of its element
- [r54] While an item moves a term that means an element and a module holds the element, when the batches service applies the item to a specification, the specification service shall keep the module that holds the term.

### [g55] An item applied that moves a term beside its requirements keeps the term in the module of its element
- [r55] While an item moves a term that means an element and a module holds the element and a capability holds a requirement id that the item holds, when the batches service applies the item to a specification, the specification service shall keep the module that holds the term.

### [g56] An item applied that retires a model line keeps a module without it
- [r56] While an item retires a model line, when the batches service applies the item to a specification, the specification service shall keep a module that does not hold the model line.

### [g57] An item applied that retires a term keeps a module without it
- [r57] While an item retires a term, when the batches service applies the item to a specification, the specification service shall keep a module that does not hold the term.

### [g58] An item applied that retires an element and a term meaning it keeps a module without the term
- [r58] While an item retires a model line that restates an element and the item retires a term that means the element, when the batches service applies the item to a specification, the specification service shall keep a module that does not hold the term.

### [g59] An item applied that makes two modules imports into one the other whose term its requirement uses
- [r59] While an item holds the `watering` module and the item holds the `plots` module and the `plots` module holds a term and the `watering` module holds a capability and a requirement of the capability uses the term, when the batches service applies the item to a specification, the specification service shall keep the `watering` module and keep a module that imports the `plots` module.

### [g60] An item applied that holds a capability keeps the capability specifying the service its module holds
- [r60] While an item holds a capability and a module holds the capability, when the batches service applies the item to a specification, the specification service shall keep the capability that specifies the service of the module.

### [g61] An item applied that retires a module keeps a domain model without it
- [r61] While an item retires a module, when the batches service applies the item to a specification, the specification service shall keep a domain model that does not hold the module.

### [g62] An item applied that retires a module keeps no module importing it
- [r62] While a module imports a module and an item retires the module, when the batches service applies the item to a specification, the specification service shall keep a domain model that holds no module that imports the module.

### [g63] An item applied that retires a module keeps its capabilities in no module
- [r63] While an item retires a module and a capability is in the module, when the batches service applies the item to a specification, the specification service shall keep the capability in the specification and keep no capability in the module.

### [g64] An item applied that retires a module keeps in no module a capability with the stem of the module
- [r64] While an item retires a module and a capability has the stem of the module, when the batches service applies the item to a specification, the specification service shall keep the capability in the specification and keep no capability in the module.

### [g66] Applying an item writes the kind of a capability, a model file and a vocabulary file it brings
- [r66] While an item holds a capability and the item holds a model line, when the batches service applies the item to a specification, the specification service shall keep a capability that conforms to the kind form, keep a model file that conforms to the kind form and keep a vocabulary file that conforms to the kind form.

### [g68] An item applied keeps its model file in the modules folder and its model file and vocabulary file in their forms
- [r68] While an item holds a model line, when the batches service applies the item to a specification, the specification service shall keep a modules folder that holds a model file, keep a model file that conforms to the model form and keep a vocabulary file that conforms to the vocabulary form.

### [g69] An item applied that imports a module keeps the module of its capability importing it
- [r69] While a capability is in a module and an item holds a requirement of the capability and the item imports the `plots` module, when the batches service applies the item to a specification, the specification service shall keep the capability in a module that imports the `plots` module.

### [g70] An item applied that holds a term of the shared vocabulary keeps the term in the shared vocabulary
- [r70] While an item holds a term of the shared vocabulary, when the batches service applies the item to a specification, the specification service shall keep the shared vocabulary that has the term.

### [g71] An item applied that retires a capability keeps it with the status retired
- [r71] While an item retires a capability, when the batches service applies the item to a specification, the specification service shall keep the capability in the specification and set the status of the capability to `retired`.

### [g72] An item applied that retires a term meaning no element keeps a module without it
- [r72] While an item retires a term that means no element, when the batches service applies the item to a specification, the specification service shall keep a module that does not hold the term.

### [g73] A requirement group's graph line on an item is applied with the group
- [r73] While an item holds a requirement group that joins an operation, when the batches service applies the item to a specification, the specification service shall keep a capability that has a requirement group that joins the operation.

### [g74] An item applied that retires one operation keeps neither the operation nor its operation table
- [r74] While an item retires a model line that specifies an operation, when the batches service applies the item to a specification, the specification service shall keep a domain model that does not hold the operation and keep an adapter contract that does not hold the operation.

### [g75] An item applied keeps its upstream entry in this bounded context
- [r75] While an item holds an upstream entry, when the batches service applies the item to a specification, the specification service shall keep the upstream entry in this bounded context.

### [g76] An item applied that retires every requirement of a capability keeps no feature of the capability
- [r76] While a capability holds a requirement id and an item holds every requirement id that the capability holds, when the batches service applies the item to a specification, the specification service shall keep no feature of the capability.

### [g77] An item applied in a bounded context with a command line keeps a table of each operation it adds in the adapter contract
- [r77] While the cli of this bounded context is `present` and an item holds a model line and the model line specifies an operation and the domain model does not hold the operation and the item holds no operation table of the operation, when the batches service applies the item to a specification, the specification service shall keep an adapter contract that holds an operation table of the operation.

### [g78] An item applied in a bounded context with no command line writes no table of its operations into an adapter contract
- [r78] While the cli of this bounded context is `absent` and an item holds a model line and the model line specifies an operation and the domain model does not hold the operation, when the batches service applies the item to a specification, the specification service shall keep no adapter contract that holds an operation table of the operation.

### [g79] An item applied that retires an element keeps no aggregate holding it
- [r79] While an item retires a model line that restates an element and an aggregate holds the element, when the batches service applies the item to a specification, the specification service shall keep an aggregate that does not hold the element.

### [g80] An item applied whose model line adds a value to a model attribute keeps one member line of the attribute with every value
- [r80] While the domain model holds a model attribute and an item holds a model line that holds a member line that has the model attribute and the member line holds a model value, when the batches service applies the item to a specification, the specification service shall keep only one member line that has the model attribute in the domain model, keep every model value of the model attribute and keep the model attribute that has the model value.

