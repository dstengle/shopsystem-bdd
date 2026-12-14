---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/aggregates
kind: capability
title: Aggregates
narrator: the person
group: service
module: specification
specifies: service language
language: codified-2
retired: []
unbuilt: [r9, r10]
---

# Aggregates

## Purpose
The requirements that the structure of an aggregate gives, read from the domain model in the requirement grammar.

## Behaviour
### [g1] The requirements an aggregate's structure gives are read
- [r1] When the person derives the requirements of an aggregate, the specification service shall return every derived requirement of the aggregate.

### [g2] Adding a part that links to another gives the refusal of one the aggregate does not hold
- [r2] While a use case adds an element and an aggregate holds the element and the aggregate holds a different element that the element links to, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `reference`.

### [g3] Removing a part that another links to gives the refusal while one does
- [r3] While a use case removes an element and an aggregate holds the element and the aggregate holds a different element that links to the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `dependent`.

### [g4] Adding a part that requires another gives the refusal without it
- [r4] While a use case adds an element and an aggregate holds the element and the element requires a different element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `cardinality`.

### [g5] Adding a part that has a form gives the refusal of a text outside it
- [r5] While a use case adds an element and an aggregate holds the element and the element has an element form, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `form`.

### [g6] Removing a part gives the refusal of one that is not there
- [r6] While a use case removes an element and an aggregate holds the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `presence`.

### [g8] The requirements of an aggregate outside the domain model are refused
- [r8] If the person derives the requirements of an aggregate that this specification does not hold, then the specification service shall refuse the request and name the aggregate.

### [g9] Adding a part that links to its own kind gives the refusal of one the aggregate does not hold
- [r9] While a use case adds an element and an aggregate holds the element and the element links to the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `reference`.

### [g10] Removing a part that its own kind links to gives the refusal while one does
- [r10] While a use case removes an element and an aggregate holds the element and the element links to the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `dependent`.

