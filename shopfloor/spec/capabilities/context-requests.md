---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/context-requests
kind: capability
title: Context requests
narrator: the person
group: service
module: tracking
specifies: object context request, service context requests
language: codified-2
retired: [g19, r19, g29, r29, g1, r1, g5, r5]
unbuilt: [r65]
---

# Context requests

## Purpose
The requests between bounded contexts: raised by an asker, answered by its upstream turn by turn, settled line by line,
accepted into an item and resolved once delivered.

## Behaviour

### [r2] A refused request line keeps its reason
When a session settles a request line of a context request with the line outcome `refused`, the context requests service shall set the line outcome of the request line to `refused`, keep a line reason of the request line and keep the context request.

### [r3] A request line is not refused without a reason
If a session settles a request line with the line outcome `refused` and without a line reason, then the context requests service shall refuse the request and name the line reason.

### [r4] A context request raised for another is kept
When the person raises a context request for a context request, the context requests service shall keep the context request.
Restates: requests#r29@0.29.

### [r6] A context request of an upstream entry with an origin and a thread is refused
While this bounded context holds an upstream entry, if the person raises a context request with an origin and a thread, then the context requests service shall refuse the request and name the origin.
Restates: requests#r30@0.29.

### [r7] A context request from a text that does not identify this bounded context is refused
If the person raises a context request with a text that does not identify this bounded context, then the context requests service shall refuse the request and name the text.
Restates: requests#r32@0.29.

### [r8] A request line accepted in an open context request is kept
While a context request is `open`, when the person settles a request line in the context request with the line outcome `accepted`, the context requests service shall set the line outcome of the request line to `accepted` and keep the context request.
Restates: requests#r12@0.29, requests#r15@0.29, requests#r5@0.29.

### [r9] A request line is not settled while the context request awaits its asker
While a context request is `awaiting-asker`, if the person settles a request line in the context request, then the context requests service shall refuse the request and name the context request.
Restates: requests#r16@0.29.

### [r10] A request line of a context request not asked of this bounded context is not settled
While a context request is `open` and the context request does not address this bounded context, if the person settles a request line in the context request, then the context requests service shall refuse the request and name the context request.
Restates: requests#r33@0.29, requests#r55@0.29.

### [r11] A question asked on an open context request is kept
While a context request is `open`, when the person asks a question on the context request, the context requests service shall keep the question.
Restates: requests#r20@0.29, requests#r5@0.29.

### [r12] A reply to a context request this bounded context asked is kept
While a context request is `awaiting-asker` and the context request originates from this bounded context, when the person replies to the context request, the context requests service shall keep an answer.
Restates: requests#r21@0.29, requests#r4@0.29.

### [r13] A context request that is not accepted is not resolved
While a context request is not `accepted`, if the person resolves the context request, then the context requests service shall refuse the request and name the context request.
Restates: requests#r10@0.29.

### [r14] The context requests are given with their status and the observations no context request cites
When the person surveys this bounded context, the context requests service shall return every context request, the status of every context request and every observation that no context request cites.
Restates: requests#r50@0.29, requests#r64@0.29.

### [r15] A context request inspected gives its status and request lines
When the person inspects a context request, the context requests service shall return the status of the context request and every request line in the context request.
Restates: work-queue#r59@0.29.

### [r16] A context request raised is kept open with its thread
When the person raises a context request, the context requests service shall keep a context request whose status is `open` and a thread of the context request.
Restates: requests#r12@0.29, requests#r4@0.29, requests#r44@0.29, requests#r28@0.29.

### [r17] A context request to a bounded context with no channel is refused
If the person raises a context request with a bounded context that has no channel, then the context requests service shall refuse the request and name the bounded context.

### [r18] An offer on an open context request awaits its asker
While a context request is `open`, when a session offers on the context request, the context requests service shall keep an entry on the context request and set the status of the context request to `awaiting-asker`.

### [r20] Lines proposed to a context request are kept
While a context request is `awaiting-asker`, when the person proposes to the context request, the context requests service shall keep a request line.

### [r21] An entry not held is kept when the session catches up
While an entry on a context request conforms to the entry form and the context request does not hold the entry, when a session catches up, the context requests service shall keep the entry and return every context request.

### [r22] The asker's turn passed goes to the upstream
While a context request is `awaiting-asker`, when the person passes the turn of the context request, the context requests service shall set the status of the context request to `awaiting-upstream`, set the side of the context request to `upstream` and keep an entry on the context request.
Restates: requests#r18@0.29, requests#r7@0.29.

