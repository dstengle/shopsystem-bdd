---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/directives
kind: capability
title: Directives
narrator: a session
group: service
module: tracking
specifies: object directive, service conversation: give, promote, drop
language: codified-2
retired: [g2, r2, g6, r6, r11, r12]
unbuilt: [r15, r16, r17, r18, r19]
---

# Directives

## Purpose
The person's short-term directions: given with their quote, told to every session while live, promoted or dropped.

## Behaviour

### [r1] A directive given is kept with its quote
When a session gives a directive, the conversation service shall keep a directive whose quote cites a message.

### [r3] A live directive promoted to an item becomes promoted
When a session promotes a directive whose status is `live` to an item, the conversation service shall set the status of the directive to `promoted` and keep the directive.

### [r4] A live directive dropped with its reason becomes dropped
When a session drops a directive whose status is `live` with a reason, the conversation service shall set the status of the directive to `dropped` and keep the directive.

### [r5] A directive that is not live is not promoted
When a session promotes a directive whose status is not `live` to an item, the conversation service shall refuse the request and name the directive.

### [r7] A directive that is not live is not dropped
When a session drops a directive whose status is not `live` with a reason, the conversation service shall refuse the request and name the directive.

### [r8] A directive given at the shop folder is kept in the record context
While a session works in a shop folder and a record context records the shop folder, when the session gives a directive, the conversation service shall keep the directive in the record context.

### [r9] A layout file's shop directory holds a given directive
While a context folder holds a layout file that has a shop directory, when a session gives a directive, the conversation service shall keep a directive in the shop directory of the layout file.

### [r13] A session that starts is told every live directive and the person their number
When a session starts, the conversation service shall notify the session of the quote of every directive whose status is `live` and notify the person of the number of directives whose status is `live`.

### [r14] A directive is not promoted to an item that does not exist
If a session promotes a directive to an item that does not exist, then the conversation service shall refuse the request and name the item.

### [r15] A session that starts with more than ten live directives is told the directive review once a day at most
While the number of directives whose status is `live` is more than ten and a session replies to no conversation message and no review notice falls on today, when the session starts, the conversation service shall notify the session of the directive review, keep a review notice that falls on today and change no file.

### [r16] A session that starts is told the directive review of a live directive past the directive age limit once a day at most
While a directive is `live` and the directive outlasts the directive age limit and a session replies to no conversation message and no review notice falls on today, when the session starts, the conversation service shall notify the session of the directive and the directive review, keep a review notice that falls on today and change no file.

### [r17] A session that replies to a conversation message that asks about the directives is told the directive review, whatever was offered that day
While a session replies to a conversation message and the conversation message asks about a directive whose status is `live`, when the session starts, the conversation service shall notify the session of the directive review, keep a review notice that falls on today and change no file.

### [r18] A session that starts on a day the directive review was offered is not told it again
While a session replies to no conversation message and a review notice falls on today, when the session starts, the conversation service shall not notify the session of the directive review.

### [r19] A session that replies to a conversation message that does not ask about the directives is not told the directive review
While a session replies to a conversation message and the session replies to no conversation message that asks about a directive, when the session starts, the conversation service shall not notify the session of the directive review.

