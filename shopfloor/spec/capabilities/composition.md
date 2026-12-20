---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/composition
kind: capability
title: Composition
narrator: the person
group: service
module: specification
specifies: service language
language: codified-2
retired: [g13, r13]
unbuilt: [r50]
---

# Composition

## Purpose
A requirement composed from a line form of flat slots, an optional condition, a trigger's actor, verb and object and a response's service, verb and object, returned as the language linearises its tree with its logical form, or refused naming the slot at fault and what the slot may hold.

## Behaviour
### [g1] A line form composed is returned as the language linearises its tree, with its logical form
- [r1] When the person composes a line form, the specification service shall return a requirement that has the tree of the line form and the logical form of the requirement.

### [g2] A line form with a condition slot is composed to a requirement with a precondition
- [r2] When the person composes a line form that has a condition slot, the specification service shall return a requirement that has a precondition.

### [g3] A line form with a slot that holds nothing the slot accepts is refused, naming the slot and what it accepts
- [r3] While a form slot of a line form holds no element that the form slot accepts, if the person composes the line form, then the specification service shall refuse the request and name the form slot and every element that the form slot accepts.

### [g4] The form slots of a line form are returned, each with whether it is optional and every element it accepts
- [r4] When the person lists the form slots of a line form, the specification service shall return every form slot of the line form, the necessity of every form slot of the line form and every element that a form slot of the line form accepts.

### [g5] A form slot that a line form already fills narrows what the other form slots are returned to accept
- [r5] While a form slot of a line form holds an element, when the person lists the form slots of the line form, the specification service shall return every element that the element admits.

### [g11] A line form with a refusal slot is composed to a requirement whose service refuses the request
- [r11] When the person composes a line form that has a refusal slot, the specification service shall return a requirement that has a refusal.

### [g12] A line form with a setting slot is composed to a requirement that sets an attribute to a value
- [r12] When the person composes a line form that has a setting slot, the specification service shall return a requirement that uses `set-attribute`.

### [g6] A line form with a negation slot is composed to a requirement whose act is negated
- [r6] When the person composes a line form that has a negation slot, the specification service shall return a requirement that uses `not-response`.

### [g7] A line form with a second act slot is composed to a requirement of two acts joined by and
- [r7] When the person composes a line form that has a second act slot, the specification service shall return a requirement that uses `and-response`.

### [g8] A line form with an owner slot is composed to a requirement that names the thing of a thing
- [r8] When the person composes a line form that has an owner slot, the specification service shall return a requirement that uses `of-relation`.

### [g9] A line form with a parameter slot is composed to a requirement whose request has the parameter
- [r9] When the person composes a line form that has a parameter slot, the specification service shall return a requirement that uses `request-params`.

### [g10] A requirement composed parses back to the tree of its line form
- [r10] While a requirement has the tree of a line form, when the person parses the requirement, the language service shall return the tree of the line form.

### [g14] A thing a setting slot holds narrows the setting's attribute and value to that thing's
- [r14] While a setting slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return every element that the model object admits.

### [g15] A service a response slot holds narrows the response verb to the verbs of that service's operations
- [r15] While a response slot of a line form holds a model service, when the person lists the form slots of the line form, the specification service shall return every model operation that the model service admits.

### [g16] A verb a response slot holds narrows the response object to the objects its frames take
- [r16] While a response slot of a line form holds a model operation, when the person lists the form slots of the line form, the specification service shall return every model object that the model operation admits.

### [g17] A line form whose response slot holds several things is composed to a requirement that names them joined by and
- [r17] While a response slot of a line form holds two elements, when the person composes the line form, the specification service shall return a requirement that uses `and-list`.

### [g18] A line form with several parameter slots is composed to a requirement whose request has each parameter
- [r18] When the person composes a line form that has two parameter slots, the specification service shall return a requirement that uses `request-params`.

### [g19] A line form with a missing parameter slot is composed to a requirement whose request is made without the parameter
- [r19] When the person composes a line form that has a missing parameter slot, the specification service shall return a requirement that uses `request-params`.

### [g20] A line form with a refusal slot and no refusal reason slot is composed to a requirement that refuses the request and names no reason
- [r20] When the person composes a line form that has a refusal slot and no refusal reason slot, the specification service shall return a requirement that has a refusal.

### [g21] A trigger slot accepts every kind of agent by its noun, beside the actors
- [r21] While a domain model holds an agent object, when the person lists the form slots of a line form, the specification service shall return a trigger slot of the line form that accepts the agent object.

### [g22] A kind of agent a trigger slot holds is composed with a, as the actor of the trigger
- [r22] While a trigger slot of a line form holds an agent object, when the person composes the line form, the specification service shall return a requirement that uses `a-noun`.

### [g23] A kind of agent a trigger slot holds narrows the trigger verb as an actor does
- [r23] While a trigger slot of a line form holds an agent object, when the person lists the form slots of the line form, the specification service shall return every model operation that the agent object admits.

### [g24] A line form with a second object slot is composed to a requirement whose act takes a recipient after a fixed word
- [r24] When the person composes a line form that has a second object slot, the specification service shall return a requirement that has a recipient.

