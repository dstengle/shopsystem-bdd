---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/parsing
kind: capability
title: Parsing
narrator: the person
group: service
module: specification
specifies: service language: parse
language: codified-2
retired: [g4, r4, g48, r48]
unbuilt: [r58]
---

# Parsing

## Purpose
A line parsed in the controlled language to one meaning or refused with why, its logical form returned, and its parse kept.

## Behaviour
### [g1] A requirement in the language is parsed
- [r1] When the person parses a requirement that conforms to the language reference, the language service shall complete the request.

### [g2] The logical form of a requirement is returned
- [r2] When the person parses a requirement that conforms to the language reference with the logical form, the language service shall return one logical form of the requirement and complete the request.

### [g3] A requirement outside the language is refused
- [r3] If the person parses a requirement that does not conform to the language reference, then the language service shall refuse the request and name the requirement.

### [g5] A requirement that breaks a reading rule is refused
- [r5] If the person parses a requirement that violates a reading rule, then the language service shall refuse the request and name the reading rule.

### [g6] A construct the construct catalogue does not define is refused
- [r6] If the person parses a requirement that uses a construct that has no catalogue entry, then the language service shall refuse the request and name the construct.

### [g7] A fragment is refused with the terms that may follow
- [r7] If the person parses a fragment, then the language service shall refuse the request, name the fragment and return a term.

### [g8] The corpus's logical form of a requirement is returned
- [r8] While the corpus holds a logical form of a requirement, when the person parses the requirement with the logical form, the language service shall return the logical form.

### [g9] A kept parse is returned
- [r9] While a parse cache holds the parse of a requirement, when the person parses the requirement, the language service shall return the parse of the requirement, keep no compiled grammar and complete the request.

### [g10] A new parse is kept
- [r10] While a requirement has a parse that no parse cache holds, when the person parses the requirement, the language service shall keep a parse cache and complete the request.

### [g11] An unchanged grammar is not compiled again
- [r11] While a requirement has a parse that no parse cache holds and the compiled grammar of the requirement exists, when the person parses the requirement, the language service shall keep no compiled grammar and complete the request.

### [g12] The logical form puts an order after a collection on its members
- [r12] When the person parses a requirement that uses `order-by` with the logical form, the language service shall return a logical form that uses an order of a member of a collection.

### [g13] A requirement of a verb of two frames is read by one frame
- [r13] While a verb has two frames, when the person parses a requirement that uses a frame of the verb, the language service shall return one logical form of the requirement and complete the request.

### [g14] A request on more than one thing is outside the language
- [r14] If the person parses a requirement that has a plural object, then the language service shall refuse the request and name the requirement.

### [g15] A requirement of two meanings is refused naming its ambiguous text
- [r15] If the person parses a requirement that has more than one logical form, then the language service shall refuse the request and name the requirement and the ambiguous text of the requirement.

### [g16] A requirement read by two frames of a verb is refused naming the two frames
- [r16] If the person parses a requirement whose ambiguous text uses two frames of a verb, then the language service shall refuse the request and name every frame that the ambiguous text uses.

### [g17] A request parameter's value that is another thing's value is parsed
- [r17] When the person parses a requirement that uses `param-of`, the language service shall complete the request.

### [g18] The logical form keeps a value in use
- [r18] When the person parses a requirement that uses `param-of` with the logical form, the language service shall return a logical form that holds a value in use.

### [g19] A requirement that uses an item's term is parsed for the item
- [r19] While an item holds a term, when the person previews a requirement that uses the term for the item, the language service shall complete the request.

### [g20] The logical form of a requirement that uses an item's term is returned for the item
- [r20] While an item holds a term, when the person previews a requirement that uses the term for the item with the logical form, the language service shall return one logical form of the requirement and complete the request.

### [g22] A requirement outside the language is refused for an item
- [r22] If the person previews a requirement that does not conform to the language reference for an item, then the language service shall refuse the request and name the requirement.

### [g23] A response that makes a request with its parameters is parsed
- [r23] When the person parses a requirement that uses `response-request`, the language service shall complete the request.

### [g24] The logical form reads a response's request with its parameters
- [r24] When the person parses a requirement that uses `response-request` with the logical form, the language service shall return a logical form that uses `request-params`.

### [g25] A trigger on a reply to a request about its object is parsed
- [r25] When the person parses a requirement that uses `reply-trigger`, the language service shall complete the request.

