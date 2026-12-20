---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/request-watch
kind: capability
title: Request watch
narrator: a session
group: service
module: tracking
specifies: notifications of context requests
language: codified-2
retired: []
unbuilt: []
---

# Request watch

## Purpose
What a session is told of the context requests waiting on this bounded context: at its start, while it watches, and as
it catches up.

## Behaviour

### [r1] A watch tells of an entry not held
While an entry on a context request conforms to the entry form and the context request does not hold the entry, when a session watches this bounded context, the context requests service shall notify the session of the entry, complete the request and not keep the entry.

### [r2] A watch tells of an open thread that no context request has
While a thread on the channel of this bounded context is `open` and the thread conforms to the entry form and no context request has the thread, when a session watches this bounded context, the context requests service shall notify the session of the thread and complete the request.

### [r3] A session that starts is told of a context request awaiting its upstream
While a context request originates from this bounded context and the context request does not address this bounded context and the context request is `awaiting-upstream`, when a session starts, the context requests service shall notify the session of the context request.

### [r4] A session that starts is told of a context request awaiting this bounded context's asker
While a context request addresses this bounded context and the context request does not originate from this bounded context and the context request is `awaiting-asker`, when a session starts, the context requests service shall notify the session of the context request.

### [r5] A session that starts is told nothing when no context request waits
While no context request that originates from this bounded context is `awaiting-upstream` and no context request that addresses this bounded context is `awaiting-asker`, when a session starts, the context requests service shall not notify the session of a context request.

### [r6] An unreadable entry is told once and kept
While an entry on a context request does not conform to the entry form and the context request does not hold the entry, when a session catches up, the context requests service shall notify the session of the entry, keep the entry and keep the status of the context request.
Restates: requests#r58@0.29.

### [r7] An unreadable entry held is not told again
While an entry on a context request does not conform to the entry form and the context request holds the entry, when a session catches up, the context requests service shall not notify the session of the entry.