### [g25] A verb a form slot holds narrows the second object to the recipients its frames take after a fixed word
- [r25] While a form slot of a line form holds a model operation, when the person lists the form slots of the line form, the specification service shall return every recipient that the model operation admits.

### [g26] A line form with a second condition slot is composed to a requirement whose conditions are joined by and
- [r26] When the person composes a line form that has a second condition slot, the specification service shall return a requirement that uses `and-condition`.

### [g27] A line form with a condition negation slot is composed to a requirement whose condition is negated
- [r27] When the person composes a line form that has a condition negation slot, the specification service shall return a requirement that uses `not-condition`.

### [g28] A line form with a condition member slot is composed to a requirement whose condition's thing holds another
- [r28] When the person composes a line form that has a condition member slot, the specification service shall return a requirement that uses `holds-relation`.

### [g29] A line form with a condition container slot is composed to a requirement whose condition's thing is in another
- [r29] When the person composes a line form that has a condition container slot, the specification service shall return a requirement that uses `is-in`.

### [g30] A thing a second condition slot holds narrows the second condition's attribute, value and state to that thing's
- [r30] While a second condition slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return every element that the model object admits.

### [g31] A line form with a determiner slot is composed to a requirement that says its thing with the determiner
- [r31] When the person composes a line form that has a determiner slot, the specification service shall return a requirement that uses the construct of the determiner slot.

### [g32] A line form with a relative clause slot is composed to a requirement that says a relative clause on its thing
- [r32] When the person composes a line form that has a relative clause slot, the specification service shall return a requirement that uses the construct of the relative clause slot.

### [g33] A thing slot is listed with its determiner slot and its relative clause slot, narrowed to what its thing admits
- [r33] While a thing slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return the determiner slot of the thing slot, the relative clause slot of the thing slot and every element that the model object admits.

### [g34] A line form with a comparison slot is composed to a requirement that compares a value or a count
- [r34] When the person composes a line form that has a comparison slot, the specification service shall return a requirement that uses the construct of the comparison slot.

### [g35] A line form with an order slot is composed to a requirement that orders the thing of its response
- [r35] When the person composes a line form that has an order slot, the specification service shall return a requirement that uses the construct of the order slot.

### [g37] A response slot that names a thing is listed with its order slot, narrowed to what its thing admits
- [r37] While a response slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return the order slot of the response slot and every element that the model object admits.

### [g38] A condition slot is listed with its comparison slot, narrowed to what its thing admits
- [r38] While a condition slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return the comparison slot of the condition slot and every element that the model object admits.

### [g40] A line form with a condition member slot and no value slot is composed to a requirement whose condition's thing holds another
- [r40] When the person composes a line form that has a condition member slot and no value slot, the specification service shall return a requirement that uses `holds-relation`.

### [g41] A line form with a condition container slot and no value slot is composed to a requirement whose condition's thing is in another
- [r41] When the person composes a line form that has a condition container slot and no value slot, the specification service shall return a requirement that uses `is-in`.

### [g36] A second condition with a condition member slot and no value slot is composed to a condition whose thing holds another
- [r36] While a second condition slot of a line form has a condition member slot and no value slot, when the person composes the line form, the specification service shall return a requirement that uses `holds-relation`.

### [g42] A second condition with a condition container slot and no value slot is composed to a condition whose thing is in another
- [r42] While a second condition slot of a line form has a condition container slot and no value slot, when the person composes the line form, the specification service shall return a requirement that uses `is-in`.

### [g43] The determiner of a condition container slot is composed to the construct that says the container with it
- [r43] While a condition container slot of a line form has a determiner slot, when the person composes the line form, the specification service shall return a requirement that uses the construct of the determiner slot.

### [g39] A condition container slot that holds a model object is listed with its determiner slot
- [r39] While a condition container slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return the determiner slot of the condition container slot.

### [g44] A line form whose second object slot has a determiner slot is composed to a requirement that says the second object with the determiner
- [r44] While a second object slot of a line form has a determiner slot, when the person composes the line form, the specification service shall return a requirement that uses the construct of the determiner slot.

### [g45] A line form whose second object slot has a relative clause slot is composed to a requirement that says a relative clause on the second object
- [r45] While a second object slot of a line form has a relative clause slot, when the person composes the line form, the specification service shall return a requirement that uses the construct of the relative clause slot.

### [g46] A second object slot is listed with its determiner slot and its relative clause slot, narrowed to what its thing admits
- [r46] While a second object slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return the determiner slot of the second object slot, the relative clause slot of the second object slot and every element that the model object admits.

### [g47] A line form whose trigger slot holds an intransitive verb is composed to a requirement whose actor acts with nothing after the verb
- [r47] While a trigger slot of a line form holds an intransitive verb, when the person composes the line form, the specification service shall return a requirement that uses `intransitive`.

### [g48] A thing a trigger slot holds narrows the trigger verb to the intransitive verbs it may act with, beside its operations
- [r48] While a trigger slot of a line form holds an element, when the person lists the form slots of the line form, the specification service shall return every intransitive verb that the element admits.

### [g50] A line form with a setting and a response verb is refused, naming the second act slot as the way to add the act beside the setting
- [r50] While the setting slot of a line form holds an element and the response slot of the line form holds a model operation, if the person composes the line form, then the specification service shall refuse the request and name a second act slot.