### [g26] The logical form keeps the request a reply is on
- [r26] When the person parses a requirement that uses `reply-trigger` with the logical form, the language service shall return a logical form that holds a replied request.

### [g27] A reply trigger on a request of a plural object is refused
- [r27] While a requirement uses `reply-trigger` and the requirement has a plural object, if the person parses the requirement, then the language service shall refuse the request and name the requirement.

### [g29] A trigger on a failed request about its object is parsed
- [r29] When the person parses a requirement that uses `reply-failure`, the language service shall complete the request.

### [g28] The logical form keeps the request a failure is on
- [r28] When the person parses a requirement that uses `reply-failure` with the logical form, the language service shall return a logical form that holds a replied request.

### [g30] A requirement that uses a term that redefines the request pack is read by the term
- [r30] While a term redefines the `request` pack, when the person parses a requirement that uses the term, the language service shall return one logical form of the requirement and complete the request.

### [g31] A requirement that uses a term of the request pack is read by the pack's term beside a term that redefines it
- [r31] While a term redefines the `request` pack, when the person parses a requirement that uses a term that the pack has, the language service shall return one logical form of the requirement and complete the request.

### [g32] A requirement of a specification with an old modules folder is refused, not read
- [r32] While this specification has an old modules folder that holds a model file, if the person parses a requirement, then the language service shall refuse the request and name the old modules folder.

### [g33] A requirement whose subject is a word of no term is refused naming the word and the entry that would declare it
- [r33] If the person parses a requirement whose subject has a word that no term has, then the language service shall refuse the request and name the word and the vocabulary-entry form.

### [g34] A requirement previewed for an item whose subject is a word of no term is refused naming the word and the entry that would declare it
- [r34] If the person previews a requirement whose subject has a word that no term has for an item, then the language service shall refuse the request and name the word and the vocabulary-entry form.

### [g35] A verb's entry with no participle form takes its perfect with a doubled final consonant
- [r35] While a verb has no participle form, when the person parses a requirement that uses a perfect of the verb, the language service shall complete the request.

```given
the vocabulary file `spec/vocabulary/specification.md` holds:
  - **commit** (verb, action) → operation backlog.commit. Forms: commits. Frame: <actor> commits <item>.
the requirement `r1` holds "While a session has committed an item, when the person shapes the item, the backlog service shall complete the request."
```

### [g36] A passive of a verb whose entry has no participle form is refused naming the verb
- [r36] While a verb has no participle form, if the person parses a requirement that uses a passive form of the verb, then the language service shall refuse the request and name the verb.

```given
the vocabulary file `spec/vocabulary/specification.md` holds:
  - **stop** (verb, action) → operation batches.stop. Forms: stops. Frame: <actor> stops <batch>.
the requirement `r1` holds "If the person stops a batch that is stopped, then the batches service shall refuse the request and name the batch."
```

### [g37] The logical form reads the K of X as the earlier K of X when their relation row is one
- [r37] When the person parses a requirement that uses `of-relation-again` with the logical form, the language service shall return a logical form that holds a shared image.

### [g38] A requirement that leaves out the preposition of its verb's frame is refused naming the verb and the preposition
- [r38] While a frame of a verb has a preposition and a requirement uses the verb and the requirement omits the preposition, if the person parses the requirement, then the language service shall refuse the request and name the verb and the preposition.

### [g39] A requirement whose verb does not agree in number with its subject is refused naming the verb, a relation's has and holds among them
- [r39] While a requirement uses a verb and the verb does not agree with the subject of the requirement, if the person parses the requirement, then the language service shall refuse the request and name the verb.

```given
the requirement `r1` holds "While batches holds an item, when the person shapes the item, the backlog service shall complete the request."
```

### [g40] A reply trigger that says what the reply returned or refused with is parsed
- [r40] When the person parses a requirement that uses `reply-result`, the language service shall complete the request.

### [g41] The logical form keeps what a reply returned as a reply result of the replied request
- [r41] When the person parses a requirement that uses `reply-result` with the logical form, the language service shall return a logical form that holds a reply result.

### [g42] A reply result of a kind that no outcome of the operation yields is refused naming the reply result
- [r42] While a requirement has a reply result and the requirement uses `reply-result` and an operation and no operation outcome of the operation yields the reply result, if the person parses the requirement, then the language service shall refuse the request and name the reply result.

