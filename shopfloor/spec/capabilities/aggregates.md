---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/aggregates
kind: capability
title: Aggregates
narrator: the person
group: service
module: specification
specifies: service language
language: codified-2
retired: [g2, r2, g4, r4, g9, r9]
unbuilt: [r14, r15, r16, r17, r18]
---

# Aggregates

## Purpose
The requirements that the structure of an aggregate gives, read from the domain model in the requirement grammar.

## Behaviour
### [r1] The requirements an aggregate's structure gives are read
When the person derives the requirements of an aggregate, the specification service shall return every derived requirement of the aggregate.

### [r3] Removing a part that another links to gives the refusal while one does
While a use case removes an element and an aggregate holds the element and the aggregate holds a different element that links to the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `dependent`.

### [r5] Adding a part that has a form gives the refusal of a text outside it
While a use case adds an element and an aggregate holds the element and the element has an element form, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `form`.

### [r6] Removing a part gives the refusal of one that is not there
While a use case removes an element and an aggregate holds the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `presence`.

### [r8] The requirements of an aggregate outside the domain model are refused
If the person derives the requirements of an aggregate that this specification does not hold, then the specification service shall refuse the request and name the aggregate.

### [r10] Removing a part that its own kind links to gives the refusal while one does
While a use case removes an element and an aggregate holds the element and the element links to the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `dependent`.

### [r11] Adding a part with another it links to gives the refusal of one the aggregate does not hold
While an aggregate holds every element and a use case for an operation adds an element and the element links to a different element that the operation accepts, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `reference`.

### [r12] Adding a part with another it requires gives the refusal without it
While a use case for an operation adds an element and an aggregate holds the element and the element requires a different element that the operation accepts, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `cardinality`.

### [r13] Adding a part with one of its own kind it links to gives the refusal of one the aggregate does not hold
While a use case for an operation adds an element and an aggregate holds the element and the element links to the element and the operation accepts the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `reference`.

### [r14] The requirements a query's operation gives are read
When the person derives the requirements of a use case, the specification service shall return every derived requirement of the use case.

### [r15] Reading a thing gives the requirement that returns it
While a use case reads an element, when the person derives the requirements of the use case, the specification service shall return a derived requirement whose basis is `whole`.

### [r16] Reading a thing with a part its operation accepts gives the requirement that returns the part
While a use case for an operation reads an element and the element links to a different element that the operation accepts, when the person derives the requirements of the use case, the specification service shall return a derived requirement whose basis is `part`.

### [r17] Reading with an operation that refuses what is not there gives the refusal that names it
While a use case for an operation reads an element and the operation declares a reason, when the person derives the requirements of the use case, the specification service shall return a derived requirement whose basis is `absence`.

### [r18] The requirements of a use case outside the domain model are refused
If the person derives the requirements of a use case that this specification does not hold, then the specification service shall refuse the request and name the use case.

