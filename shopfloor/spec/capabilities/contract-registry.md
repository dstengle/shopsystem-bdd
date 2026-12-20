---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/contract-registry
kind: capability
title: Contract registry
narrator: the specification service
group: service
module: registry
specifies: service contract-registry
language: codified-2
retired: []
unbuilt: []
---

# Contract registry

## Purpose
The contracts the specification keeps and finds through a driven port: a contract deposited at a version, and the contract of a bounded context retrieved at a version, wherever an adapter keeps them.

## Behaviour
### [r1] A contract deposited is kept by the registry
When the specification service deposits a contract, the contract registry service shall complete the request.
Relied on by: checking#r127

### [r2] A contract retrieved is returned by the registry
When the specification service retrieves a contract, the contract registry service shall return the contract.
Relied on by: checking#r131

### [r3] A contract retrieved at a version never deposited is refused by the registry
If the specification service retrieves a contract with a version that no contract has, then the contract registry service shall refuse the request and name the version.
Relied on by: checking#r126

### [r4] A contract registered for an adapter spec is kept by the registry
When the specification service registers a contract for an adapter spec, the contract registry service shall complete the request.
Relied on by: checking#r137, checking#r138

### [r5] A contract deregistered for an adapter spec is no longer kept by the registry
When the specification service deregisters a contract for an adapter spec, the contract registry service shall complete the request.
Relied on by: checking#r142
