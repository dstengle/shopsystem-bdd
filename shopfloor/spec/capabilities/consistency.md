---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/consistency
kind: capability
title: Consistency
narrator: the person
group: service
module: specification
specifies: service specification: examine; service language: explain
language: codified-2
retired: [g5, r5, g51, r51]
unbuilt: [r70, r71]
---

# Consistency

## Purpose
The requirements examined together: contradictions, what a line adds over the others, and what a requirement also means.

## Behaviour

### [r1] `model explain` prints a requirement
When the person explains a requirement, the language service shall return the requirement and complete the request.

### [r2] A pair that cannot be unified leaves the clash of two other requirements
While two requirements of a capability use a code that the specification service does not unify and a requirement of the capability obliges an act that another requirement of the capability forbids, when the person examines this specification, the specification service shall return a requirement and return `L1`.

### [r3] `model logic` finds no clash between only and a change of that kind
While a requirement of a capability uses `only` and the requirement allows an act that another requirement of the capability obliges, when the person examines this specification, the specification service shall complete the request.

### [r4] `model logic` finds the clash of every and a forbidden print
While a requirement of a capability uses `every` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.

### [r6] `model logic` pairs a universal condition with the lines it bears on
While a universal condition forbids an act that a requirement of a capability obliges, when the person examines this specification, the specification service shall return the universal condition.

### [r7] `model logic` reports a requirement that other requirements entail
While a requirement has a consequence and the requirement adds no consequence, when the person examines this specification, the specification service shall return `L8`.

### [r8] `model logic` finds two counts that cannot both hold
While a capability holds a count that contradicts a count, when the person examines this specification, the specification service shall return `L1`.

### [r9] `model logic` finds a line that forbids what another permits
While a requirement of a capability forbids an act that another requirement of the capability permits, when the person examines this specification, the specification service shall return `L7`.

### [r10] `model logic` checks a capability in the new language
While the language of a capability is `codified-2`, when the person examines this specification, the specification service shall complete the request.

### [r11] `model explain` prints what a refusal entails and where it comes from
When the person explains a requirement that uses a refusal, the language service shall return a universal condition and a term.

### [r12] `model explain` prints the If requirement that takes precedence
When the person explains a requirement that a requirement overrides, the language service shall return a requirement that uses a refusal.

### [r13] `model explain` refuses an id that no capability holds
If the person explains a requirement id that no capability holds, then the language service shall refuse the request and name the requirement id.

### [r14] `model logic` translates every requirement that conforms to the language reference
While a requirement of a capability conforms to the language reference, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.

### [r15] `model logic` translates only over a relation in a response
While a requirement of a capability uses `only` and the requirement uses `holds-relation`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.

### [r16] `model logic` translates a count over a relation in a response
While a requirement of a capability uses `count` and the requirement uses `holds-relation`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.

### [r17] `model logic` names a requirement it has no translation of
While a requirement of a capability has no translation, when the person examines this specification with the capability, the specification service shall return the requirement and not return `no findings`.

### [r18] `model logic` reads `holds-exactly` as every and only
While a requirement of a capability uses `holds-exactly` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.

### [r19] `model logic` reads `is-in` as `holds-relation`
While a requirement uses `is-in` and the requirement obliges an act and another requirement that forbids the act uses `holds-relation`, when the person examines this specification, the specification service shall return `L1`.

### [r20] `model logic` finds the clash of two lines under one comparison
While a requirement of a capability uses `value-compare` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.

### [r21] `model logic` finds no clash between two lines whose comparisons contradict
While a requirement of a capability obliges an act that another requirement of the capability forbids and a comparison of the precondition of the requirement contradicts a comparison, when the person examines this specification, the specification service shall complete the request.

### [r22] `model logic` finds two contradicting orders
While a capability holds an order that contradicts an order, when the person examines this specification, the specification service shall return `L1`.

### [r23] `model logic` finds the clash of two lines under a comparison of two senses of one term
While a sense of a term has a value order and another sense of the term has the value order and a requirement of a capability uses the term and `value-compare` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.

### [r24] `model logic` reads `holds-exactly` whose restriction is a relative clause
While a requirement of a capability uses `holds-exactly` and `rc-object` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.

### [r25] `model logic` reads `nothing` on a response's object
While a requirement of a capability uses `nothing` and `rc-subject` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.

### [r26] `model logic` translates every over a negated value in a precondition
While the precondition of a requirement of a capability uses `every` and `not-condition`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.

### [r27] `model logic` finds no clash between an object that holds nothing and a forbidden object that holds a thing
While a requirement uses `nothing` and `rc-subject` and the requirement obliges an act and another requirement that forbids the act uses `holds-relation`, when the person examines this specification, the specification service shall complete the request.

### [r28] `model logic` finds no clash between an object that holds no thing of a kind and a forbidden object that holds one
While a requirement uses `no-noun` and `holds-relation` and the requirement obliges an act and another requirement that forbids the act uses `holds-relation`, when the person examines this specification, the specification service shall complete the request.

