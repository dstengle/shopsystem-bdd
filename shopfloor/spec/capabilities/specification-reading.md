---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/specification-reading
kind: capability
title: Specification reading
narrator: the person
group: service
module: specification
specifies: service language
language: codified-2
retired: [r1, r2, r5, r6, r7, r8, r9, r10, r11, r12, r13, r14, r15, r16, r17, r18, r19, r20, r21, r22, r23]
unbuilt: []
---

# Specification reading

## Purpose
The specification read with shop: a capability, a module and an adapter contract, each whole or by the part asked for, and the product, the settings and the index file, each whole.

## Behaviour
### [r3] Reading a capability with a search phrase gives each requirement the search phrase matches
While a search phrase matches a requirement of a capability, when a session reads the capability with the search phrase, the specification service shall return the requirement.

### [r4] Reading a capability with a search phrase leaves out a requirement the search phrase does not match
While a capability has a requirement that a search phrase does not match, when a session reads the capability with the search phrase, the specification service shall not return the requirement.

