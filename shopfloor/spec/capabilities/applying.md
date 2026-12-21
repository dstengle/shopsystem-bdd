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
unbuilt: []
---

# Applying

## Purpose
An item applied to a specification: its requirements, groups, capabilities, model lines, terms, packs and operation tables kept in the specification, whichever service applies it.

## Behaviour
### [r2] An item applied that holds a universal condition where none exists keeps universal in the new language
While `universal` does not exist and a universal condition is in an item, when the batches service applies the item to a specification, the specification service shall keep `universal` and set the language of `universal` to `codified-2`.

### [r3] An item applied that holds a capability keeps the capability of the capability form
While an item holds a capability, when the batches service applies the item to a specification, the specification service shall keep the capability that conforms to the capability form.

### [r4] An item applied that holds a requirement group serving a job keeps the group serving the job
While an item holds a requirement group that serves a job, when the batches service applies the item to a specification, the specification service shall keep a capability that has a requirement group that serves the job.

### [r6] An item applied that holds a capability in a driven port keeps the capability in the driven port
While an item holds a capability and the item holds a driven port that holds the capability, when the batches service applies the item to a specification, the specification service shall keep the driven port that holds the capability.

### [r7] An item applied that holds a term of a pack keeps the pack with the term and imports it
While an item holds a term of a pack, when the batches service applies the item to a specification, the specification service shall keep the pack that has the term and keep the pack that this bounded context imports.

### [r8] An item applied that holds a term of a pack beside its requirements keeps the pack with the term
While an item holds a term of a pack and a capability holds a requirement id that the item holds, when the batches service applies the item to a specification, the specification service shall keep the pack that has the term.

### [r9] An item applied that imports a pack keeps the pack imported
While an item imports a pack, when the batches service applies the item to a specification, the specification service shall keep the pack that this bounded context imports.

### [r10] An item applied that holds an operation table keeps it in the adapter contract
While an item holds an operation table, when the batches service applies the item to a specification, the specification service shall keep an adapter contract that holds the operation table.

### [r11] An item applied that holds an operation keeps no operation table of it
While an item holds an operation, when the batches service applies the item to a specification, the specification service shall keep an adapter contract and keep no operation table of the operation.

### [r13] An item applied that holds an operation table beside its requirements keeps it in the adapter contract
While an item holds an operation table and a capability holds a requirement id that the item holds, when the batches service applies the item to a specification, the specification service shall keep an adapter contract that holds the operation table.

### [r14] An item applied whose model line restates an operation keeps the model line in place of the operation
While an item holds a model line that restates an operation, when the batches service applies the item to a specification, the specification service shall keep the model line in the domain model and keep a domain model that does not hold the operation.

### [r15] An item applied whose model line restates an element keeps the model line in place of the element
While an item holds a model line that restates an element, when the batches service applies the item to a specification, the specification service shall keep the model line in the domain model and keep a domain model that does not hold the element.

### [r16] An item applied whose model line restates an event keeps the model line in place of the event
While an item holds a model line that restates an event, when the batches service applies the item to a specification, the specification service shall keep the model line in the domain model and keep a domain model that does not hold the event.

### [r17] An item applied whose model line restates an actor keeps the model line in place of the actor
While an item holds a model line that restates an actor, when the batches service applies the item to a specification, the specification service shall keep the model line in the domain model and keep a domain model that does not hold the actor.

### [r37] Applying an item prepares the specification: scenarios, corpus, catalogues and index
While an item holds a requirement, when the batches service applies the item to a specification, the specification service shall keep the specification that holds the requirement and keep a scenario that refers to the requirement id of the requirement.

### [r38] An item applied keeps the logical form of each of its requirements in the corpus
While a requirement of an item has a logical form, when the batches service applies the item to a specification, the specification service shall keep the logical form in the corpus.

### [r39] An item applied keeps no corpus block of a requirement id it retires
While a requirement id is in an item and a requirement in the corpus has the requirement id, when the batches service applies the item to a specification, the specification service shall keep a corpus that does not hold the requirement.

