---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-task-belongs-to-the-product
kind: design-decision
summary: "What a person sets out to do is stated in the product, under a job, and names no screen; the route through screens belongs to the interface."
date: 2026-12-14
status: accepted
tier: judgement
source: [quote-298]
---

# 0203. A task belongs to the product

## Context

The research on specifying UI and UX (i1592) asked whether a task is the product's or one interface's; the person answered: the product.

## Decision

A task, what one of the product's actors sets out to do, is the product's, under a job, and names no screen or page. How a person gets it done through the screens of one interface is stated with that interface.

## Alternatives

A task of one interface: the same aim would be stated again for each interface, and a journey over several bounded contexts would have no owner.
