---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-quote-and-a-directive-are-artifacts-of-the-record-which-may-reference-a-message-thread
kind: design-decision
summary: "Quotes and directives stay artifacts of shopfloor's record, never messages; an artifact may reference a message thread as it references a transcript today."
date: 2026-12-02
status: accepted
tier: judgement
source: [quote-143]
---

# 0163. A quote and a directive are artifacts of the record, which may reference a message thread

## Context

The person (quote-143): a quote is its own artifact as part of the record; messaging is not to drive the state of the whole system, only what is in motion; referencing message threads as transcripts are referenced now is fine.

## Decision

A quote and a directive are artifacts of shopfloor's record module. When the words came in a message, the artifact references the message's thread, as a quote references a transcript today; the message never stands in for the artifact.

## Alternatives

Quotes and directives kept as messages read by the backlog: messaging would hold state of the system that is not in motion.
