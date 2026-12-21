---
id: bounded-context/missingmass.io/shopsystem/interfaces
kind: bounded-context
title: interfaces
language: codified-2
imports: [base, request]
---

# interfaces

## Purpose

Lets the parts of a product's interface be specified and checked as its domain is: what a bounded context's part shows and offers in each state, the flow a task takes, and the pages and standing rules of a channel.

## Composition

| module | kind | capabilities |
|---|---|---|
| surfaces | module | surfaces |
| channels | module | channels |