### [r40] An item applied keeps the catalogue entry of a rule its requirements use
While a requirement of an item uses a rule, when the batches service applies the item to a specification, the specification service shall keep the catalogue entry of the rule.

### [r41] An item applied keeps the construct catalogue when its requirements use a construct
While an item holds a requirement that uses a construct, when the batches service applies the item to a specification, the specification service shall keep the construct catalogue.

### [r42] An item applied whose requirements use no construct keeps no construct catalogue
While an item holds no requirement that uses a construct and no construct catalogue exists, when the batches service applies the item to a specification, the specification service shall keep no construct catalogue.

### [r43] An item applied keeps an index file of the index form
When the batches service applies an item to a specification, the specification service shall keep an index file that conforms to the index form.

### [r44] An item applied keeps a capability with no requirement out of the index file
While a capability has no requirement, when the batches service applies an item to a specification, the specification service shall keep an index file that does not hold the capability.

### [r45] An item applied keeps a capability with a requirement in the index file
While a capability has a requirement, when the batches service applies an item to a specification, the specification service shall keep an index file that holds the capability.

### [r46] An item applied generates the feature of a capability whose operation its model lines specify
While an item holds a model line that specifies an operation and a requirement of a capability governs the operation and the item holds no requirement id that is in the capability, when the batches service applies the item to a specification, the specification service shall generate the feature of the capability and keep the logical form of the requirement in the corpus.

### [r47] An item applied keeps in the corpus the logical form of a requirement that uses a verb it gives a sense
While an item holds a verb that has a sense and a requirement of a capability uses the verb and the item holds no requirement id that is in the capability, when the batches service applies the item to a specification, the specification service shall keep the logical form of the requirement in the corpus.

### [r52] An item applied that holds a capability in a module keeps the capability in the module
While an item holds a capability and the item holds a module that holds the capability, when the batches service applies the item to a specification, the specification service shall keep the capability that the module holds.

### [r53] An item applied whose model line moves to a module keeps the module holding the model line
While an item holds a model line that moves to a module, when the batches service applies the item to a specification, the specification service shall keep the module that holds the model line.

### [r54] An item applied that moves a term keeps the term in the module of its element
While an item moves a term that means an element and a module holds the element, when the batches service applies the item to a specification, the specification service shall keep the module that holds the term.

### [r55] An item applied that moves a term beside its requirements keeps the term in the module of its element
While an item moves a term that means an element and a module holds the element and a capability holds a requirement id that the item holds, when the batches service applies the item to a specification, the specification service shall keep the module that holds the term.

### [r56] An item applied that retires a model line keeps a module without it
While an item retires a model line, when the batches service applies the item to a specification, the specification service shall keep a module that does not hold the model line.

### [r57] An item applied that retires a term keeps a module without it
While an item retires a term, when the batches service applies the item to a specification, the specification service shall keep a module that does not hold the term.

### [r58] An item applied that retires an element and a term meaning it keeps a module without the term
While an item retires a model line that restates an element and the item retires a term that means the element, when the batches service applies the item to a specification, the specification service shall keep a module that does not hold the term.

### [r59] An item applied that makes two modules imports into one the other whose term its requirement uses
While an item holds the `watering` module and the item holds the `plots` module and the `plots` module holds a term and the `watering` module holds a capability and a requirement of the capability uses the term, when the batches service applies the item to a specification, the specification service shall keep the `watering` module and keep a module that imports the `plots` module.

### [r60] An item applied that holds a capability keeps the capability specifying the service its module holds
While an item holds a capability and a module holds the capability, when the batches service applies the item to a specification, the specification service shall keep the capability that specifies the service of the module.

### [r61] An item applied that retires a module keeps a domain model without it
While an item retires a module, when the batches service applies the item to a specification, the specification service shall keep a domain model that does not hold the module.

### [r62] An item applied that retires a module keeps no module importing it
While a module imports a module and an item retires the module, when the batches service applies the item to a specification, the specification service shall keep a domain model that holds no module that imports the module.

