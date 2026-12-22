---
id: module/missingmass.io/shopsystem/interfaces/surfaces
kind: module
imports: []
---

# Surfaces

## Purpose

What a bounded context's part of an interface shows and offers in each of its states, written down and checked against the domain model of the bounded context.

```model
actor the person kind of agent

service surfaces
  operation check(surface)  outcomes: passed | failed → each fault | refused: surface that does not exist, bounded context with no readable domain model

object bounded context
  relations: has → domain model (one)

object domain model
  attributes: legibility: readable | not readable
  relations: holds → object | attribute | operation (many)

object object

object attribute

object operation
  relations: has → refusal (many)

object refusal

object surface
  relations: has → bounded context | purpose (one)
  relations: has → surface state (many)
  relations: has → surface name (one)
  relations: has → domain model (one)

object purpose kind of text

object surface state
  attributes: kind: filled | empty | refused; applicability: applicable | not applicable
  relations: shows → object | attribute (many)
  relations: offers → operation (many)
  relations: concerns → operation (one, optional)
  relations: has → reason (one, optional)

object reason kind of text

object surface name kind of text

object surface form kind of artifact
```
