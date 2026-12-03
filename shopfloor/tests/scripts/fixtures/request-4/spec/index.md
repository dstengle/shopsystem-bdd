---
id: bounded-context/example.org/fixture/request-4
title: The smallest context in request words
language: codified-2
imports: [request]
---

# The smallest context in request words

The words grammar 4's corpora and reading rules are parsed in (the domain contract design, §9.4): the request pack
imported, a domain model (`spec/modules/work.md`) and its vocabulary (`spec/vocabulary/`), so its lines say a request in
domain words ("When the person opens the board, the work service shall complete the request."). grammar/corpus/
core-4.txt, refused.txt and grammar/language.md are parsed in it. It is not this repository's spec.

## Composition

| module | kind | capabilities |
|---|---|---|
| work | core | |