### [r23] The upstream's turn passed with a request line not settled goes to the asker
While a context request is `open` and a request line in the context request is not `accepted`, `refused` or `withdrawn`, when the person passes the turn of the context request, the context requests service shall set the status of the context request to `awaiting-asker` and keep an entry on the context request.
Restates: requests#r17@0.29.

### [r24] The upstream's turn passed with every request line settled and one accepted keeps the side
While a context request is `open` and a request line in the context request is `accepted` and every request line in the context request is one of `accepted`, `refused` or `withdrawn`, when the person passes the turn of the context request, the context requests service shall keep an entry on the context request and keep the side of the context request.
Restates: requests#r23@0.29, requests#r8@0.29.

### [r25] The upstream's turn passed with every request line refused refuses the context request
While a context request is `open` and a request line in the context request is `refused` and every request line in the context request is `refused`, when the person passes the turn of the context request, the context requests service shall set the status of the context request to `refused` and keep an entry on the context request.
Restates: requests#r9@0.29.

### [r26] A request line that does not conform to the requirement grammar is not accepted
While a request line does not conform to the requirement grammar of this bounded context, if a session settles the request line with the line outcome `accepted`, then the context requests service shall refuse the request and name the request line.
Restates: requests#r2@0.29, requests#r59@0.29.

### [r27] A context request accepted is kept as a shaped item
While a context request is `open` and a request line in the context request is `accepted` and every request line in the context request is one of `accepted`, `refused` or `withdrawn`, when the person accepts the context request, the context requests service shall set the status of the context request to `accepted`, keep an item whose status is `shaped` and keep an entry on the context request.

### [r28] A context request with a request line not settled is not accepted
While a request line in a context request is not `accepted`, `refused` or `withdrawn`, if the person accepts the context request, then the context requests service shall refuse the request and name the request line.

### [r30] No context request is raised while this repository rejects a change
While this repository is `rejecting`, if the person raises a context request, then the context requests service shall refuse the request, name this repository and not keep a thread.

### [r31] No turn is passed while this repository rejects a change
While this repository is `rejecting` and a context request is `open`, if the person passes the turn of the context request, then the context requests service shall refuse the request, name this repository and not keep an entry on the context request.

### [r32] No context request is served while this repository rejects a change
While this repository is `rejecting` and a context request is `awaiting-asker`, if the person serves the context request, then the context requests service shall refuse the request, name this repository and not keep an entry on the context request.

### [r33] A context request asked of this bounded context is not replied to
While a context request addresses this bounded context and the context request does not originate from this bounded context, if the person replies to the context request, then the context requests service shall refuse the request and name the context request.

### [r34] The asker's turn of a context request asked of this bounded context is not passed
While a context request addresses this bounded context and the context request does not originate from this bounded context and the context request is `awaiting-asker`, if the person passes the turn of the context request, then the context requests service shall refuse the request and name the context request.

### [r35] The upstream's turn of an open context request this bounded context asked is not passed
While a context request originates from this bounded context and the context request does not address this bounded context and the context request is `open`, if the person passes the turn of the context request, then the context requests service shall refuse the request and name the context request.

### [r36] The upstream's turn of a context request this bounded context asked is not passed
While a context request originates from this bounded context and the context request does not address this bounded context and the context request is `awaiting-upstream`, if the person passes the turn of the context request, then the context requests service shall refuse the request and name the context request.

### [r37] An asker's entry holding an upstream's field is kept without the field
While an entry on a context request conforms to the entry form and the side of the entry is `asker` and the entry holds a field whose side is `upstream` and the context request does not hold the entry, when a session catches up, the context requests service shall keep the entry and not keep the field.

### [r38] An entry on a closed context request changes neither its status nor its side
While a context request is one of `delivered`, `refused` or `withdrawn` and an entry on the context request conforms to the entry form and the context request does not hold the entry, when a session catches up, the context requests service shall keep the entry and keep the status of the context request and the side of the context request.

### [r39] A context request for another raised with an origin from an upstream entry is refused
While this bounded context holds an upstream entry, if the person raises a context request for a context request with an origin, then the context requests service shall refuse the request and name the origin.
Restates: requests#r30@0.29.

### [r40] An upstream's entry holding an asker's field is kept without the field
While an entry on a context request conforms to the entry form and the side of the entry is `upstream` and the entry holds a field whose side is `asker` and the context request does not hold the entry, when a session catches up, the context requests service shall keep the entry and not keep the field.

### [r41] A context request inspected gives the line reasons
While a request line in a context request has a line reason, when the person inspects the context request, the context requests service shall return the line reason.

### [r42] An offer gives the context request and its status
When the person offers on a context request, the context requests service shall return the context request and the status of the context request.

