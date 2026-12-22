# generated from spec/capabilities/checking.md by features generate; do not edit
Feature: Checking
  Narrator: the person

  @r1
  Scenario: `model rules` prints every rule
    Given a rule r1
    And a rule r2
    When the person consults this rule catalogue
    Then the specification service returns the rule r1
    And the specification service returns the rule r2
    And the specification service completes this request

  @r2
  Scenario: `model forms` lists every file form
    Given a file form f1
    And a file form f2
    When the person inventories this specification
    Then the specification service returns the file form f1
    And the specification service returns the file form f2
    And the specification service completes this request

  @r3
  Scenario: the check exits successfully when nothing violates a rule
    Given no thing violates a rule
    When the person validates this specification
    Then the specification service returns `0 violations`
    And the specification service completes this request

  @r18
  Scenario: A request not of the form `work request` writes
    Given a request r1
    And the request r1 does not conform to the request form
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the request r1

  @r19
  Scenario: A scenario that names a requirement its capability does not have
    Given a capability c1
    And a scenario s1
    And the scenario s1 has the capability c1
    And a requirement id r1
    And the capability c1 does not hold the requirement id r1
    And the scenario s1 refers to the requirement id r1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the scenario s1

  @r20
  Scenario: A capability with no capability id
    Given a capability c1
    And the capability c1 does not conform to the capability id form
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the capability c1

  @r21
  Scenario: A capability with no Behaviour section
    Given a capability c1
    And no section of the capability c1 whose heading is `Behaviour` exists
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the capability c1

  @r22
  Scenario: A feature file of no capability
    Given a feature f1
    And the feature f1 does not conform to the feature form
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the feature f1

  @r23
  Scenario: A glossary bullet in no form of a term entry
    Given a term t1
    And the term t1 does not conform to the entry form
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the term t1

  @r24
  Scenario: A repository not on the final layout
    Given this bounded context does not conform to the final layout
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names `scripts/migrate`

  @r26
  Scenario: A context with no job has no unserved capability
    Given this bounded context has no job
    And a capability c1
    And the capability c1 violates `w_unserved_cap`
    When the person validates this specification
    Then the specification service does not return the capability c1

  @r27
  Scenario: the check tries again under an interpreter that has clingo
    Given this interpreter does not import `clingo`
    And an interpreter i1
    And the interpreter i1 imports `clingo`
    When the person validates this specification
    Then the specification service returns `0 violations`

  @r29
  Scenario: `model facts` prints the facts
    Given a fact f1
    And this bounded context has the fact f1
    And a fact f2
    And this bounded context has the fact f2
    And a fact f3
    And this bounded context does not have the fact f3
    When the person translates this specification
    Then the specification service returns the fact f1
    And the specification service returns the fact f2
    And the specification service does not return the fact f3

  @r30
  Scenario: the check refuses a verb with no frame
    Given a verb v1
    And the verb v1 has no frame
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the verb v1

  @r32
  Scenario: the check refuses a term with no part of speech
    Given a term t1
    And the term t1 has no part of speech
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the term t1

  @r33
  Scenario: the check reads a frame with a preposition
    Given a frame f1
    And a term t1
    And the term t1 has the frame f1
    And a preposition p1
    And the frame f1 has the preposition p1
    When the person validates this specification
    Then the specification service completes this request

  @r35
  Scenario: `model rules --write` writes the rule catalogue
    When the person renews this rule catalogue
    Then the specification service keeps the rule catalogue r1
    And the specification service completes this request

  @r36
  Scenario: `model rules --check` refuses a catalogue that lacks a catalogue entry
    Given a catalogue entry c1
    And a rule catalogue r2
    And the rule catalogue r2 does not hold the catalogue entry c1
    And a rule r1
    And the rule r1 has the catalogue entry c1
    When the person renews the rule catalogue r2 with the audit
    Then the specification service fails this check
    And the specification service names the rule catalogue r2
    And the specification service does not change a file

  @r38
  Scenario: the check passes a verb with two frames
    Given a frame f1
    And a term t1
    And the term t1 has the frame f1
    And a frame f2
    And the term t1 has the frame f2
    When the person validates this specification
    Then the specification service completes this request

  @r39
  Scenario: the check passes a verb with two senses told apart by kinds
    Given a sense s1
    And a term t1
    And the term t1 has the sense s1
    And a sense s2
    And the term t1 has the sense s2
    When the person validates this specification
    Then the specification service completes this request

  @r41
  Scenario: `model lexicon` shows the terms of the imported packs
    Given a pack p1
    And this bounded context imports the pack p1
    And a term t1
    And the pack p1 has the term t1
    And a term t2
    And the pack p1 has the term t2
    And a term t3
    And the pack p1 does not have the term t3
    When the person looks up the pack p1
    Then the language service returns the term t1
    And the language service returns the term t2
    And the language service does not return the term t3
    And the language service completes this request

  @r44
  Scenario: the check passes a term marked Redefines:
    Given a term t1
    And a pack p1
    And the term t1 redefines the pack p1
    When the person validates this specification
    Then the specification service completes this request

  @r46
  Scenario: the check refuses a capability in the old language, naming `migrate upgrade`
    Given a capability c1
    And the language of the capability c1 is `codified-1`
    When the person validates this specification with the capability c1
    Then the specification service refuses this request
    And the specification service names the capability c1

  @r47
  Scenario: `model forms --check` refuses a file form written by hand
    Given a file form f1
    And the writer of the file form f1 is `hand`
    When the person inventories this specification with the audit
    Then the specification service fails this check
    And the specification service names the file form f1

  @r48
  Scenario: Each operation of an adapter contract is given the requirements that govern it
    Given an operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the operation o1
    And a requirement r1
    And the requirement r1 governs the operation o1
    And an operation o2
    And an adapter contract a2
    When the person annotates the adapter contract a1
    Then the operation o2 holds the requirement r1
    And the specification service keeps the adapter contract a2
    And the adapter contract a2 holds the operation o2
    And the specification service completes this request

  @r49
  Scenario: An operation missing a requirement that governs it fails the check
    Given an operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the operation o1
    And a requirement r1
    And the requirement r1 governs the operation o1
    And the operation o1 does not hold the requirement r1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the operation o1
    And the specification service names the requirement r1

  @r50
  Scenario: An operation holding a requirement that no longer governs it fails the check
    Given an operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the operation o1
    And a requirement r1
    And the operation o1 holds the requirement r1
    And the requirement r1 does not govern the operation o1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the operation o1
    And the specification service names the requirement r1

  @r51
  Scenario: A stale adapter contract fails the audit
    Given an operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the operation o1
    And a requirement r1
    And the requirement r1 governs the operation o1
    And the operation o1 does not hold the requirement r1
    When the person annotates the adapter contract a1 with the audit
    Then the specification service fails this check
    And the specification service names the adapter contract a1
    And the specification service does not change a file

  @r52
  Scenario: A violation of a rule fails the check under the rule's code
    Given a rule r1
    And the severity of the rule r1 is `error`
    And a capability c1
    And the capability c1 violates the rule r1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the rule r1

  @r53
  Scenario: A warning is named and the check passes
    Given a rule r1
    And the severity of the rule r1 is `warning`
    And a capability c1
    And the capability c1 violates the rule r1
    And no rule whose severity is `error` exists
    When the person validates this specification
    Then the specification service names the rule r1
    And the specification service completes this request

  @r54
  Scenario: A requirement that uses a rule the rule catalogue does not define fails the check
    Given a rule r2
    And the rule r2 has no catalogue entry
    And a requirement r1
    And the requirement r1 uses the rule r2
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the rule r2

  @r55
  Scenario: A catalogue entry with no purpose fails the check
    Given a catalogue entry c1
    And the catalogue entry c1 has no purpose
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the catalogue entry c1

  @r58
  Scenario: A catalogue entry that names neither an item nor a release fails the check
    Given a catalogue entry c1
    And the catalogue entry c1 mentions no item
    And the catalogue entry c1 mentions no release
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the catalogue entry c1

  @r59
  Scenario: `spec catalogue entry` writes a catalogue entry's purpose
    Given a catalogue entry c1
    And a purpose p1
    When the person describes the catalogue entry c1 with the purpose p1
    Then the specification service keeps the catalogue entry c2
    And the catalogue entry c2 has the purpose p1
    And the specification service completes this request

  @r60
  Scenario: `spec catalogue entry` writes the item a catalogue entry came by
    Given a catalogue entry c1
    And an item i1
    When the person describes the catalogue entry c1 with the item i1
    Then the specification service keeps the catalogue entry c2
    And the catalogue entry c2 mentions the item i1
    And the specification service completes this request

  @r61
  Scenario: `spec catalogue entry` refuses an entry of no rule and no construct
    Given a catalogue entry c1
    And this rule catalogue holds the catalogue entry c1
    And no rule has the catalogue entry c1
    When the person describes the catalogue entry c1
    Then the specification service refuses this request
    And the specification service names the catalogue entry c1

  @r62
  Scenario: `spec catalogue entry` refuses a construct catalogue entry of no construct
    Given a catalogue entry c1
    And this construct catalogue holds the catalogue entry c1
    And no construct has the catalogue entry c1
    When the person describes the catalogue entry c1
    Then the specification service refuses this request
    And the specification service names the catalogue entry c1

  @r63
  Scenario: the check passes an attribute with two senses told apart by kinds
    Given a term t1
    And the part of speech of the term t1 is `attribute`
    And a sense s1
    And the term t1 has the sense s1
    And a sense s2
    And the term t1 has the sense s2
    When the person validates this specification
    Then the specification service completes this request

  @r64
  Scenario: A contract is prepared in the contract form
    Given a contract c1
    When the person prepares the contract c1
    Then the specification service returns the contract c2
    And the contract c2 conforms to the contract form
    And the specification service changes nothing

  @r65
  Scenario: A contract holds the requirements that govern its operations
    Given a requirement r1
    And an operation o1
    And the requirement r1 governs the operation o1
    And a contract c1
    When the person prepares the contract c1
    Then the specification service returns the contract c2
    And the contract c2 holds the requirement r1

  @r66
  Scenario: A contract holds the properties of its operations
    Given a property p1
    And an operation o1
    And the operation o1 has the property p1
    And a contract c1
    When the person prepares the contract c1
    Then the specification service returns the contract c2
    And the contract c2 holds the property p1

  @r67
  Scenario: A property that refers to no operation is refused
    Given an operation o1
    And the operation o1 does not exist
    And a property p1
    And the property p1 refers to the operation o1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the property p1

  @r70
  Scenario: A port line relied on by a line that does not exist is refused
    Given a requirement id r2
    And no requirement has the requirement id r2
    And a requirement r1
    And the requirement r1 supports the requirement id r2
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the requirement id r2

  @r71
  Scenario: An operation requested only by a response is requested
    Given a requirement r1
    And the requirement r1 uses `response-request`
    And an operation o1
    And the requirement r1 uses the operation o1
    And no requirement governs the operation o1
    When the person validates this specification
    Then the specification service completes this request

  @r72
  Scenario: A line triggered on the refusal of a response's request states its reasons
    Given a requirement r1
    And the requirement r1 uses `response-request`
    And an operation o1
    And the requirement r1 uses the operation o1
    And a trigger t1
    And a refusal r3
    And the trigger t1 uses the refusal r3
    And the trigger t1 uses the operation o1
    And a requirement r2
    And the requirement r2 has the trigger t1
    When the person validates this specification
    Then the specification service completes this request

  @r73
  Scenario: A contract published keeps the specification at a version
    Given a contract c1
    When the person publishes the contract c1 with `1.2.0`
    Then the specification service keeps the contract c2
    And the contract c2 has `1.2.0`

  @r74
  Scenario: A later contract supersedes every published one
    Given a contract c1
    And a contract c2
    And the status of the contract c2 is `published`
    And a contract c3
    And the status of the contract c3 is `published`
    And a contract c4
    And the status of the contract c4 is `superseded`
    When the person publishes the contract c1 with `1.3.0`
    Then the specification service sets the status of the contract c2 to `superseded`
    And the specification service sets the status of the contract c3 to `superseded`
    And the specification service does not set the status of the contract c4 to `superseded`

  @r75
  Scenario: A contract at a version already published is refused
    Given a contract c1
    And the contract c1 has `1.2.0`
    And a contract c2
    When the person publishes the contract c2 with `1.2.0`
    Then the specification service refuses this request
    And the specification service names `1.2.0`

  @r76
  Scenario: A contract is refused while a requirement is out of the language
    Given a requirement r1
    And the requirement r1 does not conform to the language reference
    And a contract c1
    When the person publishes the contract c1
    Then the specification service refuses this request
    And the specification service names the requirement r1

  @r77
  Scenario: A contract published holds the requirements and the terms
    Given a contract c1
    And a requirement r1
    And a requirement r2
    And a term t1
    And the contract c2 holds the term t1
    And a term t2
    And the contract c2 holds the term t2
    And a term t3
    And the contract c2 does not hold the term t3
    When the person publishes the contract c1
    Then the specification service keeps the contract c2
    And the status of the contract c2 is `published`
    And the specification service keeps the requirement r1
    And the specification service keeps the requirement r2
    And the specification service keeps the term t1
    And the specification service keeps the term t2
    And the specification service does not keep the term t3

  @r78
  Scenario: A downstream context fetches the published contract without a context request
    Given a downstream context d1
    And a contract c1
    When the downstream context d1 fetches the contract c1
    Then the status of the contract c1 is `published`
    And the specification service returns the contract c1
    And the specification service changes nothing

  @r79
  Scenario: A contract fetched at a version never published is refused
    Given no contract has `2.0.0`
    And a downstream context d1
    And a contract c1
    When the downstream context d1 fetches the contract c1 with `2.0.0`
    Then the specification service refuses this request
    And the specification service names `2.0.0`

  @r80
  Scenario: A downstream context fetches a contract at a version
    Given a downstream context d1
    And a contract c1
    When the downstream context d1 fetches the contract c1 with `1.2.0`
    Then the contract c1 has `1.2.0`
    And the specification service returns the contract c1

  @r81
  Scenario: A contract obtained from an upstream is kept
    Given a contract c1
    And a bounded context b1
    When the person obtains the contract c1 from the bounded context b1
    Then the specification service keeps the contract c1
    And the specification service does not keep a context request

  @r82
  Scenario: A contract is not obtained from a bounded context that has no contract
    Given a bounded context b1
    And the bounded context b1 has no contract
    And a contract c1
    When the person obtains the contract c1 from the bounded context b1
    Then the specification service refuses this request
    And the specification service names the bounded context b1

  @r83
  Scenario: A contract at a version that is not a version is refused
    Given a version v1
    And the version v1 does not conform to the version form
    And a contract c1
    When the person publishes the contract c1 with the version v1
    Then the specification service refuses this request
    And the specification service names the version v1
    And the specification service names `version not in the version form`

  @r84
  Scenario: An adapter spec whose id is out of the adapter spec id form is refused
    Given an id i1
    And an adapter spec a1
    And the adapter spec a1 has the id i1
    And the id i1 does not conform to the adapter spec id form
    When the person validates the adapter spec a1
    Then the specification service fails this check
    And the specification service names the id i1

  @r85
  Scenario: An adapter spec that realises a line that does not exist is refused
    Given a requirement id r1
    And no requirement has the requirement id r1
    And an adapter spec a1
    And the adapter spec a1 realises the requirement id r1
    When the person validates the adapter spec a1
    Then the specification service fails this check
    And the specification service names the requirement id r1

  @r86
  Scenario: An adapter spec that holds no contract of its provider is refused
    Given a provider p1
    And an adapter spec a1
    And the adapter spec a1 has the provider p1
    And the provider p1 has no contract in the adapter spec a1
    When the person validates the adapter spec a1
    Then the specification service fails this check
    And the specification service names the provider p1

  @r87
  Scenario: An adapter spec with its adapter decisions and its providers' contracts is valid
    Given an adapter decision a2
    And an adapter spec a1
    And the adapter spec a1 holds the adapter decision a2
    And a provider p1
    And the adapter spec a1 has the provider p1
    And a contract c1
    And the provider p1 has the contract c1
    And the adapter spec a1 holds the contract c1
    When the person validates the adapter spec a1
    Then the specification service completes this request

  @r88
  Scenario: A contract is not obtained by an id out of the context id form
    Given an id i1
    And a bounded context b1
    And the bounded context b1 has the id i1
    And the id i1 does not conform to the context id form
    And a contract c1
    When the person obtains the contract c1 from the bounded context b1
    Then the specification service refuses this request
    And the specification service names the id i1
    And the specification service names `id not in the context id form`

  @r89
  Scenario: A bounded context that cannot be reached is not reported as having no contract
    Given a bounded context b1
    And the availability of the bounded context b1 is `unreachable`
    And a contract c1
    When the person obtains the contract c1 from the bounded context b1
    Then the specification service refuses this request
    And the specification service names the bounded context b1
    And the specification service names `bounded context unreachable`

  @r90
  Scenario: A contract obtained keeps every other bounded context's contract as it was
    Given a contract c1
    And a bounded context b1
    And the bounded context b1 has the contract c1
    And a contract c2
    And a bounded context b2
    And a contract c3
    And a bounded context b3
    And the bounded context b3 has the contract c3
    When the person obtains the contract c2 from the bounded context b2
    Then the specification service keeps the contract c2
    And the specification service does not change the contract c3

  @r92
  Scenario: An adapter spec whose id does not match its own name is refused
    Given an id i1
    And an adapter spec a1
    And the adapter spec a1 has the id i1
    And the id i1 does not match the adapter spec a1
    When the person validates the adapter spec a1
    Then the specification service fails this check
    And the specification service names the id i1

  @r93
  Scenario: A provider's version that is not a version is refused
    Given a provider p1
    And an adapter spec a1
    And the adapter spec a1 has the provider p1
    And a version v1
    And the version v1 does not conform to the version form
    And the provider p1 has the version v1
    When the person validates the adapter spec a1
    Then the specification service fails this check
    And the specification service names the version v1

  @r95
  Scenario: A port operation that no core line requests is refused
    Given an operation o1
    And a driven port d1
    And the driven port d1 holds the operation o1
    And no core line uses `response-request`
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the operation o1

  @r96
  Scenario: A port outcome that no core line handles and no port line excludes is refused
    Given an operation outcome o2
    And an operation o1
    And the operation o1 has the operation outcome o2
    And a driven port d1
    And the driven port d1 holds the operation o1
    And no core line handles the operation outcome o2
    And no port line excludes the operation outcome o2
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the operation outcome o2

  @r97
  Scenario: A port line relied on by a core line that does not request its operation is refused
    Given a port line p1
    And an operation o1
    And the port line p1 governs the operation o1
    And a requirement id r1
    And the port line p1 supports the requirement id r1
    And no core line has the requirement id r1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the requirement id r1

  @r98
  Scenario: A port line that no core line relies on is refused
    Given a port line p1
    And an operation o1
    And the port line p1 governs the operation o1
    And no core line relies on the port line p1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the port line p1

  @r99
  Scenario: A port line that excludes an unhandled outcome needs no citation of its core lines
    Given a core line c1
    And the core line c1 uses `response-request`
    And an operation o1
    And the core line c1 uses the operation o1
    And a port line p1
    And the port line p1 governs the operation o1
    And the port line p1 supports no requirement id
    And an operation outcome o2
    And no core line handles the operation outcome o2
    And the port line p1 excludes the operation outcome o2
    When the person validates this specification
    Then the specification service completes this request

  @r102
  Scenario: A bounded context that fails to answer is not reported as unreachable
    Given a bounded context b1
    And the health of the bounded context b1 is `failing`
    And a contract c1
    When the person obtains the contract c1 from the bounded context b1
    Then the specification service refuses this request
    And the specification service names the bounded context b1
    And the specification service names `bounded context failing`

  @r103
  Scenario: A contract of an available provider in the context id form is obtained only for an adapter spec of the provider
    Given an id i1
    And a provider p1
    And the provider p1 has the id i1
    And the id i1 conforms to the context id form
    And the availability of the provider p1 is `available`
    And no adapter spec has the provider p1
    And a contract c1
    When the person obtains the contract c1 from the provider p1
    Then the specification service refuses this request
    And the specification service names the provider p1
    And the specification service names `no adapter spec has the provider`

  @r104
  Scenario: A domain model whose element refers to a term of an imported pack passes the check
    Given a pack p1
    And this bounded context imports the pack p1
    And a term t1
    And the pack p1 has the term t1
    And an element e1
    And the element e1 refers to the term t1
    When the person validates this specification
    Then the specification service completes this request

  @r105
  Scenario: The base pack shows its terms
    Given this bounded context imports `base`
    And a term t1
    And the `base` pack has the term t1
    And a term t2
    And the `base` pack has the term t2
    And a term t3
    And the `base` pack does not have the term t3
    When the person looks up `base`
    Then the language service returns the term t1
    And the language service returns the term t2
    And the language service does not return the term t3
    And the language service completes this request

  @r106
  Scenario: A line of an adapter spec reads a term of its provider's contract
    Given a contract c1
    And an adapter spec a1
    And the adapter spec a1 holds the contract c1
    And a requirement r1
    And the adapter spec a1 has the requirement r1
    And a term t1
    And the contract c1 holds the term t1
    And the requirement r1 uses the term t1
    When the person validates the adapter spec a1
    Then the specification service completes this request

  @r107
  Scenario: A provider's term that clashes with another term is read under its new word
    Given a term t1
    And a contract c1
    And the contract c1 holds the term t1
    And an adapter spec a1
    And the adapter spec a1 holds the contract c1
    And a term t2
    And the term t1 clashes with the term t2
    And the adapter spec a1 renames the term t2
    When the person validates the adapter spec a1
    Then the specification service completes this request

  @r108
  Scenario: A provider's term that clashes with another term and is not renamed is refused
    Given a term t1
    And a contract c1
    And the contract c1 holds the term t1
    And an adapter spec a1
    And the adapter spec a1 holds the contract c1
    And a term t2
    And the term t1 clashes with the term t2
    And the adapter spec a1 does not rename the term t2
    When the person validates the adapter spec a1
    Then the specification service fails this check
    And the specification service names the term t2

  @r109
  Scenario: An assumed description whose line has no scenario is refused
    Given a requirement id r1
    And no scenario refers to the requirement id r1
    And an assumed description a2
    And the assumed description a2 holds the requirement id r1
    And an adapter spec a1
    And the adapter spec a1 holds the assumed description a2
    When the person validates the adapter spec a1
    Then the specification service fails this check
    And the specification service names the requirement id r1

  @r111
  Scenario: An operation requested only by a response's request with no parameter is requested
    Given a response r2
    And an operation o1
    And the response r2 uses the operation o1
    And the response r2 uses no parameter
    And a requirement r1
    And the requirement r1 has the response r2
    And no requirement governs the operation o1
    When the person validates this specification
    Then the specification service completes this request

  @r112
  Scenario: A transition that only a forbidden set reaches is named as a transition no line causes
    Given a transition t1
    And a lifecycle l1
    And the lifecycle l1 has the transition t1
    And a requirement r1
    And an act a1
    And the requirement r1 forbids the act a1
    And the requirement r1 uses `set-attribute`
    And the requirement r1 uses the transition t1
    And no operation performs the transition t1
    When the person validates this specification
    Then the specification service names the transition t1
    And the specification service completes this request

  @r113
  Scenario: A domain model object spelled by an imported pack's term reads as the term's kind
    Given a pack p1
    And this bounded context imports the pack p1
    And a term t1
    And the pack p1 has the term t1
    And an element e1
    And the term t1 spells the element e1
    And no term means the element e1
    And an element e2
    And the element e2 refers to the term t1
    When the person validates this specification
    Then the specification service completes this request

  @r114
  Scenario: A job of the product that no bounded context holds is named
    Given a job j1
    And this product holds the job j1
    And no bounded context holds the job j1
    When the person validates this specification
    Then the specification service names the job j1
    And the specification service completes this request

  @r116
  Scenario: A product actor of a job whose actor here triggers no line of the job's trace is named
    Given a job j1
    And this bounded context holds the job j1
    And a product actor p1
    And the job j1 has the product actor p1
    And an agent a1
    And the agent a1 plays the product actor p1
    And the job j1 reaches no requirement
    When the person validates this specification
    Then the specification service names the product actor p1
    And the specification service completes this request

  @r117
  Scenario: A job whose needs close a cycle fails the check
    Given a job j1
    And this product holds the job j1
    And a need n1
    And the need n1 depends on the job j1
    And the job j1 needs the need n1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the need n1

  @r118
  Scenario: A subdomain that no bounded context addresses is named
    Given a subdomain s1
    And this product holds the subdomain s1
    And no bounded context addresses the subdomain s1
    When the person validates this specification
    Then the specification service names the subdomain s1
    And the specification service completes this request

  @r119
  Scenario: A subdomain of a job that the job's trace reaches no bounded context of is named
    Given a job j1
    And this bounded context holds the job j1
    And a subdomain s1
    And the subdomain s1 serves the job j1
    And no bounded context addresses the subdomain s1
    When the person validates this specification
    Then the specification service names the subdomain s1
    And the specification service completes this request

  @r120
  Scenario: A capability a job's trace reaches contributes to the job
    Given a job j1
    And this bounded context has the job j1
    And a capability c1
    And the job j1 reaches the capability c1
    And a capability c2
    And the capability c2 violates `w_unserved_cap`
    When the person validates this specification
    Then the specification service does not return the capability c2

  @r121
  Scenario: A capability that has a port line contributes to the jobs it serves through the port
    Given a job j1
    And this bounded context has the job j1
    And a port line p1
    And a capability c1
    And the capability c1 has the port line p1
    And a capability c2
    And the capability c2 violates `w_unserved_cap`
    When the person validates this specification
    Then the specification service does not return the capability c2

  @r124
  Scenario: A product not of the product form is named by the check, which completes
    Given this product does not conform to the product form
    When the person validates this specification
    Then the specification service names this product
    And the specification service completes this request

  @r125
  Scenario: A port outcome a reply trigger is on is handled
    Given an operation outcome o2
    And an operation o1
    And the operation o1 has the operation outcome o2
    And a driven port d1
    And the driven port d1 holds the operation o1
    And a core line c1
    And the core line c1 uses `reply-trigger`
    And the core line c1 handles the operation outcome o2
    When the person validates this specification
    Then the specification service completes this request

  @r126
  Scenario: A contract obtained is retrieved from the contract registry for its bounded context and version
    Given a contract c1
    And a bounded context b1
    And a version v1
    When the person obtains the contract c1 from the bounded context b1 with the version v1
    Then the specification service retrieves the contract c1 with the bounded context b1 and the version v1

  @r127
  Scenario: A contract published is deposited in the contract registry at its version
    Given a contract c1
    And a version v1
    When the person publishes the contract c1 with the version v1
    Then the specification service deposits the contract c1 with the version v1

  @r128
  Scenario: A deposit the contract registry completes publishes the contract
    Given a contract c1
    And the specification service deposits the contract c1
    When the contract registry service completes the request to deposit the contract c1
    Then the specification service keeps the contract c1

  @r129
  Scenario: A contract the contract registry returns is returned to whoever asked for it
    Given a contract c1
    And the specification service retrieves the contract c1
    When the contract registry service returns the request to retrieve the contract c1
    Then the specification service returns the contract c1

  @r130
  Scenario: A retrieval the contract registry refuses names the version and changes nothing
    Given a contract c1
    And the specification service retrieves the contract c1
    When the contract registry service refuses the request to retrieve the contract c1
    Then the specification service names the version v1
    And the contract c1 has the version v1
    And the specification service changes nothing

  @r131
  Scenario: A contract fetched is retrieved from the contract registry at its version
    Given a downstream context d1
    And a contract c1
    And a version v1
    When the downstream context d1 fetches the contract c1 with the version v1
    Then the specification service retrieves the contract c1 with the version v1

  @r132
  Scenario: Obtaining from a bounded context outside the shop that no upstream entry identifies is refused naming it
    Given a bounded context b1
    And this shop does not hold the bounded context b1
    And no upstream entry identifies the bounded context b1
    And a contract c1
    When the person obtains the contract c1 from the bounded context b1
    Then the specification service refuses this request
    And the specification service names the bounded context b1
    And the specification service names `bounded context not an upstream`

  @r133
  Scenario: Obtaining from a failing provider that no adapter spec has is refused naming the provider
    Given a provider p1
    And the health of the provider p1 is `failing`
    And no adapter spec has the provider p1
    And a contract c1
    When the person obtains the contract c1 from the provider p1
    Then the specification service refuses this request
    And the specification service names the provider p1
    And the specification service names `bounded context failing`

  @r134
  Scenario: A deposit the contract registry refuses names the version and changes nothing
    Given a contract c1
    And the specification service deposits the contract c1
    When the contract registry service refuses the request to deposit the contract c1
    Then the specification service names the version v1
    And the contract c1 has the version v1
    And the specification service changes nothing

  @r135
  Scenario: A provider operation an adapter spec uses that no held contract declares
    Given a port line p1
    And an operation o1
    And the port line p1 governs the operation o1
    And a requirement id r1
    And the port line p1 has the requirement id r1
    And an adapter spec a1
    And the adapter spec a1 realises the requirement id r1
    And an operation o2
    And the operation o1 uses the operation o2
    And no contract in the adapter spec a1 holds the operation o2
    When the person validates the adapter spec a1
    Then the specification service fails this check
    And the specification service names the operation o2

  @r136
  Scenario: A port operation of an adapter spec that uses no provider operation
    Given a port line p1
    And an operation o1
    And the port line p1 governs the operation o1
    And a requirement id r1
    And the port line p1 has the requirement id r1
    And an adapter spec a1
    And the adapter spec a1 realises the requirement id r1
    And the operation o1 uses no operation
    When the person validates the adapter spec a1
    Then the specification service fails this check
    And the specification service names the operation o1

  @r137
  Scenario: An obtained contract is registered with the contract registry for each adapter spec of its provider
    Given a provider p1
    And an adapter spec a1
    And the adapter spec a1 has the provider p1
    And a contract c1
    When the person obtains the contract c1 from the provider p1
    Then the specification service registers the contract c1 for the adapter spec a1 with the provider p1

  @r138
  Scenario: An obtained contract is registered at the version its adapter spec pins, not a later one
    Given a provider p1
    And an adapter spec a1
    And the adapter spec a1 has the provider p1
    And the provider p1 has the `1.2.0` version
    And a contract c1
    And the contract c1 has `1.3.0`
    And the provider p1 has the contract c1
    And a contract c2
    When the person obtains the contract c2 from the provider p1
    Then the specification service registers the contract c2 for the adapter spec a1 with the provider p1 and the `1.2.0` version

  @r139
  Scenario: A registration the contract registry completes keeps the obtained contract
    Given a contract c1
    And an adapter spec a1
    And the specification service registers the contract c1 for the adapter spec a1
    When the contract registry service completes the request to register the contract c1 for the adapter spec a1
    Then the specification service keeps the contract c1

  @r140
  Scenario: A registration the contract registry refuses names the adapter spec and changes nothing
    Given a contract c1
    And an adapter spec a1
    And the specification service registers the contract c1 for the adapter spec a1
    When the contract registry service refuses the request to register the contract c1 for the adapter spec a1
    Then the specification service names the adapter spec a1
    And the specification service changes nothing

  @r141
  Scenario: Obtaining from a bounded context whose upstream entry holds no shared store is refused as unreachable
    Given an upstream entry u1
    And a bounded context b1
    And the upstream entry u1 identifies the bounded context b1
    And the upstream entry u1 holds no shared store
    And a contract c1
    When the person obtains the contract c1 from the bounded context b1
    Then the specification service refuses this request
    And the specification service names the bounded context b1
    And the specification service names `bounded context unreachable`

  @r142
  Scenario: A registration the contract registry refuses deregisters the contract registered for another adapter spec of the provider
    Given a provider p1
    And an adapter spec a1
    And the adapter spec a1 has the provider p1
    And a contract c1
    And the specification service registers the contract c1 for the adapter spec a1
    And an adapter spec a2
    When the contract registry service refuses the request to register the contract c1 for the adapter spec a1
    Then the specification service deregisters the contract c1 for the adapter spec a2
    And the adapter spec a2 has the provider p1

  @r143
  Scenario: A completed deregistration changes nothing more
    Given a contract c1
    And an adapter spec a1
    And the specification service deregisters the contract c1 for the adapter spec a1
    When the contract registry service completes the request to deregister the contract c1 for the adapter spec a1
    Then the specification service changes nothing

  @r150
  Scenario: the check passes a frame of a fixed phrase before a kind
    Given a frame f1
    And a term t1
    And the term t1 has the frame f1
    And a fixed phrase f2
    And the frame f1 has the fixed phrase f2
    And a noun phrase n1
    And the frame f1 takes the noun phrase n1
    When the person validates this specification
    Then the specification service completes this request

  @r151
  Scenario: the check refuses a frame that does not read naming the frame as written
    Given a frame f1
    And the frame f1 violates `v_t13`
    And a term t1
    And the term t1 has the frame f1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the frame f1

  @r154
  Scenario: A check for an item reports no operation the item's requirements govern unannotated
    Given a requirement r1
    And an operation o1
    And the requirement r1 governs the operation o1
    And an item i1
    And the item i1 holds the requirement r1
    And an operation o2
    And the operation o2 violates `v_a5`
    When the person validates this specification with the item i1
    Then the specification service does not return the operation o2

  @r155
  Scenario: A check for an item fails on a rule of severity error its requirements violate
    Given a rule r2
    And the severity of the rule r2 is `error`
    And a requirement r1
    And the requirement r1 violates the rule r2
    And an item i1
    And the item i1 holds the requirement r1
    When the person validates this specification with the item i1
    Then the specification service fails this check
    And the specification service names the rule r2

  @r156
  Scenario: the check refuses a frame that names no slot, naming the frame
    Given a frame f1
    And the frame f1 takes no noun phrase
    And a term t1
    And the term t1 has the frame f1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the frame f1

  @r157
  Scenario: A term whose part of speech does not fit the element it means fails the check
    Given a term t1
    And an element e1
    And the term t1 does not fit the element e1
    And the term t1 means the element e1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the term t1

  @r158
  Scenario: the check fails on a frame that text other than a frame follows in its entry, naming the frame
    Given a frame f1
    And a term t1
    And the frame f1 does not end the term t1
    And the term t1 has the frame f1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the frame f1

  @r159
  Scenario: the check fails on a slot of a frame that names no kind, no actor and no parameter, naming the slot
    Given a frame f1
    And a term t1
    And the term t1 has the frame f1
    And a slot s1
    And the frame f1 has the slot s1
    And the slot s1 refers to no term
    And the slot s1 refers to no parameter
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the slot s1

  @r160
  Scenario: spec check --item reports the item's lexicon problems as work ready does, and --reword-term warns as --term does
    Given a rule r1
    And the severity of the rule r1 is `error`
    And a term t1
    And the term t1 violates the rule r1
    And an item i1
    And the item i1 holds the term t1
    When the person validates this specification with the item i1
    Then the specification service fails this check
    And the specification service names the term t1
    And the specification service names the rule r1

  @r161
  Scenario: A product actor of a job held here that no actor here plays is named
    Given a job j1
    And this bounded context holds the job j1
    And a product actor p1
    And the job j1 has the product actor p1
    And no agent plays the product actor p1
    When the person validates this specification
    Then the specification service names the product actor p1
    And the specification service completes this request

  @r162
  Scenario: the check passes a term that redefines a verb of the request pack and tells its senses apart
    Given a term t1
    And the term t1 redefines `request`
    And the term t1 does not violate `v_t15`
    And a term t2
    And the term t2 violates `v_t6`
    When the person validates this specification
    Then the specification service does not return the term t2
    And the specification service completes this request

  @r163
  Scenario: the check fails a term that redefines a verb of the request pack and does not tell its senses apart, naming the term and the pack
    Given a term t1
    And the term t1 redefines `request`
    And the term t1 violates `v_t15`
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the term t1
    And the specification service names `request`

  @r164
  Scenario: A check for an item passes when the item holds no requirement that violates an error rule
    Given an item i1
    And no requirement in the item i1 violates a rule whose severity is `error`
    When the person validates this specification with the item i1
    Then the specification service completes this request

  @r165
  Scenario: A check for an item fails on an operation outcome its port lines leave unhandled, naming the outcome
    Given a port line p1
    And an operation o1
    And the port line p1 governs the operation o1
    And an item i1
    And the item i1 holds the port line p1
    And an operation outcome o2
    And the operation o1 has the operation outcome o2
    And no core line handles the operation outcome o2
    And no port line excludes the operation outcome o2
    When the person validates this specification with the item i1
    Then the specification service fails this check
    And the specification service names the operation outcome o2

  @r167
  Scenario: A check for an item returns no violation of a requirement no item holds
    Given a rule r2
    And the severity of the rule r2 is `error`
    And a requirement r1
    And the requirement r1 violates the rule r2
    And this specification holds the requirement r1
    And no item holds the requirement r1
    And an item i1
    When the person validates this specification with the item i1
    Then the specification service does not return the requirement r1

  @r168
  Scenario: An item applied while the feature generator is unresponsive is refused, naming the generator
    Given a specification s1
    And a workspace w1
    And the workspace w1 has the specification s1
    And a feature generator f1
    And the workspace w1 has the feature generator f1
    And the responsiveness of the feature generator f1 is `unresponsive`
    And an item i1
    When the batches service applies the item i1 to the specification s1
    Then the specification service refuses this request
    And the specification service names the feature generator f1

  @r169
  Scenario: A port's operation needs no table in the CLI contract
    Given an operation o1
    And a driven port d1
    And the driven port d1 holds the operation o1
    And no adapter contract holds an operation table of the operation o1
    When the person validates this specification
    Then the specification service completes this request

  @r170
  Scenario: A lifecycle transition that no operation of its own module performs fails the check
    Given a lifecycle l1
    And a module m1
    And the module m1 holds the lifecycle l1
    And a transition t1
    And the lifecycle l1 has the transition t1
    And an operation o1
    And the operation o1 performs the transition t1
    And a module m2
    And the module m2 holds the operation o1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the transition t1

  @r171
  Scenario: the coupling report names the elements one module's model refers to of another's
    Given an element e1
    And a term t1
    And the element e1 refers to the term t1
    And a module m1
    And the module m1 holds the element e1
    And an element e2
    And a module m2
    And the module m2 holds the element e2
    And the term t1 means the element e2
    And a coupling c1
    And the module m2 has the coupling c1
    When the person reports on this shop
    Then the specification service returns the coupling c1
    And the specification service names the element e2

  @r172
  Scenario: the coupling report names the requirements that use another module's words
    Given a capability c1
    And a module m1
    And the module m1 holds the capability c1
    And a requirement r1
    And a term t1
    And the requirement r1 uses the term t1
    And the capability c1 has the requirement r1
    And a module m2
    And the module m2 holds the term t1
    And a coupling c2
    And the module m2 has the coupling c2
    When the person reports on this shop
    Then the specification service returns the coupling c2
    And the coupling c2 holds the requirement r1

  @r173
  Scenario: the coupling report names the Python files of one module that import another module's
    Given a Python file p1
    And a module m1
    And the module m1 holds the Python file p1
    And a Python file p2
    And a module m2
    And the module m2 holds the Python file p2
    And the Python file p1 imports the Python file p2
    And a coupling c1
    And the module m2 has the coupling c1
    When the person reports on this shop
    Then the specification service returns the coupling c1
    And the specification service names the Python file p2

  @r174
  Scenario: the coupling report names the words one module borrows for another module's elements
    Given a word w1
    And a term t1
    And the term t1 has the word w1
    And a module m1
    And the module m1 holds the term t1
    And an element e1
    And a module m2
    And the module m2 holds the element e1
    And the term t1 means the element e1
    And a coupling c1
    And the module m2 has the coupling c1
    When the person reports on this shop
    Then the specification service returns the coupling c1
    And the specification service names the word w1

  @r175
  Scenario: the coupling report holds a word two modules each define for their own elements as a homonym
    Given an element e1
    And a module m1
    And the module m1 holds the element e1
    And a term t1
    And the term t1 means the element e1
    And the module m1 holds the term t1
    And a word w1
    And the term t1 has the word w1
    And an element e2
    And a module m2
    And the module m2 holds the element e2
    And a term t2
    And the term t2 means the element e2
    And the module m2 holds the term t2
    And the term t2 has the word w1
    And a homonym h1
    And a coupling c1
    And the module m2 has the coupling c1
    When the person reports on this shop
    Then the homonym h1 has the word w1
    And the specification service returns the coupling c1
    And the coupling c1 holds the homonym h1

  @r176
  Scenario: A check for an item fails on a core line that uses another module's transition, naming the line and v_m9
    Given a lifecycle l1
    And a module m1
    And the module m1 holds the lifecycle l1
    And a transition t1
    And the lifecycle l1 has the transition t1
    And an operation o1
    And the operation o1 performs the transition t1
    And a module m2
    And the module m2 holds the operation o1
    And a core line c1
    And the core line c1 uses the operation o1
    And an item i1
    And the item i1 holds the core line c1
    When the person validates this specification with the item i1
    Then the specification service fails this check
    And the specification service names the core line c1
    And the specification service names `v_m9`

  @r177
  Scenario: A file with no kind, or a kind its file form does not name, fails the check
    Given a file f1
    And the file f1 does not conform to the kind form
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the file f1

  @r178
  Scenario: A file whose id is not of the type its file form names fails the check
    Given a file f1
    And the file f1 does not conform to the id type form
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the file f1

  @r179
  Scenario: A file that lacks a field its file form requires fails the check
    Given a file f1
    And the file f1 does not conform to the frontmatter form
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the file f1

  @r180
  Scenario: A bounded context of the domain map that addresses no subdomain is named
    Given a bounded context b1
    And the bounded context b1 addresses no subdomain
    And this product holds the bounded context b1
    When the person validates this specification
    Then the specification service names the bounded context b1
    And the specification service completes this request

  @r181
  Scenario: A third-party provider that addresses a core subdomain is named
    Given a third-party provider t1
    And a core subdomain c1
    And the third-party provider t1 addresses the core subdomain c1
    And this product holds the third-party provider t1
    When the person validates this specification
    Then the specification service names the third-party provider t1
    And the specification service completes this request

  @r182
  Scenario: An adapter spec that holds a contract out of the contract form is refused
    Given a contract c1
    And the contract c1 does not conform to the contract form
    And an adapter spec a1
    And the adapter spec a1 holds the contract c1
    When the person validates the adapter spec a1
    Then the specification service fails this check
    And the specification service names the contract c1

  @r183
  Scenario: A specification with an old modules folder is refused, not read
    Given a model file m1
    And an old modules folder o1
    And the old modules folder o1 holds the model file m1
    And this specification has the old modules folder o1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the old modules folder o1

  @r184
  Scenario: A warning a new context expects is named with what clears it
    Given a rule r1
    And the severity of the rule r1 is `warning`
    And a capability c1
    And the capability c1 violates the rule r1
    And a remedy r2
    And the rule r1 has the remedy r2
    When the person validates this specification
    Then the specification service names the rule r1
    And the specification service names the remedy r3
    And the rule r1 has the remedy r3
    And the specification service completes this request

  @r185
  Scenario: A retired capability names the design-decision that retires it
    Given a capability c1
    And the status of the capability c1 is `retired`
    And no design-decision retires the capability c1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the capability c1

  @r186
  Scenario: A retired capability has no live requirement
    Given a capability c1
    And the status of the capability c1 is `retired`
    And a requirement r1
    And the capability c1 has the requirement r1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the requirement r1

  @r187
  Scenario: A capability that replaces a retired one is in the specification
    Given a capability c1
    And this specification does not hold the capability c1
    And a capability c2
    And the capability c1 replaces the capability c2
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the capability c2

  @r188
  Scenario: A retired capability with its design-decision and no live requirement passes the check
    Given a capability c1
    And the status of the capability c1 is `retired`
    And a design-decision d1
    And the design-decision d1 retires the capability c1
    And the capability c1 has no requirement
    When the person validates this specification
    Then the specification service completes this request

  @r189
  Scenario: A domain model element that refers to a kind of the base grammar passes the check
    Given a term t1
    And this base grammar has the term t1
    And an element e1
    And the element e1 refers to the term t1
    When the person validates this specification
    Then the specification service completes this request

  @r190
  Scenario: An element under a domain model object spelled by a kind of the base grammar passes the check
    Given a term t1
    And this base grammar has the term t1
    And an element e2
    And the term t1 spells the element e2
    And an element e1
    And the element e1 belongs to the element e2
    And no term means the element e2
    When the person validates this specification
    Then the specification service completes this request

  @r191
  Scenario: the check reads a frame whose slot names a term whose word begins with a preposition as that term
    Given a frame f1
    And a term t1
    And the term t1 has the frame f1
    And a word w1
    And a term t2
    And the term t2 has the word w1
    And a preposition p1
    And the word w1 begins with the preposition p1
    And a slot s1
    And the slot s1 refers to the term t2
    And the frame f1 has the slot s1
    When the person validates this specification
    Then the specification service completes this request

  @r192
  Scenario: The check names a relation whose phrase is no preposition and that no term means
    Given the domain model `spec/modules/specification.md` holds:
      """
      object note
        relations: counters → note (many)
      """
    And a relation phrase r2
    And the relation phrase r2 stands for no preposition
    And a relation r1
    And the relation r1 has the relation phrase r2
    And no term means the relation r1
    When the person validates this specification
    Then the specification service names the relation r1
    And the specification service completes this request

  @r193
  Scenario: A refusal outcome a reply trigger names by its reason is handled
    Given an operation outcome o2
    And an operation o1
    And the operation o1 has the operation outcome o2
    And a driven port d1
    And the driven port d1 holds the operation o1
    And a core line c1
    And the core line c1 uses `reply-reason`
    And the core line c1 handles the operation outcome o2
    When the person validates this specification
    Then the specification service completes this request

  @r194
  Scenario: A refusal outcome of a reason no reply trigger names is not handled
    Given an operation outcome o2
    And an operation o1
    And the operation o1 has the operation outcome o2
    And a driven port d1
    And the driven port d1 holds the operation o1
    And a core line c1
    And the core line c1 uses `reply-reason`
    And a replied reason r1
    And the operation outcome o2 does not have the replied reason r1
    And the core line c1 has the replied reason r1
    And no core line handles the operation outcome o2
    And no port line excludes the operation outcome o2
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the operation outcome o2

  @r195
  Scenario: A port operation that a core line requests without parameters is requested
    Given an operation o1
    And a driven port d1
    And the driven port d1 holds the operation o1
    And a core line c1
    And the core line c1 uses `response-request`
    And the core line c1 uses the operation o1
    And a response r1
    And the core line c1 has the response r1
    And the response r1 has no parameter
    When the person validates this specification
    Then the specification service completes this request

  @r196
  Scenario: An operation requested only by a response without parameters is requested
    Given a requirement r1
    And the requirement r1 uses `response-request`
    And an operation o1
    And the requirement r1 uses the operation o1
    And a response r2
    And the requirement r1 has the response r2
    And the response r2 has no parameter
    And no requirement governs the operation o1
    When the person validates this specification
    Then the specification service completes this request

  @r199
  Scenario: Two graph declarations of one operation fail the check
    Given a graph declaration g1
    And an operation o1
    And the graph declaration g1 is for the operation o1
    And this specification holds the graph declaration g1
    And a graph declaration g2
    And the graph declaration g2 is for the operation o1
    And this specification holds the graph declaration g2
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the operation o1

  @r200
  Scenario: A graph declaration of an operation no service declares fails the check
    Given a graph declaration g1
    And an operation o1
    And the graph declaration g1 is for the operation o1
    And this specification holds the graph declaration g1
    And no domain model holds the operation o1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the graph declaration g1
    And the specification service names the operation o1

  @r201
  Scenario: An operation a graph declaration's requirement requests with no node binding fails the check
    Given an operation o1
    And the operation o1 has no graph declaration
    And a requirement r1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And no node binding is for the operation o1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the operation o1

  @r202
  Scenario: A node binding of an operation no domain model holds fails the check
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And no domain model holds the operation o1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the node binding n1
    And the specification service names the operation o1

  @r203
  Scenario: A node binding of an operation no graph declaration's requirement requests fails the check
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And no graph declaration holds a requirement that requests the operation o1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the node binding n1

  @r204
  Scenario: An aggregate that holds an element no domain model holds fails the check
    Given an element e1
    And no domain model holds the element e1
    And an aggregate a1
    And the aggregate a1 holds the element e1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the aggregate a1
    And the specification service names the element e1

  @r205
  Scenario: An element two aggregates hold fails the check
    Given an element e1
    And an aggregate a1
    And the aggregate a1 holds the element e1
    And an aggregate a2
    And the aggregate a2 holds the element e1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the element e1

  @r206
  Scenario: A use case of an operation no domain model holds fails the check
    Given a use case u1
    And an operation o1
    And the use case u1 is for the operation o1
    And this specification holds the use case u1
    And no domain model holds the operation o1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the use case u1
    And the specification service names the operation o1

  @r207
  Scenario: Two use cases of one operation fail the check
    Given a use case u1
    And an operation o1
    And the use case u1 is for the operation o1
    And this specification holds the use case u1
    And a use case u2
    And the use case u2 is for the operation o1
    And this specification holds the use case u2
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the operation o1

  @r208
  Scenario: A use case that adds an element no aggregate holds fails the check
    Given an element e1
    And no aggregate holds the element e1
    And a use case u1
    And the use case u1 adds the element e1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the use case u1
    And the specification service names the element e1

  @r209
  Scenario: A use case that removes an element no aggregate holds fails the check
    Given an element e1
    And no aggregate holds the element e1
    And a use case u1
    And the use case u1 removes the element e1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the use case u1
    And the specification service names the element e1

  @r210
  Scenario: A use case that adds a part of an aggregate passes the check
    Given a use case u1
    And an element e1
    And the use case u1 adds the element e1
    And an aggregate a1
    And the aggregate a1 holds the element e1
    When the person validates this specification
    Then the specification service completes this request

  @r211
  Scenario: An aggregate named after no object of the domain model fails the check
    Given a root r1
    And an aggregate a1
    And the aggregate a1 has the root r1
    And no domain model holds the root r1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the aggregate a1

  @r212
  Scenario: A requirement that restates one an aggregate's structure gives fails the check
    Given a requirement r1
    And a derived requirement d1
    And the requirement r1 restates the derived requirement d1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the requirement r1
    And the specification service names the derived requirement d1

  @r213
  Scenario: A derived requirement that does not parse fails the check
    Given a derived requirement d1
    And the derived requirement d1 has no parse
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the derived requirement d1

  @r214
  Scenario: A refusal reason a derived requirement gives needs no requirement of its own
    Given a derived requirement d1
    And a reason r1
    And the derived requirement d1 gives the reason r1
    When the person validates this specification
    Then the specification service completes this request

  @r215
  Scenario: A relation marked derived passes the check
    Given a use case u1
    And an element e1
    And the use case u1 removes the element e1
    And an aggregate a1
    And the aggregate a1 holds the element e1
    And the element e1 reaches the element e1
    When the person validates this specification
    Then the specification service completes this request

  @r216
  Scenario: A scenario of a derived requirement passes the check
    Given a scenario s1
    And a feature f1
    And the feature f1 has the scenario s1
    And a derived requirement d1
    And the derived requirement d1 has the scenario s1
    When the person validates this specification
    Then the specification service completes this request

  @r218
  Scenario: A context request asked of this bounded context on its thread cites its thread as its origin
    Given the context request `.shop/requests/q1.md` holds:
      """
      ---
      id: request/missingmass.io/shopsystem/shopsystem-bdd/q1
      kind: request
      asker: bounded-context/example.org/asker
      upstream: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
      issue: https://github.com/example/upstream/issues/1
      asked_as: request/example.org/asker/q4
      status: open
      turn: upstream
      ---
      """
    And a context request c1
    And the context request c1 addresses this bounded context
    And the context request c1 does not originate from this bounded context
    And a thread t1
    And the context request c1 has the thread t1
    And a context request c2
    And the context request c2 violates `v17`
    When the person validates this specification
    Then the specification service does not return the context request c2

  @r219
  Scenario: A resolution of a context request this bounded context asked of an upstream names the upstream's requirement
    Given the context request `.shop/requests/q1.md` holds:
      """
      ---
      id: request/missingmass.io/shopsystem/shopsystem-bdd/q1
      kind: request
      asker: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
      upstream: bounded-context/example.org/upstream
      issue: https://github.com/example/upstream/issues/1
      status: delivered
      turn: asker
      ---
      # A line the upstream holds
      ## Lines
      1. The upstream keeps a note.
      ## Resolution
      1. notes#r33 d9fe355007022f1b9113545420f17e4d65866421
      """
    And a context request c1
    And the context request c1 originates from this bounded context
    And a bounded context b1
    And the context request c1 addresses the bounded context b1
    And a context request c2
    And the context request c2 violates `v3`
    When the person validates this specification
    Then the specification service does not return the context request c2

  @r220
  Scenario: A context request with a job-thread does not violate v17
    Given a job-thread j1
    And a context request c1
    And the context request c1 has the job-thread j1
    And a context request c2
    And the context request c2 violates `v17`
    When the person validates this specification
    Then the specification service does not return the context request c2

  @r221
  Scenario: A context request the product asked of this bounded context on its thread cites its thread as its origin
    Given the context request `.shop/requests/q1.md` holds:
      """
      ---
      id: request/missingmass.io/shopsystem/shopsystem-bdd/q1
      kind: request
      asker: product/example.org/notes
      upstream: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
      issue: https://github.com/example/upstream/issues/1
      asked_as: request/example.org/notes/q4
      status: open
      turn: upstream
      ---
      """
    And a context request c1
    And the context request c1 addresses this bounded context
    And the context request c1 originates from no bounded context
    And a thread t1
    And the context request c1 has the thread t1
    And a context request c2
    And the context request c2 violates `v17`
    When the person validates this specification
    Then the specification service does not return the context request c2

  @r222
  Scenario: A record about an initiative of the old system passes v10c
    Given a record r1
    And an initiative i1
    And the record r1 concerns the initiative i1
    And a record r2
    And the record r2 violates `v10c`
    When the person validates this specification
    Then the specification service does not return the record r2

  @r223
  Scenario: An observation about an initiative of the old system passes v10c
    Given an observation o1
    And an initiative i1
    And the observation o1 concerns the initiative i1
    And an observation o2
    And the observation o2 violates `v10c`
    When the person validates this specification
    Then the specification service does not return the observation o2

  @r224
  Scenario: the check fails a capability with no language, naming its recodification in an item
    Given a capability c1
    And the capability c1 has no language
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the capability c1

  @r225
  Scenario: In a bounded context with no command line, an operation needs no table in a CLI adapter contract
    Given the cli of this bounded context is `absent`
    And an operation o1
    And this domain model holds the operation o1
    And no adapter contract holds an operation table of the operation o1
    When the person validates this specification
    Then the specification service completes this request

  @r227
  Scenario: A definition that only says where a file lives is a warning
    Given a location definition l1
    And a term t1
    And the term t1 has the location definition l1
    When the person validates this specification
    Then the specification service names the term t1
    And the specification service completes this request

  @r228
  Scenario: A definition naming an id form no file of its kind has is a warning
    Given a definition d1
    And a term t1
    And the term t1 has the definition d1
    And an id form i1
    And the definition d1 uses the id form i1
    And no id follows the id form i1
    When the person validates this specification
    Then the specification service names the term t1
    And the specification service names the id form i1
    And the specification service completes this request

  @r229
  Scenario: A term a design-decision revises whose entry was not written again after it is a warning
    Given a design-decision d1
    And a term t1
    And the design-decision d1 revises the term t1
    And the term t1 predates the design-decision d1
    When the person validates this specification
    Then the specification service names the term t1
    And the specification service names the design-decision d1
    And the specification service completes this request

  @r230
  Scenario: An object of the domain model that no noun, proper noun or imported pack's noun names is a warning
    Given a model object m1
    And this domain model holds the model object m1
    And no term means the model object m1
    And this bounded context imports no pack
    When the person validates this specification
    Then the specification service names the model object m1
    And the specification service completes this request

  @r231
  Scenario: A relation row declared twice on one model object fails the check
    Given the domain model `spec/modules/specification.md` holds:
      """
      object conversation
      object mailbox
        relations: holds → conversation (many)
        relations: holds → conversation (many)
      """
    And a relation row r1
    And the relation row r1 violates `v_t10`
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the relation row r1

  @r239
  Scenario: the check refuses a capability still in requirement groups, naming `migrate upgrade`
    Given a requirement group r1
    And a capability c1
    And the capability c1 has the requirement group r1
    When the person validates this specification with the capability c1
    Then the specification service refuses this request
    And the specification service names the capability c1

  @r240
  Scenario: A capability whose requirement serves a job is not unserved
    Given a job j1
    And this bounded context has the job j1
    And a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 serves the job j1
    And a capability c2
    And the capability c2 violates `w_unserved_cap`
    When the person validates this specification
    Then the specification service does not return the capability c2

  @r241
  Scenario: A job a requirement here serves that the product assigns to another bounded context fails the check
    Given a requirement r1
    And a job j1
    And the requirement r1 serves the job j1
    And this bounded context has the job j1
    And a bounded context b1
    And the bounded context b1 holds the job j1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the job j1

  @r242
  Scenario: A job assigned here that no requirement serves is named
    Given a job j1
    And this bounded context holds the job j1
    And no requirement serves the job j1
    When the person validates this specification
    Then the specification service names the job j1
    And the specification service completes this request

  @r243
  Scenario: A guarantees capability contributes to the jobs a requirement serves
    Given a job j1
    And this bounded context has the job j1
    And a requirement r1
    And the requirement r1 serves the job j1
    And a capability c1
    And the group of the capability c1 is `guarantees`
    And a capability c2
    And the capability c2 violates `w_unserved_cap`
    When the person validates this specification
    Then the specification service does not return the capability c2

  @r244
  Scenario: A job an item's requirement serves is not unserved in a check for the item
    Given a job j1
    And this bounded context holds the job j1
    And a requirement r1
    And the requirement r1 serves the job j1
    And an item i1
    And the item i1 holds the requirement r1
    And a job j2
    And the job j2 violates `w_unserved_job`
    When the person validates this specification with the item i1
    Then the specification service does not return the job j2

  @r245
  Scenario: A check for an item reports no requirement of the item without a scenario
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a requirement r2
    And the requirement r2 violates `v_s3`
    When the person validates this specification with the item i1
    Then the specification service does not return the requirement r2

  @r246
  Scenario: A scenario of neither a requirement nor a derived requirement fails the check
    Given a scenario s1
    And no requirement has the scenario s1
    And a feature f1
    And the feature f1 has the scenario s1
    And no derived requirement has the scenario s1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the scenario s1

  @r247
  Scenario: A capability of requirements that break no rule passes the check
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And no thing violates a rule
    When the person validates this specification
    Then the specification service returns `0 violations`
    And the specification service completes this request

  @r248
  Scenario: A scenario that names no requirement fails the check, naming the scenario and v_s1
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a feature f1
    And the capability c1 has the feature f1
    And a scenario s1
    And the feature f1 has the scenario s1
    And the scenario s1 refers to no requirement id
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the scenario s1
    And the specification service names `v_s1`

  @r249
  Scenario: A scenario generated from more than one requirement fails the check, naming the scenario and v_s2
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a feature f1
    And the capability c1 has the feature f1
    And a scenario s1
    And the feature f1 has the scenario s1
    And a requirement id r2
    And the scenario s1 refers to the requirement id r2
    And a requirement id r3
    And the scenario s1 refers to the requirement id r3
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the scenario s1
    And the specification service names `v_s2`

  @r250
  Scenario: A requirement with no scenario fails the check, naming the requirement and v_s3
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And no scenario refers to a requirement id of the requirement r1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the requirement r1
    And the specification service names `v_s3`

  @r251
  Scenario: A requirement is not held against v_s4
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a requirement r2
    And the requirement r2 violates `v_s4`
    When the person validates this specification
    Then the specification service does not return the requirement r2

  @r252
  Scenario: A requirement that joins an operation with no graph declaration fails the check, naming the requirement, the operation and v_graph_undeclared
    Given an operation o1
    And the operation o1 has no graph declaration
    And a requirement r1
    And the requirement r1 joins the operation o1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the requirement r1
    And the specification service names the operation o1
    And the specification service names `v_graph_undeclared`

  @r253
  Scenario: A catalogue entry that names an item neither delivered nor in a batch fails the check
    Given a catalogue entry c1
    And an item i1
    And the catalogue entry c1 mentions the item i1
    And the status of the item i1 is not `delivered`
    And the status of the item i1 is not `in-batch`
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the catalogue entry c1
    And the specification service names the item i1

  @r254
  Scenario: A catalogue entry that names an item in a batch is not named by the check
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a catalogue entry c1
    And the catalogue entry c1 mentions the item i1
    When the person validates this specification
    Then the specification service does not name the catalogue entry c1

  @r258
  Scenario: A requirement that uses an interface word the domain model does not declare is a warning
    Given an interface word i1
    And this interface word list holds the interface word i1
    And the interface word i1 spells no element
    And a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses the interface word i1
    And the capability c1 does not specify the pages service
    And an interface word i2
    And an element e1
    And the interface word i2 spells the element e1
    When the person validates this specification
    Then the specification service names the requirement r1
    And the specification service names the interface word i1
    And the specification service does not name the interface word i2
    And the specification service completes this request

  @r259
  Scenario: A check for an item names each requirement of the item that uses an interface word the domain model does not declare
    Given an interface word i1
    And this interface word list holds the interface word i1
    And the interface word i1 spells no element
    And a requirement r1
    And the requirement r1 uses the interface word i1
    And an item i2
    And the item i2 holds the requirement r1
    And no capability specifies the pages service
    And an interface word i3
    And an element e1
    And the interface word i3 spells the element e1
    When the person validates this specification with the item i2
    Then the specification service names the requirement r1
    And the specification service names the interface word i1
    And the specification service does not name the interface word i3
    And the specification service completes this request

  @r260
  Scenario: The requirements of the pages capability that use an interface word the domain model does not declare are given as one count
    Given a capability c1
    And the capability c1 specifies the pages service
    And an interface word i1
    And this interface word list holds the interface word i1
    And a requirement r1
    And the capability c1 has the requirement r1
    And the requirement r1 borrows the interface word i1
    And a requirement r2
    And an interface word i2
    And the capability c1 has the requirement r2
    And the requirement r2 borrows the interface word i2
    And a requirement r3
    And an interface word i3
    And the capability c1 has the requirement r3
    And the requirement r3 borrows the interface word i3
    When the person validates this specification
    Then the specification service returns the number of requirements of the capability c1 that borrow the interface word i4
    And the specification service does not name the requirement r1
    And the specification service completes this request

  @r261
  Scenario: A refusal reason of an operation a graph's node runs that no routing decision takes and no run ending names fails the check, naming the operation and the reason
    Given a requirement r1
    And an operation o1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a node binding n1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And a replied reason r2
    And an operation outcome o2
    And the operation outcome o2 has the replied reason r2
    And the operation o1 has the operation outcome o2
    And no routing decision of the graph declaration g1 takes the operation outcome o2
    And no run ending of the node binding n1 is for the replied reason r2
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the operation o1
    And the specification service names the replied reason r2

  @r262
  Scenario: A refusal reason named as one that ends the run by intent, with why, is not named by the check
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And a replied reason r1
    And an operation outcome o2
    And the operation outcome o2 has the replied reason r1
    And the operation o1 has the operation outcome o2
    And a run ending r2
    And the run ending r2 is for the replied reason r1
    And the node binding n1 has the run ending r2
    And an ending rationale e1
    And the run ending r2 has the ending rationale e1
    When the person validates this specification
    Then the specification service does not name the replied reason r1

  @r263
  Scenario: A refusal reason named as one that ends the run with no why fails the check, naming the operation and the reason
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And a run ending r1
    And a replied reason r2
    And the run ending r1 is for the replied reason r2
    And the node binding n1 has the run ending r1
    And the run ending r1 has no ending rationale
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the operation o1
    And the specification service names the replied reason r2

  @r264
  Scenario: A use case that reads an element passes the check
    Given a use case u1
    And an element e1
    And the use case u1 reads the element e1
    When the person validates this specification
    Then the specification service completes this request

  @r265
  Scenario: A requirement that restates one a query's operation gives fails the check
    Given a use case u1
    And an element e1
    And the use case u1 reads the element e1
    And a derived requirement d1
    And the use case u1 has the derived requirement d1
    And a requirement r1
    And the requirement r1 restates the derived requirement d1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the requirement r1
    And the specification service names the derived requirement d1

  @r266
  Scenario: A requirement marked is taken out of the unbuilt ones of its capability
    Given a requirement r1
    And the progress of the requirement r1 is `unbuilt`
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    And a session s1
    When the session s1 marks the requirement id r2
    Then the specification service sets the progress of the requirement r1 to `built`

  @r267
  Scenario: Marking a requirement that is built already is refused
    Given a requirement r1
    And the progress of the requirement r1 is `built`
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    And a session s1
    When the session s1 marks the requirement id r2
    Then the specification service refuses this request
    And the specification service names the requirement id r2

  @r268
  Scenario: Marking a requirement id that no requirement has is refused
    Given a requirement id r1
    And no requirement has the requirement id r1
    And a session s1
    When the session s1 marks the requirement id r1
    Then the specification service refuses this request
    And the specification service names the requirement id r1