### [g43] A response that requests an operation of every thing with its parameters is parsed
- [r43] When the person parses a requirement that uses `fan-out-request`, the language service shall complete the request.

### [g44] The logical form reads a request of every thing as one fan-out of requests
- [r44] When the person parses a requirement that uses `fan-out-request` with the logical form, the language service shall return a logical form that holds a fan-out.

### [g45] A response that requests an operation of a count of things is refused
- [r45] While a requirement uses `response-request` and `count` and the requirement has a plural object, if the person parses the requirement, then the language service shall refuse the request and name the requirement.

### [g46] A trigger on a refusal of a request with its reason is parsed
- [r46] When the person parses a requirement that uses `reply-reason`, the language service shall complete the request.

### [g47] The logical form keeps the reason a refusal is on
- [r47] When the person parses a requirement that uses `reply-reason` with the logical form, the language service shall return a logical form that holds a replied reason.

### [g49] A response that requests an operation without parameters is parsed
- [r49] While a requirement uses `response-request` and the response of the requirement has no parameter, when the person parses the requirement, the language service shall complete the request.

### [g50] The logical form reads a response without parameters that names an operation as a request of the operation
- [r50] While a requirement uses `response-request` and the response of the requirement has no parameter, when the person parses the requirement with the logical form, the language service shall return a logical form that holds a response request.

### [g51] A reply trigger on a reason no outcome of its replied operation has is refused
- [r51] While a requirement uses `reply-reason` and the requirement has a replied reason that no operation outcome of the replied operation of the requirement has, if the person parses the requirement, then the language service shall refuse the request and name the replied reason.

### [g52] A noun picked out by two whose clauses joined by and is parsed
- [r52] When the person parses a requirement that uses `rc-whose-and`, the language service shall complete the request.

### [g53] The logical form keeps both whose clauses of a fan-out as its restrictions
- [r53] When the person parses a requirement that uses `rc-whose-and` with the logical form, the language service shall return a logical form that holds a fan-out that holds two restrictions.

### [g54] A trigger that names one option twice in its list of options is refused naming the option
- [r54] While a requirement uses `codes-list` and the trigger of the requirement repeats an option, if the person parses the requirement, then the language service shall refuse the request and name the option.

### [g55] A comparison of a term with no value order is refused naming the term in a noun phrase whose article agrees with its word
- [r55] If the person parses a requirement that uses `value-compare` and a term that has no value order, then the language service shall refuse the request and name the term and a noun phrase whose indefinite article agrees with the word of the noun phrase.

```given
the requirement `r1` holds "While the status of an item is after the status of another item, when the person shows the roadmap, the epics service shall return every epic."
```

### [g56] A comparison of a value with a code that is no value of the term is refused naming the code in a noun phrase whose article agrees with its word
- [r56] If the person parses a requirement that uses `ordered` and a code that the value order of a term does not hold, then the language service shall refuse the request and name the code and a noun phrase whose indefinite article agrees with the word of the noun phrase.

```given
the requirement `r1` holds "While the priority of an item is after `urgent`, when the person shows the roadmap, the epics service shall return every epic."
```

### [g57] A noun value in the short form is refused naming a full form that keeps the determiner of the line
- [r57] If the person parses a requirement that uses `adjective-value`, a noun phrase and a term whose part of speech is `noun`, then the language service shall refuse the request and name a noun phrase that has the determiner of the noun phrase.

```given
the requirement `r1` holds "While no design-decision is `check`, when the person shows the roadmap, the epics service shall return every epic."
```

### [g58] A noun reached through a relation its kind inherits is parsed
- [r58] While a model object inherits a relation, when the person parses a requirement that uses `of-relation`, the model object and the relation, the language service shall return one logical form of the requirement and complete the request.

```given
the domain model `spec/modules/specification.md` holds:
  object conversation
  object transaction kind of conversation
  object mailbox
    relations: holds → conversation (many)
the vocabulary file `spec/vocabulary/specification.md` holds:
  - **conversation** (noun) → object conversation. A thread of messages.
  - **transaction** (noun) → object transaction. A conversation that moves a thing between two parties.
  - **mailbox** (noun) → object mailbox. Where conversations are kept.
the requirement `r1` holds "When the person shapes an item, the backlog service shall keep a transaction in a mailbox and complete the request."
```

