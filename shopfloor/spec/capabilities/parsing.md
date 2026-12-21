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
unbuilt: [r59]
---

# Parsing

## Purpose
A line parsed in the controlled language to one meaning or refused with why, its logical form returned, and its parse kept.

## Behaviour
### [r1] A requirement in the language is parsed
When the person parses a requirement that conforms to the language reference, the language service shall complete the request.

### [r2] The logical form of a requirement is returned
When the person parses a requirement that conforms to the language reference with the logical form, the language service shall return one logical form of the requirement and complete the request.

### [r3] A requirement outside the language is refused
If the person parses a requirement that does not conform to the language reference, then the language service shall refuse the request and name the requirement.

### [r5] A requirement that breaks a reading rule is refused
If the person parses a requirement that violates a reading rule, then the language service shall refuse the request and name the reading rule.

### [r6] A construct the construct catalogue does not define is refused
If the person parses a requirement that uses a construct that has no catalogue entry, then the language service shall refuse the request and name the construct.

### [r7] A fragment is refused with the terms that may follow
If the person parses a fragment, then the language service shall refuse the request, name the fragment and return a term.

### [r8] The corpus's logical form of a requirement is returned
While the corpus holds a logical form of a requirement, when the person parses the requirement with the logical form, the language service shall return the logical form.

### [r9] A kept parse is returned
While a parse cache holds the parse of a requirement, when the person parses the requirement, the language service shall return the parse of the requirement, keep no compiled grammar and complete the request.

### [r10] A new parse is kept
While a requirement has a parse that no parse cache holds, when the person parses the requirement, the language service shall keep a parse cache and complete the request.

### [r11] An unchanged grammar is not compiled again
While a requirement has a parse that no parse cache holds and the compiled grammar of the requirement exists, when the person parses the requirement, the language service shall keep no compiled grammar and complete the request.

### [r12] The logical form puts an order after a collection on its members
When the person parses a requirement that uses `order-by` with the logical form, the language service shall return a logical form that uses an order of a member of a collection.

### [r13] A requirement of a verb of two frames is read by one frame
While a verb has two frames, when the person parses a requirement that uses a frame of the verb, the language service shall return one logical form of the requirement and complete the request.

### [r14] A request on more than one thing is outside the language
If the person parses a requirement that has a plural object, then the language service shall refuse the request and name the requirement.

### [r15] A requirement of two meanings is refused naming its ambiguous text
If the person parses a requirement that has more than one logical form, then the language service shall refuse the request and name the requirement and the ambiguous text of the requirement.

### [r16] A requirement read by two frames of a verb is refused naming the two frames
If the person parses a requirement whose ambiguous text uses two frames of a verb, then the language service shall refuse the request and name every frame that the ambiguous text uses.

### [r17] A request parameter's value that is another thing's value is parsed
When the person parses a requirement that uses `param-of`, the language service shall complete the request.

### [r18] The logical form keeps a value in use
When the person parses a requirement that uses `param-of` with the logical form, the language service shall return a logical form that holds a value in use.

### [r19] A requirement that uses an item's term is parsed for the item
While an item holds a term, when the person previews a requirement that uses the term for the item, the language service shall complete the request.

### [r20] The logical form of a requirement that uses an item's term is returned for the item
While an item holds a term, when the person previews a requirement that uses the term for the item with the logical form, the language service shall return one logical form of the requirement and complete the request.

### [r22] A requirement outside the language is refused for an item
If the person previews a requirement that does not conform to the language reference for an item, then the language service shall refuse the request and name the requirement.

### [r23] A response that makes a request with its parameters is parsed
When the person parses a requirement that uses `response-request`, the language service shall complete the request.

### [r24] The logical form reads a response's request with its parameters
When the person parses a requirement that uses `response-request` with the logical form, the language service shall return a logical form that uses `request-params`.

### [r25] A trigger on a reply to a request about its object is parsed
When the person parses a requirement that uses `reply-trigger`, the language service shall complete the request.

### [r26] The logical form keeps the request a reply is on
When the person parses a requirement that uses `reply-trigger` with the logical form, the language service shall return a logical form that holds a replied request.

### [r27] A reply trigger on a request of a plural object is refused
While a requirement uses `reply-trigger` and the requirement has a plural object, if the person parses the requirement, then the language service shall refuse the request and name the requirement.

