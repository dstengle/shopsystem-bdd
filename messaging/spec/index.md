---
id: bounded-context/missingmass.io/shopsystem/messaging
kind: bounded-context
language: codified-2
title: messaging
imports: [base, request]
---

# messaging

## Composition

| module | kind | capabilities |
|---|---|---|
| conversations | module | conversations, mail-client, runs, transactions, questions, notices, threads |
| shop-agent | port | shop-agent |