### [r29] `model logic` finds the clash of two objects that hold a thing
While a requirement uses `holds-relation` and `rc-subject` and the requirement obliges an act and another requirement that forbids the act uses `holds-relation`, when the person examines this specification, the specification service shall return `L1`.

### [r30] `model logic` reads `holds-exactly` whose restriction reaches a second thing
While a requirement of a capability uses `holds-exactly` and `of-relation` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.

### [r31] `model logic` finds the clash of a forbidden object whose value is not one code with an obliged object of another value
While a requirement uses `not-relative` and a code and the requirement forbids an act and another requirement obliges the act and the requirement uses `rc-whose` and the requirement does not use the code, when the person examines this specification, the specification service shall return `L1`.

### [r32] `model logic` finds no clash of a forbidden object whose value is not one code with an obliged object of that value
While a requirement uses `not-relative` and a code and the requirement forbids an act and another requirement obliges the act and the requirement uses `rc-whose` and the code, when the person examines this specification, the specification service shall complete the request.

### [r33] holds-exactly in a precondition
While the precondition of a requirement of a capability uses `holds-exactly` and `rc-subject`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.

### [r34] `spec logic` reads a value in use and a code of the same value as one request
While a requirement uses `param-of` and the requirement obliges an act and another requirement that forbids the act has the trigger of the requirement, when the person examines this specification, the specification service shall return `L1`.

### [r35] Lines on two terms of one element clash as lines on one thing
While a term means an element and a requirement that uses the term obliges an act and another term means the element and another requirement that uses the term forbids the act, when the person examines this specification, the specification service shall return `L1`.

### [r36] spec logic translates a response that makes a request
While a requirement of a capability uses `response-request`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.

### [r37] spec logic follows a response's request to the line that governs its operation
While a requirement has a trigger and the requirement uses `response-request` and an operation and another requirement that governs the operation has a consequence and a requirement that has the consequence has the trigger, when the person examines this specification, the specification service shall return `L8` and return every requirement that governs the operation.

### [r38] spec logic follows the consequence of a governing line to the line triggered on it
While a requirement governs an operation and the requirement has a consequence and a requirement whose trigger uses the consequence has a consequence and a requirement that uses `response-request` and the operation has a trigger and a requirement that has the consequence has the trigger, when the person examines this specification, the specification service shall return `L8`.

### [r39] spec logic reads a response's request with its parameters
While a requirement has a trigger and the requirement obliges an act and the requirement uses `response-request` and a code and another requirement that has the trigger forbids the act and the requirement does not use the code, when the person examines this specification, the specification service shall complete the request.

### [r40] spec logic finds the clash of a response's request with its parameters and a forbidden request of the operation with none
While a requirement has a trigger and the requirement obliges an act and the requirement uses `response-request` and a code and another requirement that has the trigger forbids the act and the requirement uses no code, when the person examines this specification, the specification service shall return `L1`.

### [r41] spec logic finds the clash of a counted request of an operation and a forbidden request of it
While a requirement has a trigger and the requirement obliges an act and the requirement uses `count` and an operation and another requirement that has the trigger forbids the act, when the person examines this specification, the specification service shall return `L1`.

### [r42] spec logic finds the clash of only over requests of an operation and an obliged request of it outside the restriction
While a requirement has a trigger and the requirement obliges an act and another requirement that has the trigger does not allow the act and the requirement uses `only` and an operation, when the person examines this specification, the specification service shall return `L1`.

### [r43] spec logic follows a response's request to no line of a different requester
While a requirement that has a requester uses `response-request` and an operation and another requirement that has a different requester governs the operation, when the person examines this specification, the specification service shall return `no findings`.

### [r44] A requirement whose trigger is a reply is translated
While a requirement of a capability uses `reply-trigger`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.

### [r45] spec explain prints what a line on the trigger forces of a request with an oblique role and a parameter
While a requirement has a trigger and the requirement has a consequence and another requirement that has the trigger uses `response-request` and `oblique-role`, when the person explains the requirement, the language service shall return the requirement and the consequence.

### [r46] spec explain says a request's recipient with the preposition of the frame its line uses when the verb has frames of different prepositions
While a requirement has a trigger and the requirement has a consequence and another requirement that has the trigger uses `response-request` and `oblique-role` and a term has a frame that has a preposition and the term has another frame that has another preposition, when the person explains the requirement, the language service shall return the requirement and the consequence.

### [r47] spec explain says a request's recipient with the preposition its verb's frames share when no frame fits the kinds of the request
While a requirement has a trigger and the requirement has a consequence and another requirement that has the trigger uses `response-request` and `oblique-role` and a term has a frame that has a preposition and the term has another frame that has the preposition, when the person explains the requirement, the language service shall return the requirement and the consequence.

### [r48] spec logic reads a relation of cardinality many as relating a thing to any number of things
While the cardinality of a relation is `many` and a requirement that uses the relation and a code obliges an act and another requirement that uses the relation and another code forbids the act, when the person examines this specification, the specification service shall return `L1`.