### [r29] A trigger on a failed request about its object is parsed
When the person parses a requirement that uses `reply-failure`, the language service shall complete the request.

### [r28] The logical form keeps the request a failure is on
When the person parses a requirement that uses `reply-failure` with the logical form, the language service shall return a logical form that holds a replied request.

### [r30] A requirement that uses a term that redefines the request pack is read by the term
While a term redefines the `request` pack, when the person parses a requirement that uses the term, the language service shall return one logical form of the requirement and complete the request.

### [r31] A requirement that uses a term of the request pack is read by the pack's term beside a term that redefines it
While a term redefines the `request` pack, when the person parses a requirement that uses a term that the pack has, the language service shall return one logical form of the requirement and complete the request.

### [r32] A requirement of a specification with an old modules folder is refused, not read
While this specification has an old modules folder that holds a model file, if the person parses a requirement, then the language service shall refuse the request and name the old modules folder.

### [r33] A requirement whose subject is a word of no term is refused naming the word and the entry that would declare it
If the person parses a requirement whose subject has a word that no term has, then the language service shall refuse the request and name the word and the vocabulary-entry form.

### [r34] A requirement previewed for an item whose subject is a word of no term is refused naming the word and the entry that would declare it
If the person previews a requirement whose subject has a word that no term has for an item, then the language service shall refuse the request and name the word and the vocabulary-entry form.

### [r35] A verb's entry with no participle form takes its perfect with a doubled final consonant
While a verb has no participle form, when the person parses a requirement that uses a perfect of the verb, the language service shall complete the request.

```given
the vocabulary file `spec/vocabulary/specification.md` holds:
  - **commit** (verb, action) → operation backlog.commit. Forms: commits. Frame: <actor> commits <item>.
the requirement `r1` holds "While a session has committed an item, when the person shapes the item, the backlog service shall complete the request."
```

### [r36] A passive of a verb whose entry has no participle form is refused naming the verb
While a verb has no participle form, if the person parses a requirement that uses a passive form of the verb, then the language service shall refuse the request and name the verb.

```given
the vocabulary file `spec/vocabulary/specification.md` holds:
  - **stop** (verb, action) → operation batches.stop. Forms: stops. Frame: <actor> stops <batch>.
the requirement `r1` holds "If the person stops a batch that is stopped, then the batches service shall refuse the request and name the batch."
```

### [r37] The logical form reads the K of X as the earlier K of X when their relation row is one
When the person parses a requirement that uses `of-relation-again` with the logical form, the language service shall return a logical form that holds a shared image.

### [r38] A requirement that leaves out the preposition of its verb's frame is refused naming the verb and the preposition
While a frame of a verb has a preposition and a requirement uses the verb and the requirement omits the preposition, if the person parses the requirement, then the language service shall refuse the request and name the verb and the preposition.

### [r39] A requirement whose verb does not agree in number with its subject is refused naming the verb, a relation's has and holds among them
While a requirement uses a verb and the verb does not agree with the subject of the requirement, if the person parses the requirement, then the language service shall refuse the request and name the verb.

```given
the requirement `r1` holds "While batches holds an item, when the person shapes the item, the backlog service shall complete the request."
```

### [r40] A reply trigger that says what the reply returned or refused with is parsed
When the person parses a requirement that uses `reply-result`, the language service shall complete the request.

### [r41] The logical form keeps what a reply returned as a reply result of the replied request
When the person parses a requirement that uses `reply-result` with the logical form, the language service shall return a logical form that holds a reply result.

### [r42] A reply result of a kind that no outcome of the operation yields is refused naming the reply result
While a requirement has a reply result and the requirement uses `reply-result` and an operation and no operation outcome of the operation yields the reply result, if the person parses the requirement, then the language service shall refuse the request and name the reply result.

### [r43] A response that requests an operation of every thing with its parameters is parsed
When the person parses a requirement that uses `fan-out-request`, the language service shall complete the request.

### [r44] The logical form reads a request of every thing as one fan-out of requests
When the person parses a requirement that uses `fan-out-request` with the logical form, the language service shall return a logical form that holds a fan-out.

### [r45] A response that requests an operation of a count of things is refused
While a requirement uses `response-request` and `count` and the requirement has a plural object, if the person parses the requirement, then the language service shall refuse the request and name the requirement.