### [r43] A proposal gives the context request and its status
When the person proposes to a context request, the context requests service shall return the context request and the status of the context request.

### [r44] A reply gives the context request and its status
When the person replies to a context request, the context requests service shall return the context request and the status of the context request.

### [r45] A turn passed gives the context request and its status
When the person passes the turn of a context request, the context requests service shall return the context request and the status of the context request.

### [r46] A context request raised with no sender originates from this bounded context
When the person raises a context request without a text, the context requests service shall keep a context request that originates from this bounded context.

### [r47] An offer of a capability holds every requirement of it
When a session offers on a context request with a capability, the context requests service shall keep an entry that holds every requirement of the capability.

### [r48] An offer of a capability holds each term its requirements mention
While a requirement of a capability mentions a term, when a session offers on a context request with the capability, the context requests service shall keep an entry that holds the term.

### [r49] An offer of a capability holds no given block of it
While a capability holds a given block, when a session offers on a context request with the capability, the context requests service shall keep an entry that does not hold the given block.

### [r50] An offer of a capability holds no term its requirements do not mention
While a term is in the bounded context and a capability has no requirement that mentions the term, when a session offers on a context request with the capability, the context requests service shall keep an entry that does not hold the term.

### [r51] A context request is not resolved while its channel rejects a change to its thread
While a context request is `accepted` and the context request has a thread on a channel whose availability is `rejecting`, if the person resolves the context request, then the context requests service shall refuse the request and name the thread.

### [r52] A context request is not served while its channel rejects a change to its thread
While a context request is `awaiting-asker` and the context request has a thread on a channel whose availability is `rejecting`, if the person serves the context request, then the context requests service shall refuse the request and name the thread.

### [r54] A request's issue is never left out of step with its record
While a context request is `awaiting-asker`, when the person serves the context request, the context requests service shall set the status of the context request to `delivered`, keep a resolution, keep an entry on the context request and set the status of the thread of the context request to `closed`.

### [r55] An accepted context request resolved is delivered and its thread closed
While a context request is `accepted`, when the person resolves the context request, the context requests service shall set the status of the context request to `delivered`, keep a resolution, set the side of the context request to `asker`, keep an entry on the context request and set the status of the thread of the context request to `closed`.

### [r56] A turn passed is posted though the channel does not provide its thread
While a context request is `awaiting-asker` and a channel does not provide the thread of the context request, when the person passes the turn of the context request, the context requests service shall set the status of the context request to `awaiting-upstream`, set the side of the context request to `upstream` and keep an entry on the context request.

### [r57] A term proposal suggested is kept on its context request
When the person suggests a term proposal for a context request, the context requests service shall keep a context request that holds the term proposal and keep an entry on the context request.

### [r58] An accepted term proposal brings its term into the item
While a context request holds a term proposal whose line outcome is `accepted`, when the person accepts the context request, the context requests service shall keep an item that holds every term that the term proposal concerns.

### [r59] A term proposal out of the asker's turn is refused
While a context request is `awaiting-upstream`, if the person suggests a term proposal for the context request, then the context requests service shall refuse the request and name the context request.

### [r60] A term proposal out of the vocabulary-entry form is refused
If the person suggests a term proposal that does not conform to the vocabulary-entry form, then the context requests service shall refuse the request and name the term proposal.

### [r61] A counter-proposal keeps the turn with the upstream
When a session settles a request line of a context request with the line outcome `rewritten`, the context requests service shall set the line outcome of the request line to `rewritten`, keep a request line of the context request that counters the request line, keep the context request and keep the side of the context request.

### [r62] A context request raised for no context request with neither an origin nor a job-thread is refused
If the person raises a context request for no context request without an origin and a thread, then the context requests service shall refuse the request and name the job-thread.

### [r63] A context request linked to a job-thread is kept with the job-thread
When the person links a context request to a job-thread, the context requests service shall keep the context request that has the job-thread.

### [r64] An item taken in from a context request names the context request
While a context request is `open` and every request line in the context request is `accepted`, when the person accepts the context request, the context requests service shall keep an item that refers to the context request.

### [r65] An item taken in from a context request has the context request as its origin
While a context request is `open` and every request line in the context request is `accepted`, when the person accepts the context request, the context requests service shall keep an item that has an origin that names the context request.

## Dropped
- requests#r11@0.29: retired with context-requests#r29 by b68.
- requests#r24@0.29: retired with context-requests#r29 by b68.
- requests#r45@0.29: retired with context-requests#r5 by i1662.
- requests#r31@0.29: retired with context-requests#r5 by i1662.
