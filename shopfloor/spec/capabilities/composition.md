---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/composition
kind: capability
title: Composition
narrator: the person
group: service
module: specification
specifies: service language
language: codified-2
retired: []
unbuilt: [r4, r5]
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

