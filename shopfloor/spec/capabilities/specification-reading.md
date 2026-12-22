---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/specification-reading
kind: capability
title: Specification reading
narrator: the person
group: service
module: specification
specifies: service language
language: codified-2
retired: []
unbuilt: [r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13, r14, r15, r16, r17, r18, r19, r20, r21, r22, r23]
---

# Specification reading

## Purpose
The specification read with shop: a capability, a module and an adapter contract, each whole or by the part asked for, and the product, the settings and the index file, each whole.

## Behaviour
### [r1] Reading a capability gives its whole text
When a session reads a capability without a section and a search phrase, the specification service shall return the capability.

### [r2] Reading a capability with one of its sections gives that section
When a session reads a capability with a section of the capability, the specification service shall return the section.

### [r3] Reading a capability with a search phrase gives each requirement the search phrase matches
While a search phrase matches a requirement of a capability, when a session reads the capability with the search phrase, the specification service shall return the requirement.

### [r4] Reading a capability with a search phrase leaves out a requirement the search phrase does not match
While a capability has a requirement that a search phrase does not match, when a session reads the capability with the search phrase, the specification service shall not return the requirement.

### [r5] Reading a capability that does not exist is refused, naming it
If a session reads a capability that does not exist, then the specification service shall refuse the request and name the capability.

### [r6] Reading a capability with a section it does not have is refused, naming the section
If a session reads a capability with a section that the capability does not have, then the specification service shall refuse the request and name the section.

### [r7] Reading a module gives its whole text
When a session reads a module without a section and an element, the specification service shall return the module.

### [r8] Reading a module with one of its sections gives that section
When a session reads a module with a section of the module, the specification service shall return the section.

### [r9] Reading a module with an object, a service or a relation of it gives that element
When a session reads a module with an element in the module, the specification service shall return the element.

### [r10] Reading a module that does not exist is refused, naming it
If a session reads a module that does not exist, then the specification service shall refuse the request and name the module.

### [r11] Reading a module with a section it does not have is refused, naming the section
If a session reads a module with a section that the module does not have, then the specification service shall refuse the request and name the section.

### [r12] Reading a module with an element it does not hold is refused, naming the element
If a session reads a module with an element that the module does not hold, then the specification service shall refuse the request and name the element.

### [r13] Reading the terms of a module gives every one of them
When a session reads the terms of a module, the specification service shall return every term in the module.

### [r14] Reading the terms of a module that does not exist is refused, naming the module
If a session reads the terms of a module that does not exist, then the specification service shall refuse the request and name the module.

### [r15] Reading an adapter contract gives its whole text
When a session reads an adapter contract without a contract table, the specification service shall return the adapter contract.

### [r16] Reading an adapter contract with one of its tables gives that table
When a session reads an adapter contract with a contract table in the adapter contract, the specification service shall return the contract table.

### [r17] Reading an adapter contract that does not exist is refused, naming it
If a session reads an adapter contract that does not exist, then the specification service shall refuse the request and name the adapter contract.

### [r18] Reading an adapter contract with a table it does not hold is refused, naming the table
If a session reads an adapter contract with a contract table that the adapter contract does not hold, then the specification service shall refuse the request and name the contract table.

### [r19] Reading the product gives the whole of it
When a session reads a product, the specification service shall return the product.

### [r20] Reading a product that does not exist is refused, naming it
If a session reads a product that does not exist, then the specification service shall refuse the request and name the product.

### [r21] Reading the settings file gives its whole text
When a session reads a settings file, the specification service shall return the settings file.

### [r22] Reading a settings file that does not exist is refused, naming it
If a session reads a settings file that does not exist, then the specification service shall refuse the request and name the settings file.

### [r23] Reading the index file gives its whole text
When a session reads an index file, the specification service shall return the index file.

