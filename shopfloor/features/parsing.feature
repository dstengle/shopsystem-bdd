# generated from spec/capabilities/parsing.md by features generate; do not edit
Feature: Parsing
  Narrator: the person

  @r1
  Scenario: A requirement in the language is parsed
    Given a requirement r1
    And the requirement r1 conforms to the language reference
    When the person parses the requirement r1
    Then the language service completes this request

  @r2
  Scenario: The logical form of a requirement is returned
    Given a requirement r1
    And the requirement r1 conforms to the language reference
    And a logical form l1
    And the requirement r1 has the logical form l1
    And a logical form l2
    And the requirement r1 has the logical form l2
    When the person parses the requirement r1 with the logical form
    Then the language service returns one logical form of the requirement r1
    And the language service completes this request

  @r3
  Scenario: A requirement outside the language is refused
    Given a requirement r1
    And the requirement r1 does not conform to the language reference
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the requirement r1

  @r5
  Scenario: A requirement that breaks a reading rule is refused
    Given a requirement r1
    And a reading rule r2
    And the requirement r1 violates the reading rule r2
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the reading rule r2

  @r6
  Scenario: A construct the construct catalogue does not define is refused
    Given a construct c1
    And the construct c1 has no catalogue entry
    And a requirement r1
    And the requirement r1 uses the construct c1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the construct c1

  @r7
  Scenario: A fragment is refused with the terms that may follow
    Given a fragment f1
    When the person parses the fragment f1
    Then the language service refuses this request
    And the language service names the fragment f1
    And the language service returns the term t1

  @r8
  Scenario: The corpus's logical form of a requirement is returned
    Given a logical form l1
    And a requirement r1
    And the requirement r1 has the logical form l1
    And this corpus holds the logical form l1
    When the person parses the requirement r1 with the logical form
    Then the language service returns the logical form l1

  @r9
  Scenario: A kept parse is returned
    Given a parse p2
    And a requirement r1
    And the requirement r1 has the parse p2
    And a parse cache p1
    And the parse cache p1 holds the parse p2
    When the person parses the requirement r1
    Then the language service returns the parse p2
    And the language service does not keep a compiled grammar
    And the language service completes this request

  @r10
  Scenario: A new parse is kept
    Given a parse p1
    And no parse cache holds the parse p1
    And a requirement r1
    And the requirement r1 has the parse p1
    When the person parses the requirement r1
    Then the language service keeps the parse cache p2
    And the language service completes this request

  @r11
  Scenario: An unchanged grammar is not compiled again
    Given a parse p1
    And no parse cache holds the parse p1
    And a requirement r1
    And the requirement r1 has the parse p1
    And a compiled grammar c1
    And the requirement r1 has the compiled grammar c1
    And the compiled grammar c1 exists
    When the person parses the requirement r1
    Then the language service does not keep a compiled grammar
    And the language service completes this request

  @r12
  Scenario: The logical form puts an order after a collection on its members
    Given a requirement r1
    And the requirement r1 uses `order-by`
    When the person parses the requirement r1 with the logical form
    Then the collection c1 has the member m1
    And the member m1 has the order o1
    And the language service returns the logical form l1
    And the logical form l1 uses the order o1

  @r13
  Scenario: A requirement of a verb of two frames is read by one frame
    Given a frame f1
    And a verb v1
    And the verb v1 has the frame f1
    And a frame f2
    And the verb v1 has the frame f2
    And a frame f3
    And the verb v1 has the frame f3
    And a requirement r1
    And the requirement r1 uses the frame f3
    And a logical form l1
    And the requirement r1 has the logical form l1
    And a logical form l2
    And the requirement r1 has the logical form l2
    When the person parses the requirement r1
    Then the language service returns one logical form of the requirement r1
    And the language service completes this request

  @r14
  Scenario: A request on more than one thing is outside the language
    Given a plural object p1
    And a requirement r1
    And the requirement r1 has the plural object p1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the requirement r1

  @r15
  Scenario: A requirement of two meanings is refused naming its ambiguous text
    Given a logical form l1
    And a requirement r1
    And the requirement r1 has the logical form l1
    And a logical form l2
    And the requirement r1 has the logical form l2
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the requirement r1
    And the language service names the ambiguous text a1
    And the requirement r1 has the ambiguous text a1

  @r16
  Scenario: A requirement read by two frames of a verb is refused naming the two frames
    Given an ambiguous text a1
    And a requirement r1
    And the requirement r1 has the ambiguous text a1
    And a frame f1
    And a verb v1
    And the verb v1 has the frame f1
    And the ambiguous text a1 uses the frame f1
    And a frame f2
    And the verb v1 has the frame f2
    And the ambiguous text a1 uses the frame f2
    And a frame f3
    And the ambiguous text a1 uses the frame f3
    And a frame f4
    And the ambiguous text a1 uses the frame f4
    And a frame f5
    And the ambiguous text a1 does not use the frame f5
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the frame f3
    And the language service names the frame f4
    And the language service does not name the frame f5

  @r17
  Scenario: A request parameter's value that is another thing's value is parsed
    Given a requirement r1
    And the requirement r1 uses `param-of`
    When the person parses the requirement r1
    Then the language service completes this request

  @r18
  Scenario: The logical form keeps a value in use
    Given a requirement r1
    And the requirement r1 uses `param-of`
    And a value in use v1
    And a logical form l1
    When the person parses the requirement r1 with the logical form
    Then the language service returns the logical form l1
    And the logical form l1 holds the value in use v1

  @r19
  Scenario: A requirement that uses an item's term is parsed for the item
    Given a term t1
    And an item i1
    And the item i1 holds the term t1
    And a requirement r1
    And the requirement r1 uses the term t1
    When the person previews the requirement r1 for the item i1
    Then the language service completes this request

  @r20
  Scenario: The logical form of a requirement that uses an item's term is returned for the item
    Given a term t1
    And an item i1
    And the item i1 holds the term t1
    And a requirement r1
    And the requirement r1 uses the term t1
    And a logical form l1
    And the requirement r1 has the logical form l1
    And a logical form l2
    And the requirement r1 has the logical form l2
    When the person previews the requirement r1 for the item i1 with the logical form
    Then the language service returns one logical form of the requirement r1
    And the language service completes this request

  @r22
  Scenario: A requirement outside the language is refused for an item
    Given a requirement r1
    And the requirement r1 does not conform to the language reference
    And an item i1
    When the person previews the requirement r1 for the item i1
    Then the language service refuses this request
    And the language service names the requirement r1

  @r23
  Scenario: A response that makes a request with its parameters is parsed
    Given a requirement r1
    And the requirement r1 uses `response-request`
    When the person parses the requirement r1
    Then the language service completes this request

  @r24
  Scenario: The logical form reads a response's request with its parameters
    Given a requirement r1
    And the requirement r1 uses `response-request`
    When the person parses the requirement r1 with the logical form
    Then the language service returns the logical form l1
    And the logical form l1 uses `request-params`

  @r25
  Scenario: A trigger on a reply to a request about its object is parsed
    Given a requirement r1
    And the requirement r1 uses `reply-trigger`
    When the person parses the requirement r1
    Then the language service completes this request

  @r26
  Scenario: The logical form keeps the request a reply is on
    Given a requirement r1
    And the requirement r1 uses `reply-trigger`
    And a replied request r2
    And a logical form l1
    When the person parses the requirement r1 with the logical form
    Then the language service returns the logical form l1
    And the logical form l1 holds the replied request r2

  @r27
  Scenario: A reply trigger on a request of a plural object is refused
    Given a requirement r1
    And the requirement r1 uses `reply-trigger`
    And a plural object p1
    And the requirement r1 has the plural object p1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the requirement r1

  @r28
  Scenario: The logical form keeps the request a failure is on
    Given a requirement r1
    And the requirement r1 uses `reply-failure`
    And a replied request r2
    And a logical form l1
    When the person parses the requirement r1 with the logical form
    Then the language service returns the logical form l1
    And the logical form l1 holds the replied request r2

  @r29
  Scenario: A trigger on a failed request about its object is parsed
    Given a requirement r1
    And the requirement r1 uses `reply-failure`
    When the person parses the requirement r1
    Then the language service completes this request

  @r30
  Scenario: A requirement that uses a term that redefines the request pack is read by the term
    Given a term t1
    And the term t1 redefines `request`
    And a requirement r1
    And the requirement r1 uses the term t1
    And a logical form l1
    And the requirement r1 has the logical form l1
    And a logical form l2
    And the requirement r1 has the logical form l2
    When the person parses the requirement r1
    Then the language service returns one logical form of the requirement r1
    And the language service completes this request

  @r31
  Scenario: A requirement that uses a term of the request pack is read by the pack's term beside a term that redefines it
    Given a term t1
    And the term t1 redefines `request`
    And a term t2
    And the `request` pack has the term t2
    And a requirement r1
    And the requirement r1 uses the term t2
    And a logical form l1
    And the requirement r1 has the logical form l1
    And a logical form l2
    And the requirement r1 has the logical form l2
    When the person parses the requirement r1
    Then the language service returns one logical form of the requirement r1
    And the language service completes this request

  @r32
  Scenario: A requirement of a specification with an old modules folder is refused, not read
    Given a model file m1
    And an old modules folder o1
    And the old modules folder o1 holds the model file m1
    And this specification has the old modules folder o1
    And a requirement r1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the old modules folder o1

  @r33
  Scenario: A requirement whose subject is a word of no term is refused naming the word and the entry that would declare it
    Given a subject s1
    And a requirement r1
    And the requirement r1 has the subject s1
    And a word w1
    And no term has the word w1
    And the subject s1 has the word w1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the word w1
    And the language service names the vocabulary-entry form

  @r34
  Scenario: A requirement previewed for an item whose subject is a word of no term is refused naming the word and the entry that would declare it
    Given a subject s1
    And a requirement r1
    And the requirement r1 has the subject s1
    And a word w1
    And no term has the word w1
    And the subject s1 has the word w1
    And an item i1
    When the person previews the requirement r1 for the item i1
    Then the language service refuses this request
    And the language service names the word w1
    And the language service names the vocabulary-entry form

  @r35
  Scenario: A verb's entry with no participle form takes its perfect with a doubled final consonant
    Given the vocabulary file `spec/vocabulary/specification.md` holds:
      """
      - **commit** (verb, action) → operation backlog.commit. Forms: commits. Frame: <actor> commits <item>.
      """
    And the requirement `r1` holds "While a session has committed an item, when the person shapes the item, the backlog service shall complete the request."
    And a verb v1
    And the verb v1 has no participle form
    And a perfect p1
    And the verb v1 has the perfect p1
    And a requirement r1
    And the requirement r1 uses the perfect p1
    When the person parses the requirement r1
    Then the language service completes this request

  @r36
  Scenario: A passive of a verb whose entry has no participle form is refused naming the verb
    Given the vocabulary file `spec/vocabulary/specification.md` holds:
      """
      - **stop** (verb, action) → operation batches.stop. Forms: stops. Frame: <actor> stops <batch>.
      """
    And the requirement `r1` holds "If the person stops a batch that is stopped, then the batches service shall refuse the request and name the batch."
    And a verb v1
    And the verb v1 has no participle form
    And a passive form p1
    And the verb v1 has the passive form p1
    And a requirement r1
    And the requirement r1 uses the passive form p1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the verb v1

  @r37
  Scenario: The logical form reads the K of X as the earlier K of X when their relation row is one
    Given a requirement r1
    And the requirement r1 uses `of-relation-again`
    And a shared image s1
    And a logical form l1
    When the person parses the requirement r1 with the logical form
    Then the language service returns the logical form l1
    And the logical form l1 holds the shared image s1

  @r38
  Scenario: A requirement that leaves out the preposition of its verb's frame is refused naming the verb and the preposition
    Given a frame f1
    And a verb v1
    And the verb v1 has the frame f1
    And a preposition p1
    And the frame f1 has the preposition p1
    And a requirement r1
    And the requirement r1 uses the verb v1
    And the requirement r1 omits the preposition p1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the verb v1
    And the language service names the preposition p1

  @r39
  Scenario: A requirement whose verb does not agree in number with its subject is refused naming the verb, a relation's has and holds among them
    Given the requirement `r1` holds "While batches holds an item, when the person shapes the item, the backlog service shall complete the request."
    And a requirement r1
    And a verb v1
    And the requirement r1 uses the verb v1
    And a subject s1
    And the requirement r1 has the subject s1
    And the verb v1 does not agree with the subject s1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the verb v1

  @r40
  Scenario: A reply trigger that says what the reply returned or refused with is parsed
    Given a requirement r1
    And the requirement r1 uses `reply-result`
    When the person parses the requirement r1
    Then the language service completes this request

  @r41
  Scenario: The logical form keeps what a reply returned as a reply result of the replied request
    Given a requirement r1
    And the requirement r1 uses `reply-result`
    And a reply result r2
    And a logical form l1
    When the person parses the requirement r1 with the logical form
    Then the language service returns the logical form l1
    And the logical form l1 holds the reply result r2

  @r42
  Scenario: A reply result of a kind that no outcome of the operation yields is refused naming the reply result
    Given a reply result r2
    And a requirement r1
    And the requirement r1 has the reply result r2
    And the requirement r1 uses `reply-result`
    And an operation o1
    And the requirement r1 uses the operation o1
    And no operation outcome of the operation o1 yields the reply result r2
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the reply result r2

  @r43
  Scenario: A response that requests an operation of every thing with its parameters is parsed
    Given a requirement r1
    And the requirement r1 uses `fan-out-request`
    When the person parses the requirement r1
    Then the language service completes this request

  @r44
  Scenario: The logical form reads a request of every thing as one fan-out of requests
    Given a requirement r1
    And the requirement r1 uses `fan-out-request`
    And a fan-out f1
    And a logical form l1
    When the person parses the requirement r1 with the logical form
    Then the language service returns the logical form l1
    And the logical form l1 holds the fan-out f1

  @r45
  Scenario: A response that requests an operation of a count of things is refused
    Given a requirement r1
    And the requirement r1 uses `response-request`
    And the requirement r1 uses `count`
    And a plural object p1
    And the requirement r1 has the plural object p1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the requirement r1

  @r46
  Scenario: A trigger on a refusal of a request with its reason is parsed
    Given a requirement r1
    And the requirement r1 uses `reply-reason`
    When the person parses the requirement r1
    Then the language service completes this request

  @r47
  Scenario: The logical form keeps the reason a refusal is on
    Given a requirement r1
    And the requirement r1 uses `reply-reason`
    And a replied reason r2
    And a logical form l1
    When the person parses the requirement r1 with the logical form
    Then the language service returns the logical form l1
    And the logical form l1 holds the replied reason r2

  @r49
  Scenario: A response that requests an operation without parameters is parsed
    Given a requirement r1
    And the requirement r1 uses `response-request`
    And a response r2
    And the requirement r1 has the response r2
    And the response r2 has no parameter
    When the person parses the requirement r1
    Then the language service completes this request

  @r50
  Scenario: The logical form reads a response without parameters that names an operation as a request of the operation
    Given a requirement r1
    And the requirement r1 uses `response-request`
    And a response r2
    And the requirement r1 has the response r2
    And the response r2 has no parameter
    And a response request r3
    And a logical form l1
    When the person parses the requirement r1 with the logical form
    Then the language service returns the logical form l1
    And the logical form l1 holds the response request r3

  @r51
  Scenario: A reply trigger on a reason no outcome of its replied operation has is refused
    Given a requirement r1
    And the requirement r1 uses `reply-reason`
    And a replied reason r2
    And no operation outcome of a replied operation of the requirement r1 has the replied reason r2
    And the requirement r1 has the replied reason r2
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the replied reason r2

  @r52
  Scenario: A noun picked out by two whose clauses joined by and is parsed
    Given a requirement r1
    And the requirement r1 uses `rc-whose-and`
    When the person parses the requirement r1
    Then the language service completes this request

  @r53
  Scenario: The logical form keeps both whose clauses of a fan-out as its restrictions
    Given a requirement r1
    And the requirement r1 uses `rc-whose-and`
    And a logical form l1
    And a fan-out f1
    And a restriction r2
    And a restriction r3
    When the person parses the requirement r1 with the logical form
    Then the fan-out f1 holds the restriction r2
    And the fan-out f1 holds the restriction r3
    And the language service returns the logical form l1
    And the logical form l1 holds the fan-out f1

  @r54
  Scenario: A trigger that names one option twice in its list of options is refused naming the option
    Given a requirement r1
    And the requirement r1 uses `codes-list`
    And a trigger t1
    And the requirement r1 has the trigger t1
    And an option o1
    And the trigger t1 repeats the option o1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the option o1

  @r55
  Scenario: A comparison of a term with no value order is refused naming the term in a noun phrase whose article agrees with its word
    Given the requirement `r1` holds "While the status of an item is after the status of another item, when the person shows the roadmap, the epics service shall return every epic."
    And a requirement r1
    And the requirement r1 uses `value-compare`
    And a term t1
    And the term t1 has no value order
    And the requirement r1 uses the term t1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the term t1
    And the term t1 has the noun phrase n1
    And the noun phrase n1 has the word w1
    And the indefinite article i1 agrees with the word w1
    And the language service names the noun phrase n2
    And the noun phrase n2 has the indefinite article i1

  @r56
  Scenario: A comparison of a value with a code that is no value of the term is refused naming the code in a noun phrase whose article agrees with its word
    Given the requirement `r1` holds "While the priority of an item is after `urgent`, when the person shows the roadmap, the epics service shall return every epic."
    And a requirement r1
    And the requirement r1 uses `ordered`
    And a value order v1
    And a term t1
    And the term t1 has the value order v1
    And a code c1
    And the value order v1 does not hold the code c1
    And the requirement r1 uses the code c1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the code c1
    And the term t1 has the noun phrase n1
    And the noun phrase n1 has the word w1
    And the indefinite article i1 agrees with the word w1
    And the language service names the noun phrase n2
    And the noun phrase n2 has the indefinite article i1

  @r57
  Scenario: A noun value in the short form is refused naming a full form that keeps the determiner of the line
    Given the requirement `r1` holds "While no design-decision is `check`, when the person shows the roadmap, the epics service shall return every epic."
    And a requirement r1
    And the requirement r1 uses `adjective-value`
    And a noun phrase n1
    And the requirement r1 uses the noun phrase n1
    And a term t1
    And the part of speech of the term t1 is `noun`
    And the requirement r1 uses the term t1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the noun phrase n1 has the determiner d1
    And the language service names the noun phrase n2
    And the noun phrase n2 has the determiner d1

  @r58
  Scenario: A noun reached through a relation its kind inherits is parsed
    Given the domain model `spec/modules/specification.md` holds:
      """
      object conversation
      object transaction kind of conversation
      object mailbox
        relations: holds → conversation (many)
      """
    And the vocabulary file `spec/vocabulary/specification.md` holds:
      """
      - **conversation** (noun) → object conversation. A thread of messages.
      - **transaction** (noun) → object transaction. A conversation that moves a thing between two parties.
      - **mailbox** (noun) → object mailbox. Where conversations are kept.
      """
    And the requirement `r1` holds "When the person shapes an item, the backlog service shall keep a transaction in a mailbox and complete the request."
    And a model object m1
    And a relation r1
    And the model object m1 inherits the relation r1
    And a requirement r2
    And the requirement r2 uses `of-relation`
    And the requirement r2 uses the model object m1
    And the requirement r2 uses the relation r1
    And a logical form l1
    And the requirement r2 has the logical form l1
    And a logical form l2
    And the requirement r2 has the logical form l2
    When the person parses the requirement r2
    Then the language service returns one logical form of the requirement r2
    And the language service completes this request

  @r59
  Scenario: The logical form of a requirement that says only one K keeps the count of exactly 1 beside the only
    Given the requirement `r1` holds "While an item holds an operation table of an operation, when the person exposes another operation table of the operation in the item, the drafting service shall keep only one operation table of the operation in the item."
    And a requirement r1
    And the requirement r1 uses `only`
    And the requirement r1 uses `one`
    When the person parses the requirement r1 with the logical form
    Then the language service returns the logical form l1
    And the logical form l1 uses `only`
    And the language service returns the count c1
    And the logical form l1 holds the count c1

  @r60
  Scenario: The logical form of a requirement that uses a term of an undelivered item its item depends on is returned for its item
    Given a prerequisite p1
    And the status of the prerequisite p1 is not `delivered`
    And a term t1
    And the prerequisite p1 holds the term t1
    And a dependency d1
    And the dependency d1 is on the prerequisite p1
    And an item i1
    And the item i1 has the dependency d1
    And a requirement r1
    And the requirement r1 uses the term t1
    And a logical form l1
    And the requirement r1 has the logical form l1
    And a logical form l2
    And the requirement r1 has the logical form l2
    When the person previews the requirement r1 for the item i1 with the logical form
    Then the language service returns one logical form of the requirement r1
    And the language service completes this request

  @r61
  Scenario: The items an item depends on are laid in the order of their dependencies when a requirement is previewed for it
    Given an item i1
    And the status of the item i1 is not `delivered`
    And a term t1
    And the item i1 holds the term t1
    And a dependency d1
    And the dependency d1 is on the item i1
    And the dependency d1 exists
    And a prerequisite p1
    And the prerequisite p1 has the dependency d1
    And the status of the prerequisite p1 is not `delivered`
    And a requirement r1
    And the requirement r1 uses the term t1
    And the prerequisite p1 holds the requirement r1
    And a dependency d2
    And the dependency d2 is on the prerequisite p1
    And an item i2
    And the item i2 has the dependency d2
    And a requirement r2
    And the requirement r2 uses the term t1
    When the person previews the requirement r2 for the item i2
    Then the language service completes this request

  @r62
  Scenario: A requirement that uses a term of an undelivered item its item depends on is parsed for its item
    Given a prerequisite p1
    And the status of the prerequisite p1 is not `delivered`
    And a term t1
    And the prerequisite p1 holds the term t1
    And a dependency d1
    And the dependency d1 is on the prerequisite p1
    And an item i1
    And the item i1 has the dependency d1
    And a requirement r1
    And the requirement r1 uses the term t1
    When the person previews the requirement r1 for the item i1
    Then the language service completes this request
