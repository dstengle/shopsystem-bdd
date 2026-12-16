---
id: design-decision/missingmass.io/shopsystem/messaging/work-between-contexts-and-conversations-with-a-person-share-the-messaging-backbone-and-differ-in-structure
kind: design-decision
summary: "Messaging carries both a semi-structured conversation with a person and a structured transaction of work between contexts, each viewable like any thread; a transaction is tied to the work it serves, and a question from work to the person belongs to that work."
date: 2026-12-16
status: accepted
tier: judgement
source: [quote-7, quote-8]
---

# 0001. Work between contexts and conversations with a person share the messaging backbone, and differ in structure

## Context

Weighing T3 Code's child threads for delegation (an agent's delegated task a chat thread linked to its parent) against epic-1's i10 and i12, the person set out how work flows: a product's job makes slices, slices make work for contexts, and each context has a control graph that runs the work fed to it. Work enters a context by a conversation with a person, which has some structure and flow, or by a structured negotiation or transaction with another context, traceable to the flow of work rather than to chat threads (quote-7). They kept one backbone for both: work between contexts uses messaging and is viewable like anything else, only different from a chat with a person (quote-8).

## Decision

One messaging backbone, the same store, mailboxes, threads, notices and list, search and read, carries two kinds of exchange. (1) A conversation with a person is semi-structured: it has a flow (saying what is wanted, refining it, deciding) but its messages are free text. What it settles becomes work (an idea, a refined item, a go-ahead) and from then on that work moves through the flow of work; the conversation is not the work's parent. (2) Work between contexts is a structured transaction: typed messages with defined states (as a request's proposed, offered, accepted, delivered), each transaction naming the work it serves (the slice or item it came from), so it is traced through the flow of work, job to slice to a context's work, not through threads. It is viewable as a thread like any other. Neither kind is a child thread of another: the flow of work gives every piece of work its parent. A question that work puts to the person (a parked item, a decision a graph needs) belongs to that work; it is shown to the person in a conversation and its answer goes back to the work. A transaction never passes through a conversation; when it needs the person, it asks as work does.

## Alternatives

A child chat thread for each delegated task, as T3 Code does: rejected, it would duplicate the flow of work's own trace with a weaker one. A separate channel for transactions, apart from messaging: rejected by the person (quote-8), no compelling reason for two backbones. Request and response as plain messages of a chat thread (i10, i12 as first written): rejected, a transaction needs states and its tie to the work it serves.
