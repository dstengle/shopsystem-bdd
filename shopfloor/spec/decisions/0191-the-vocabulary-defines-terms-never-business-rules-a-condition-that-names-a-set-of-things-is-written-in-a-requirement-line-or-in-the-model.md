---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-vocabulary-defines-terms-never-business-rules-a-condition-that-names-a-set-of-things-is-written-in-a-requirement-line-or-in-the-model
kind: design-decision
summary: "A vocabulary entry says what a word means and never which things a business rule picks out; a condition over several attributes is written in the line that needs it (several whose clauses), and an abstraction of it is a model term whose setting is a requirement line, so it stays traceable."
date: 2026-12-09
status: accepted
tier: judgement
source: [quote-248]
---

# 0191. The vocabulary defines terms, never business rules: a condition that names a set of things is written in a requirement line or in the model

## Context

i1342 shaped batches r293, whose fan-out could name findings by only one whose clause, so already corrected fix-now findings would be corrected again. The session proposed defining an adjective 'outstanding' in the vocabulary. The person, in quote-248: any abstraction belongs on the model, setting it would be a traceable requirement line, and keeping it in the vocabulary would leak business decisions into definitions; vocabulary is for terms, not ideas.

## Decision

A vocabulary entry defines a term: what the word names and its forms. It does not hold a business rule, such as an adjective defined as 'open and whose triage is fix now'. A line that picks out things by several conditions says them in the line, with as many whose clauses as it needs. Where an abstraction is wanted, it goes on the model (an attribute or state of the thing), and what sets it is a requirement line, which is traced and checked like any other. Grammar work follows from this: a fan-out takes several whose clauses (i1344), and b320's adjective defined by a sentence does not carry a business rule.

## Alternatives

An adjective defined by a sentence in the vocabulary (outstanding = open and fix now): rejected, it hides a business rule in a definition where no line traces it. A model change so that one condition suffices (an observation is never open): possible where it is the model's own fact, but not as a device to shorten a line.