### [r46] A trigger on a refusal of a request with its reason is parsed
When the person parses a requirement that uses `reply-reason`, the language service shall complete the request.

### [r47] The logical form keeps the reason a refusal is on
When the person parses a requirement that uses `reply-reason` with the logical form, the language service shall return a logical form that holds a replied reason.

### [r49] A response that requests an operation without parameters is parsed
While a requirement uses `response-request` and the response of the requirement has no parameter, when the person parses the requirement, the language service shall complete the request.

### [r50] The logical form reads a response without parameters that names an operation as a request of the operation
While a requirement uses `response-request` and the response of the requirement has no parameter, when the person parses the requirement with the logical form, the language service shall return a logical form that holds a response request.

### [r51] A reply trigger on a reason no outcome of its replied operation has is refused
While a requirement uses `reply-reason` and the requirement has a replied reason that no operation outcome of the replied operation of the requirement has, if the person parses the requirement, then the language service shall refuse the request and name the replied reason.

### [r52] A noun picked out by two whose clauses joined by and is parsed
When the person parses a requirement that uses `rc-whose-and`, the language service shall complete the request.

### [r53] The logical form keeps both whose clauses of a fan-out as its restrictions
When the person parses a requirement that uses `rc-whose-and` with the logical form, the language service shall return a logical form that holds a fan-out that holds two restrictions.

### [r54] A trigger that names one option twice in its list of options is refused naming the option
While a requirement uses `codes-list` and the trigger of the requirement repeats an option, if the person parses the requirement, then the language service shall refuse the request and name the option.

### [r55] A comparison of a term with no value order is refused naming the term in a noun phrase whose article agrees with its word
If the person parses a requirement that uses `value-compare` and a term that has no value order, then the language service shall refuse the request and name the term and a noun phrase whose indefinite article agrees with the word of the noun phrase.

```given
the requirement `r1` holds "While the status of an item is after the status of another item, when the person shows the roadmap, the epics service shall return every epic."
```

### [r56] A comparison of a value with a code that is no value of the term is refused naming the code in a noun phrase whose article agrees with its word
If the person parses a requirement that uses `ordered` and a code that the value order of a term does not hold, then the language service shall refuse the request and name the code and a noun phrase whose indefinite article agrees with the word of the noun phrase.

```given
the requirement `r1` holds "While the priority of an item is after `urgent`, when the person shows the roadmap, the epics service shall return every epic."
```

### [r57] A noun value in the short form is refused naming a full form that keeps the determiner of the line
If the person parses a requirement that uses `adjective-value`, a noun phrase and a term whose part of speech is `noun`, then the language service shall refuse the request and name a noun phrase that has the determiner of the noun phrase.

```given
the requirement `r1` holds "While no design-decision is `check`, when the person shows the roadmap, the epics service shall return every epic."
```

### [r58] A noun reached through a relation its kind inherits is parsed
While a model object inherits a relation, when the person parses a requirement that uses `of-relation`, the model object and the relation, the language service shall return one logical form of the requirement and complete the request.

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

### [r62] A requirement that uses a term of an undelivered item its item depends on is parsed for its item
While a prerequisite is not `delivered` and the prerequisite holds a term and an item has a dependency on the prerequisite, when the person previews a requirement that uses the term for the item, the language service shall complete the request.

### [r60] The logical form of a requirement that uses a term of an undelivered item its item depends on is returned for its item
While a prerequisite is not `delivered` and the prerequisite holds a term and an item has a dependency on the prerequisite, when the person previews a requirement that uses the term for the item with the logical form, the language service shall return one logical form of the requirement and complete the request.

### [r61] The items an item depends on are laid in the order of their dependencies when a requirement is previewed for it
While an item is not `delivered` and the item holds a term and a dependency on the item exists and a prerequisite has the dependency and the prerequisite is not `delivered` and the prerequisite holds a requirement that uses the term and another item has a dependency on the prerequisite, when the person previews a requirement that uses the term for the item, the language service shall complete the request.

### [r59] The logical form of a requirement that says only one K keeps the count of exactly 1 beside the only
When the person parses a requirement that uses `only` and `one` with the logical form, the language service shall return a logical form that uses `only` and return a count in the logical form.

```given
the requirement `r1` holds "While an item holds an operation table of an operation, when the person exposes another operation table of the operation in the item, the drafting service shall keep only one operation table of the operation in the item."
```

