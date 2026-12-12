---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/directives
kind: capability
title: Directives
narrator: a session
group: service
module: tracking
specifies: object directive, service conversation: give, promote, drop
language: codified-2
retired: [g2, r2, g6, r6]
unbuilt: [r14]
---

# Directives

## Purpose
The person's short-term directions: given with their quote, told to every session while live, promoted or dropped.

## Behaviour

### [g1] A directive given is kept with its quote
- [r1] When a session gives a directive, the conversation service shall keep a directive whose quote cites a message.

### [g3] A live directive promoted to an item becomes promoted
- [r3] When a session promotes a directive whose status is `live` to an item, the conversation service shall set the
  status of the directive to `promoted` and keep the directive.

### [g4] A live directive dropped with its reason becomes dropped
- [r4] When a session drops a directive whose status is `live` with a reason, the conversation service shall set the
  status of the directive to `dropped` and keep the directive.

### [g5] A directive that is not live is not promoted
- [r5] When a session promotes a directive whose status is not `live` to an item, the conversation service shall refuse
  the request and name the directive.

### [g7] A directive that is not live is not dropped
- [r7] When a session drops a directive whose status is not `live` with a reason, the conversation service shall refuse
  the request and name the directive.

### [g8] A directive given at the shop folder is kept in the record context
- [r8] While a session works in a shop folder and a record context records the shop folder, when the session gives a directive, the conversation service shall keep the directive in the record context.

### [g9] A layout file's shop directory holds a given directive
- [r9] While a context folder holds a layout file that has a shop directory, when a session gives a directive, the conversation service shall keep a directive in the shop directory of the layout file.

### [g11] A session that starts with more than ten live directives is told the directive review
- [r11] While the number of directives whose status is `live` is more than ten, when a session starts, the conversation service shall notify the session of the directive review.

### [g12] A session that starts is told the directive review of a live directive past the directive age limit
- [r12] While a directive is `live` and the directive outlasts the directive age limit, when a session starts, the conversation service shall notify the session of the directive and the directive review.

### [g13] A session that starts is told every live directive and the person their number
- [r13] When a session starts, the conversation service shall notify the session of the quote of every directive whose status is `live` and notify the person of the number of directives whose status is `live`.

### [g14] A directive is not promoted to an item that does not exist
- [r14] If a session promotes a directive to an item that does not exist, then the conversation service shall refuse the request and name the item.