### [r63] An item applied that retires a module keeps its capabilities in no module
While an item retires a module and a capability is in the module, when the batches service applies the item to a specification, the specification service shall keep the capability in the specification and keep no capability in the module.

### [r64] An item applied that retires a module keeps in no module a capability with the stem of the module
While an item retires a module and a capability has the stem of the module, when the batches service applies the item to a specification, the specification service shall keep the capability in the specification and keep no capability in the module.

### [r66] Applying an item writes the kind of a capability, a model file and a vocabulary file it brings
While an item holds a capability and the item holds a model line, when the batches service applies the item to a specification, the specification service shall keep a capability that conforms to the kind form, keep a model file that conforms to the kind form and keep a vocabulary file that conforms to the kind form.

### [r68] An item applied keeps its model file in the modules folder and its model file and vocabulary file in their forms
While an item holds a model line, when the batches service applies the item to a specification, the specification service shall keep a modules folder that holds a model file, keep a model file that conforms to the model form and keep a vocabulary file that conforms to the vocabulary form.

### [r69] An item applied that imports a module keeps the module of its capability importing it
While a capability is in a module and an item holds a requirement of the capability and the item imports the `plots` module, when the batches service applies the item to a specification, the specification service shall keep the capability in a module that imports the `plots` module.

### [r70] An item applied that holds a term of the shared vocabulary keeps the term in the shared vocabulary
While an item holds a term of the shared vocabulary, when the batches service applies the item to a specification, the specification service shall keep the shared vocabulary that has the term.

### [r71] An item applied that retires a capability keeps it with the status retired
While an item retires a capability, when the batches service applies the item to a specification, the specification service shall keep the capability in the specification and set the status of the capability to `retired`.

### [r72] An item applied that retires a term meaning no element keeps a module without it
While an item retires a term that means no element, when the batches service applies the item to a specification, the specification service shall keep a module that does not hold the term.

### [r73] A requirement group's graph line on an item is applied with the group
While an item holds a requirement group that joins an operation, when the batches service applies the item to a specification, the specification service shall keep a capability that has a requirement group that joins the operation.

### [r74] An item applied that retires one operation keeps neither the operation nor its operation table
While an item retires a model line that specifies an operation, when the batches service applies the item to a specification, the specification service shall keep a domain model that does not hold the operation and keep an adapter contract that does not hold the operation.

### [r75] An item applied keeps its upstream entry in this bounded context
While an item holds an upstream entry, when the batches service applies the item to a specification, the specification service shall keep the upstream entry in this bounded context.

### [r76] An item applied that retires every requirement of a capability keeps no feature of the capability
While a capability holds a requirement id and an item holds every requirement id that the capability holds, when the batches service applies the item to a specification, the specification service shall keep no feature of the capability.

### [r77] An item applied in a bounded context with a command line keeps a table of each operation it adds in the adapter contract
While the cli of this bounded context is `present` and an item holds a model line and the model line specifies an operation and the domain model does not hold the operation and the item holds no operation table of the operation, when the batches service applies the item to a specification, the specification service shall keep an adapter contract that holds an operation table of the operation.

### [r78] An item applied in a bounded context with no command line writes no table of its operations into an adapter contract
While the cli of this bounded context is `absent` and an item holds a model line and the model line specifies an operation and the domain model does not hold the operation, when the batches service applies the item to a specification, the specification service shall keep no adapter contract that holds an operation table of the operation.

### [r79] An item applied that retires an element keeps no aggregate holding it
While an item retires a model line that restates an element and an aggregate holds the element, when the batches service applies the item to a specification, the specification service shall keep an aggregate that does not hold the element.

### [r80] An item applied whose model line adds a value to a model attribute keeps one member line of the attribute with every value
While the domain model holds a model attribute and an item holds a model line that holds a member line that has the model attribute and the member line holds a model value, when the batches service applies the item to a specification, the specification service shall keep only one member line that has the model attribute in the domain model, keep every model value of the model attribute and keep the model attribute that has the model value.