### [r49] spec logic reads a relation of cardinality one as relating a thing to one thing
While the cardinality of a relation is `one` and a requirement that uses the relation and a code obliges an act and another requirement that uses the relation and another code forbids the act, when the person examines this specification, the specification service shall complete the request.

### [r50] spec logic finds no clash between two lines whose While counts contradict, as at most one and at least three
While a requirement of a capability obliges an act and a count in the precondition of the requirement contradicts a count in the precondition of another requirement of the capability and the requirement forbids the act, when the person examines this specification, the specification service shall complete the request.

### [r52] `model logic` translates every over a comparison of two things' values in a precondition
While the precondition of a requirement of a capability uses `every` and `value-compare`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.

### [r53] spec logic finds the clash of a count of fewer than one and an obliged act on the same trigger
While a requirement has a trigger and the requirement obliges an act and another requirement that has the trigger has a zero count, when the person examines this specification, the specification service shall return `L1`.

### [r54] spec logic finds a line that forbids what a may line with a count of at most a number permits
While a requirement permits an act and the requirement uses `count` and the requirement has no zero count and another requirement forbids the act, when the person examines this specification, the specification service shall return `L7`.

### [r55] spec logic reads one K as exactly one
While a requirement of a capability uses `one` and the capability holds a count that contradicts a count, when the person examines this specification, the specification service shall return `L1`.

### [r56] spec logic finds two lines on one refusal reason that clash
While a requirement that uses `reply-reason` has a trigger and the requirement obliges an act and another requirement that has the trigger forbids the act, when the person examines this specification, the specification service shall return `L1`.

### [r57] spec logic finds no clash between lines on different refusal reasons
While a requirement that uses `reply-reason` has a replied reason and the requirement obliges an act and another requirement that has a different replied reason forbids the act, when the person examines this specification, the specification service shall return `no findings`.

### [r58] spec logic finds two lines on one trigger whose responses cannot both happen
While a requirement of a capability precludes another requirement of the capability, when the person examines this specification, the specification service shall return `L1` and return the requirement and every requirement that precludes the requirement.

### [r59] spec logic names each pair where an If line takes precedence and completes the request
While a requirement of a capability overrides another requirement of the capability, when the person examines this specification, the specification service shall return the requirement and every requirement that overrides the requirement and complete the request.

### [r60] model logic translates a fan-out whose things two whose clauses pick out
While a requirement of a capability uses `fan-out-request` and `rc-whose-and`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.

### [r61] spec logic translates a requirement that says what always or never holds
While a requirement of a capability uses `always-never`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.

### [r62] spec logic translates a universal condition that says what always or never holds
While a universal condition uses `always-never`, when the person examines this specification, the specification service shall return a translation of the universal condition.

### [r63] spec logic finds no clash between two lines that apply together only where an invariant is broken
While a requirement has a trigger and the requirement has a joint precondition and the requirement obliges an act and another requirement that has the trigger forbids the act and the requirement has the joint precondition and an invariant rules out the joint precondition, when the person examines this specification, the specification service shall complete the request.

### [r64] spec logic finds the clash of two lines that apply together in a state every invariant allows
While this specification holds an invariant and a requirement has a trigger and the requirement has a joint precondition and the requirement obliges an act and another requirement that has the trigger forbids the act and the requirement has the joint precondition and no invariant rules out the joint precondition, when the person examines this specification, the specification service shall return `L1`.

### [r65] spec logic finds the clash of two lines about a state that breaks an invariant
While an invariant rules out the precondition of a requirement and the requirement has a trigger and the requirement has a joint precondition and the requirement obliges an act and another requirement that has the trigger forbids the act and the requirement has the joint precondition and no invariant rules out the joint precondition, when the person examines this specification, the specification service shall return `L1`.

### [r66] spec logic names two invariants that cannot both hold
While an invariant contradicts another invariant, when the person examines this specification, the specification service shall return `L1` and return the invariant and every invariant that contradicts the invariant.

### [r67] spec logic finds the clash of two responses of one line
While a requirement of a capability uses `every` and `and-response` and the requirement obliges an act and the requirement forbids the act, when the person examines this specification, the specification service shall return `L1` and return the requirement.

### [r68] spec logic names holds-exactly for a line that says one restriction twice
While a requirement of a capability repeats a restriction, when the person examines this specification, the specification service shall return `L2`, the requirement and a finding that uses `holds-exactly` and complete the request.

### [r69] spec logic reads holds-exactly whose things have a relative clause and a whose clause
While a requirement of a capability uses `holds-exactly`, `rc-object` and `rc-whose`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.

### [r70] spec logic warns of a requirement that relates a thing to itself, with the words
While a requirement of a capability has a self-relation, when the person examines this specification, the specification service shall return the requirement and every self-relation of the requirement and complete the request.

### [r71] spec logic warns of a requirement that compares a value with itself, with the words
While a requirement of a capability has a self-comparison, when the person examines this specification, the specification service shall return the requirement and every self-comparison of the requirement and complete the request.

