---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/checking
kind: capability
title: Checking
narrator: the person
group: service
module: specification
specifies: service specification: check, consult, renew, inventory, translate
language: codified-2
retired: [g4, r4, g5, r5, g6, r6, g7, r7, g8, r8, g9, r9, g10, r10, g11, r11, g12, r12, g13, r13, g14, r14, g15, r15, g16, r16, g17, r17, g25, r25, g31, r31, g34, r34, g37, r37, g40, r40, g42, r42, g43, r43, g45, r45, g56, r56, g94, r94, g91, r91, g100, r100, g144, r144, g69, r69, g101, r101, g145, r145, g146, r146, g147, r147, g149, r149, g148, r148, g166, r166, g28, r28, g226, r226, r233, r110, r123, r115, r122, r152, r153, r217, r232, r234, r235, r236, r237, r238, r197, r57, r256, r257, r255]
unbuilt: [r266, r267, r268]
---

# Checking

## Purpose
This specification checked as a whole: its rules, the catalogue of the rules, the file forms it keeps and the facts the
checks read.

## Behaviour

### [r1] `model rules` prints every rule
When the person consults the rule catalogue, the specification service shall return every rule and complete the request.
Restates: design-model-check#r65@0.29.

### [r2] `model forms` lists every file form
When the person inventories this specification, the specification service shall return every file form and complete the request.

### [r3] the check exits successfully when nothing violates a rule
While nothing violates a rule, when the person validates this specification, the specification service shall return `0 violations` and complete the request.
Restates: design-model-check#r1@0.29.

### [r18] A request not of the form `work request` writes
While a request does not conform to the request form, if the person validates this specification, then the specification service shall fail the check and name the request.
Restates: design-model-check#r112@0.29.

### [r19] A scenario that names a requirement its capability does not have
While a scenario refers to a requirement id that the capability of the scenario does not hold, if the person validates this specification, then the specification service shall fail the check and name the scenario.
Restates: design-model-check#r9@0.29.

### [r20] A capability with no capability id
While a capability does not conform to the capability id form, if the person validates this specification, then the specification service shall fail the check and name the capability.
Restates: design-model-check#r25@0.29.

### [r21] A capability with no Behaviour section
While a capability has no section whose heading is `Behaviour`, if the person validates this specification, then the specification service shall fail the check and name the capability.
Restates: design-model-check#r25@0.29.

### [r22] A feature file of no capability
While a feature does not conform to the feature form, if the person validates this specification, then the specification service shall fail the check and name the feature.
Restates: design-model-check#r26@0.29.

### [r23] A glossary bullet in no form of a term entry
While a term does not conform to the entry form, if the person validates this specification, then the specification service shall fail the check and name the term.
Restates: design-model-check#r48@0.29, design-model-check#r49@0.29.

### [r24] A repository not on the final layout
While this bounded context does not conform to the final layout, if the person validates this specification, then the specification service shall fail the check and name `scripts/migrate`.
Restates: design-model-check#r61@0.29.

### [r26] A context with no job has no unserved capability
While this bounded context has no job, when the person validates this specification, the specification service shall return no capability that violates `w_unserved_cap`.
Restates: design-model-check#r111@0.29.

### [r27] the check tries again under an interpreter that has clingo
While this interpreter does not import `clingo` and another interpreter imports `clingo`, when the person validates this specification, the specification service shall return `0 violations`.
Restates: design-model-check#r55@0.29.

### [r29] `model facts` prints the facts
When the person translates this specification, the specification service shall return every fact of this bounded context.
Restates: design-model-check#r13@0.29.

### [r30] the check refuses a verb with no frame
While a verb has no frame, if the person validates this specification, then the specification service shall fail the check and name the verb.

### [r32] the check refuses a term with no part of speech
While a term has no part of speech, if the person validates this specification, then the specification service shall fail the check and name the term.

### [r33] the check reads a frame with a preposition
While a frame of a term has a preposition, when the person validates this specification, the specification service shall complete the request.

### [r35] `model rules --write` writes the rule catalogue
When the person renews the rule catalogue, the specification service shall keep a rule catalogue and complete the request.

### [r36] `model rules --check` refuses a catalogue that lacks a catalogue entry
While a rule has a catalogue entry that a rule catalogue does not hold, if the person renews the rule catalogue with the audit, then the specification service shall fail the check, name the rule catalogue and change no file.

### [r38] the check passes a verb with two frames
While a term has more than one frame, when the person validates this specification, the specification service shall complete the request.

### [r39] the check passes a verb with two senses told apart by kinds
While a term has more than one sense, when the person validates this specification, the specification service shall complete the request.

### [r41] `model lexicon` shows the terms of the imported packs
While this bounded context imports a pack, when the person looks up the pack, the language service shall return every term of the pack and complete the request.

### [r44] the check passes a term marked Redefines:
While a term redefines a pack, when the person validates this specification, the specification service shall complete the request.

### [r46] the check refuses a capability in the old language, naming `migrate upgrade`
If the person validates this specification with a capability whose language is `codified-1`, then the specification service shall refuse the request and name the capability.

### [r47] `model forms --check` refuses a file form written by hand
While the writer of a file form is `hand`, when the person inventories this specification with the audit, the specification service shall fail the check and name the file form.

### [r48] Each operation of an adapter contract is given the requirements that govern it
While a requirement governs an operation that an adapter contract holds, when the person annotates the adapter contract, the specification service shall keep an adapter contract that holds an operation that holds the requirement and complete the request.

### [r49] An operation missing a requirement that governs it fails the check
While a requirement governs an operation that an adapter contract holds and the operation does not hold the requirement, if the person validates this specification, then the specification service shall fail the check and name the operation and the requirement.

### [r50] An operation holding a requirement that no longer governs it fails the check
While an adapter contract holds an operation and the operation holds a requirement and the requirement does not govern the operation, if the person validates this specification, then the specification service shall fail the check and name the operation and the requirement.

### [r51] A stale adapter contract fails the audit
While a requirement governs an operation that an adapter contract holds and the operation does not hold the requirement, if the person annotates the adapter contract with the audit, then the specification service shall fail the check, name the adapter contract and change no file.

### [r52] A violation of a rule fails the check under the rule's code
While a capability violates a rule whose severity is `error`, if the person validates this specification, then the specification service shall fail the check and name the rule.

### [r53] A warning is named and the check passes
While a capability violates a rule whose severity is `warning` and nothing violates a rule whose severity is `error`, when the person validates this specification, the specification service shall name the rule and complete the request.

### [r54] A requirement that uses a rule the rule catalogue does not define fails the check
While a requirement uses a rule that has no catalogue entry, if the person validates this specification, then the specification service shall fail the check and name the rule.

### [r55] A catalogue entry with no purpose fails the check
While a catalogue entry has no purpose, if the person validates this specification, then the specification service shall fail the check and name the catalogue entry.

### [r58] A catalogue entry that names neither an item nor a release fails the check
While a catalogue entry mentions no item and the catalogue entry mentions no release, if the person validates this specification, then the specification service shall fail the check and name the catalogue entry.

### [r59] `spec catalogue entry` writes a catalogue entry's purpose
When the person describes a catalogue entry with a purpose, the specification service shall keep a catalogue entry that has the purpose and complete the request.

### [r60] `spec catalogue entry` writes the item a catalogue entry came by
When the person describes a catalogue entry with an item, the specification service shall keep a catalogue entry that mentions the item and complete the request.

### [r61] `spec catalogue entry` refuses an entry of no rule and no construct
If the person describes a catalogue entry in the rule catalogue that no rule has, then the specification service shall refuse the request and name the catalogue entry.

### [r62] `spec catalogue entry` refuses a construct catalogue entry of no construct
If the person describes a catalogue entry in the construct catalogue that no construct has, then the specification service shall refuse the request and name the catalogue entry.

### [r63] the check passes an attribute with two senses told apart by kinds
While a term whose part of speech is `attribute` has more than one sense, when the person validates this specification, the specification service shall complete the request.

### [r64] A contract is prepared in the contract form
When the person prepares a contract, the specification service shall return a contract that conforms to the contract form and change nothing.

### [r65] A contract holds the requirements that govern its operations
While a requirement governs an operation, when the person prepares a contract, the specification service shall return a contract that holds the requirement.

### [r66] A contract holds the properties of its operations
While an operation has a property, when the person prepares a contract, the specification service shall return a contract that holds the property.

### [r67] A property that refers to no operation is refused
While a property refers to an operation that does not exist, if the person validates this specification, then the specification service shall fail the check and name the property.

### [r70] A port line relied on by a line that does not exist is refused
While a requirement supports a requirement id that no requirement has, if the person validates this specification, then the specification service shall fail the check and name the requirement id.

### [r71] An operation requested only by a response is requested
While a requirement uses `response-request` and the requirement uses an operation and no requirement governs the operation, when the person validates this specification, the specification service shall complete the request.

### [r72] A line triggered on the refusal of a response's request states its reasons
While a requirement uses `response-request` and the requirement uses an operation and another requirement has a trigger that uses a refusal and the operation, when the person validates this specification, the specification service shall complete the request.

### [r73] A contract published keeps the specification at a version
When the person publishes a contract with the `1.2.0` version, the specification service shall keep a contract that has the `1.2.0` version.

### [r74] A later contract supersedes every published one
When the person publishes a contract with the `1.3.0` version, the specification service shall set the status of every contract whose status is `published` to `superseded`.

### [r75] A contract at a version already published is refused
While a contract has the `1.2.0` version, if the person publishes a contract with the `1.2.0` version, then the specification service shall refuse the request and name the version.

### [r76] A contract is refused while a requirement is out of the language
While a requirement does not conform to the language reference, if the person publishes a contract, then the specification service shall refuse the request and name the requirement.

### [r77] A contract published holds the requirements and the terms
When the person publishes a contract, the specification service shall keep a contract whose status is `published` and keep every requirement and every term in the contract.

### [r78] A downstream context fetches the published contract without a context request
When a downstream context fetches a contract, the specification service shall return the contract whose status is `published` and change nothing.

### [r79] A contract fetched at a version never published is refused
While no contract has the `2.0.0` version, if a downstream context fetches a contract with the `2.0.0` version, then the specification service shall refuse the request and name the version.

### [r80] A downstream context fetches a contract at a version
When a downstream context fetches a contract with the `1.2.0` version, the specification service shall return the contract that has the `1.2.0` version.

### [r81] A contract obtained from an upstream is kept
When the person obtains a contract from a bounded context, the specification service shall keep the contract and keep no context request.

### [r82] A contract is not obtained from a bounded context that has no contract
If the person obtains a contract from a bounded context that has no contract, then the specification service shall refuse the request and name the bounded context.

### [r83] A contract at a version that is not a version is refused
If the person publishes a contract with a version that does not conform to the version form, then the specification service shall refuse the request and name the version and the `version not in the version form` reason.

### [r87] An adapter spec with its adapter decisions and its providers' contracts is valid
While an adapter spec holds an adapter decision and the adapter spec holds a contract of a provider of the adapter spec, when the person validates the adapter spec, the specification service shall complete the request.

### [r84] An adapter spec whose id is out of the adapter spec id form is refused
While the id of an adapter spec does not conform to the adapter spec id form, if the person validates the adapter spec, then the specification service shall fail the check and name the id.

### [r85] An adapter spec that realises a line that does not exist is refused
While an adapter spec realises a requirement id that no requirement has, if the person validates the adapter spec, then the specification service shall fail the check and name the requirement id.

### [r86] An adapter spec that holds no contract of its provider is refused
While a provider of an adapter spec has no contract that the adapter spec holds, if the person validates the adapter spec, then the specification service shall fail the check and name the provider.

### [r88] A contract is not obtained by an id out of the context id form
If the person obtains a contract from a bounded context whose id does not conform to the context id form, then the specification service shall refuse the request and name the id and the `id not in the context id form` reason.

### [r89] A bounded context that cannot be reached is not reported as having no contract
If the person obtains a contract from a bounded context whose availability is `unreachable`, then the specification service shall refuse the request and name the bounded context and the `bounded context unreachable` reason.

### [r90] A contract obtained keeps every other bounded context's contract as it was
While a bounded context has a contract, when the person obtains a contract from another bounded context, the specification service shall keep the contract and change no contract of a bounded context.

### [r92] An adapter spec whose id does not match its own name is refused
While the id of an adapter spec does not match the adapter spec, if the person validates the adapter spec, then the specification service shall fail the check and name the id.

### [r93] A provider's version that is not a version is refused
While a provider of an adapter spec has a version that does not conform to the version form, if the person validates the adapter spec, then the specification service shall fail the check and name the version.

### [r95] A port operation that no core line requests is refused
While a driven port holds an operation and no core line that uses `response-request` uses the operation, if the person validates this specification, then the specification service shall fail the check and name the operation.

### [r96] A port outcome that no core line handles and no port line excludes is refused
While a driven port holds an operation that has an operation outcome and no core line handles the operation outcome and no port line excludes the operation outcome, if the person validates this specification, then the specification service shall fail the check and name the operation outcome.

### [r97] A port line relied on by a core line that does not request its operation is refused
While a port line that governs an operation supports a requirement id and no core line that has the requirement id uses the operation, if the person validates this specification, then the specification service shall fail the check and name the requirement id.

### [r98] A port line that no core line relies on is refused
While a port line governs an operation and no core line relies on the port line, if the person validates this specification, then the specification service shall fail the check and name the port line.

### [r99] A port line that excludes an unhandled outcome needs no citation of its core lines
While a core line that uses `response-request` uses an operation and a port line that governs the operation supports no requirement id and the port line excludes an operation outcome that no core line handles, when the person validates this specification, the specification service shall complete the request.

### [r102] A bounded context that fails to answer is not reported as unreachable
If the person obtains a contract from a bounded context whose health is `failing`, then the specification service shall refuse the request and name the bounded context and the `bounded context failing` reason.

### [r103] A contract of an available provider in the context id form is obtained only for an adapter spec of the provider
While the id of a provider conforms to the context id form and the provider is `available`, if the person obtains a contract from the provider that no adapter spec has, then the specification service shall refuse the request and name the provider and the `no adapter spec has the provider` reason.

### [r104] A domain model whose element refers to a term of an imported pack passes the check
While this bounded context imports a pack and the pack has a term and an element refers to the term, when the person validates this specification, the specification service shall complete the request.

### [r105] The base pack shows its terms
While this bounded context imports the `base` pack, when the person looks up the pack, the language service shall return every term of the pack and complete the request.

### [r106] A line of an adapter spec reads a term of its provider's contract
While an adapter spec holds a contract and a requirement of the adapter spec uses a term that the contract holds, when the person validates the adapter spec, the specification service shall complete the request.

### [r107] A provider's term that clashes with another term is read under its new word
While an adapter spec holds a contract that holds a term and the term clashes with another term and the adapter spec renames the term, when the person validates the adapter spec, the specification service shall complete the request.

### [r108] A provider's term that clashes with another term and is not renamed is refused
While an adapter spec holds a contract that holds a term and the term clashes with another term and the adapter spec does not rename the term, if the person validates the adapter spec, then the specification service shall fail the check and name the term.

### [r109] An assumed description whose line has no scenario is refused
While an adapter spec holds an assumed description that holds a requirement id that no scenario refers to, if the person validates the adapter spec, then the specification service shall fail the check and name the requirement id.

### [r111] An operation requested only by a response's request with no parameter is requested
While a requirement has a response that uses an operation and no parameter and no requirement governs the operation, when the person validates this specification, the specification service shall complete the request.

### [r112] A transition that only a forbidden set reaches is named as a transition no line causes
While a lifecycle has a transition and a requirement that forbids an act uses `set-attribute` and the transition and no operation performs the transition, when the person validates this specification, the specification service shall name the transition and complete the request.

### [r113] A domain model object spelled by an imported pack's term reads as the term's kind
While this bounded context imports a pack and the pack has a term and the term spells an element and no term means the element and another element refers to the term, when the person validates this specification, the specification service shall complete the request.

### [r114] A job of the product that no bounded context holds is named
While this product holds a job and no bounded context holds the job, when the person validates this specification, the specification service shall name the job and complete the request.

### [r116] A product actor of a job whose actor here triggers no line of the job's trace is named
While this bounded context holds a job and an agent plays a product actor of the job and the agent triggers no requirement that the job reaches, when the person validates this specification, the specification service shall name the product actor and complete the request.

### [r117] A job whose needs close a cycle fails the check
While this product holds a job and the job needs a need that depends on the job, if the person validates this specification, then the specification service shall fail the check and name the need.

### [r118] A subdomain that no bounded context addresses is named
While this product holds a subdomain and no bounded context addresses the subdomain, when the person validates this specification, the specification service shall name the subdomain and complete the request.

### [r119] A subdomain of a job that the job's trace reaches no bounded context of is named
While this bounded context holds a job and a subdomain serves the job and the job reaches no bounded context that addresses the subdomain, when the person validates this specification, the specification service shall name the subdomain and complete the request.

### [r120] A capability a job's trace reaches contributes to the job
While this bounded context has a job and the job reaches a capability, when the person validates this specification, the specification service shall return no capability that violates `w_unserved_cap`.

### [r121] A capability that has a port line contributes to the jobs it serves through the port
While this bounded context has a job and a capability has a port line, when the person validates this specification, the specification service shall return no capability that violates `w_unserved_cap`.

### [r124] A product not of the product form is named by the check, which completes
While this product does not conform to the product form, when the person validates this specification, the specification service shall name this product and complete the request.

### [r125] A port outcome a reply trigger is on is handled
While a driven port holds an operation that has an operation outcome and a core line that uses `reply-trigger` handles the operation outcome, when the person validates this specification, the specification service shall complete the request.

### [r127] A contract published is deposited in the contract registry at its version
When the person publishes a contract with a version, the specification service shall deposit the contract with the version.

### [r131] A contract fetched is retrieved from the contract registry at its version
When a downstream context fetches a contract with a version, the specification service shall retrieve the contract with the version.

### [r126] A contract obtained is retrieved from the contract registry for its bounded context and version
When the person obtains a contract from a bounded context with a version, the specification service shall retrieve the contract with the bounded context and the version.

### [r128] A deposit the contract registry completes publishes the contract
When the contract registry service completes the request to deposit a contract, the specification service shall keep the contract.

### [r129] A contract the contract registry returns is returned to whoever asked for it
When the contract registry service returns the request to retrieve a contract, the specification service shall return the contract.

### [r130] A retrieval the contract registry refuses names the version and changes nothing
When the contract registry service refuses the request to retrieve a contract, the specification service shall name the version of the contract and change nothing.

### [r132] Obtaining from a bounded context outside the shop that no upstream entry identifies is refused naming it
While a bounded context is not in the shop, if the person obtains a contract from the bounded context that no upstream entry identifies, then the specification service shall refuse the request and name the bounded context and the `bounded context not an upstream` reason.

### [r133] Obtaining from a failing provider that no adapter spec has is refused naming the provider
While the health of a provider is `failing`, if the person obtains a contract from the provider that no adapter spec has, then the specification service shall refuse the request and name the provider and the `bounded context failing` reason.

### [r134] A deposit the contract registry refuses names the version and changes nothing
When the contract registry service refuses the request to deposit a contract, the specification service shall name the version of the contract and change nothing.

### [r135] A provider operation an adapter spec uses that no held contract declares
While an adapter spec realises the requirement id of a port line that governs an operation and the operation uses another operation and the adapter spec holds no contract that holds the operation, if the person validates the adapter spec, then the specification service shall fail the check and name the operation.

### [r136] A port operation of an adapter spec that uses no provider operation
While an adapter spec realises the requirement id of a port line that governs an operation and the operation uses no operation, if the person validates the adapter spec, then the specification service shall fail the check and name the operation.

### [r137] An obtained contract is registered with the contract registry for each adapter spec of its provider
While an adapter spec has a provider, when the person obtains a contract from the provider, the specification service shall register the contract for the adapter spec with the provider.

### [r138] An obtained contract is registered at the version its adapter spec pins, not a later one
While an adapter spec has a provider and the provider has the `1.2.0` version and the provider has a contract that has the `1.3.0` version, when the person obtains a contract from the provider, the specification service shall register the contract for the adapter spec with the provider and the `1.2.0` version.

### [r139] A registration the contract registry completes keeps the obtained contract
When the contract registry service completes the request to register a contract for an adapter spec, the specification service shall keep the contract.

### [r140] A registration the contract registry refuses names the adapter spec and changes nothing
When the contract registry service refuses the request to register a contract for an adapter spec, the specification service shall name the adapter spec and change nothing.

### [r141] Obtaining from a bounded context whose upstream entry holds no shared store is refused as unreachable
While an upstream entry identifies a bounded context and the upstream entry holds no shared store, if the person obtains a contract from the bounded context, then the specification service shall refuse the request and name the bounded context and the `bounded context unreachable` reason.

### [r142] A registration the contract registry refuses deregisters the contract registered for another adapter spec of the provider
While an adapter spec has a provider, when the contract registry service refuses the request to register a contract for the adapter spec, the specification service shall deregister the contract for a different adapter spec that has the provider.

### [r143] A completed deregistration changes nothing more
When the contract registry service completes the request to deregister a contract for an adapter spec, the specification service shall change nothing.

### [r150] the check passes a frame of a fixed phrase before a kind
While a frame of a term has a fixed phrase and the frame takes a noun phrase, when the person validates this specification, the specification service shall complete the request.

### [r151] the check refuses a frame that does not read naming the frame as written
While a term has a frame that violates `v_t13`, if the person validates this specification, then the specification service shall fail the check and name the frame.

### [r154] A check for an item reports no operation the item's requirements govern unannotated
While an item holds a requirement that governs an operation, when the person validates this specification with the item, the specification service shall return no operation that violates `v_a5`.

### [r155] A check for an item fails on a rule of severity error its requirements violate
While an item holds a requirement that violates a rule whose severity is `error`, if the person validates this specification with the item, then the specification service shall fail the check and name the rule.

### [r156] the check refuses a frame that names no slot, naming the frame
While a term has a frame that takes no noun phrase, if the person validates this specification, then the specification service shall fail the check and name the frame.

### [r157] A term whose part of speech does not fit the element it means fails the check
While a term means an element that the term does not fit, if the person validates this specification, then the specification service shall fail the check and name the term.

### [r158] the check fails on a frame that text other than a frame follows in its entry, naming the frame
While a term has a frame that does not end the term, if the person validates this specification, then the specification service shall fail the check and name the frame.

### [r159] the check fails on a slot of a frame that names no kind, no actor and no parameter, naming the slot
While a frame of a term has a slot and the slot refers to no term whose part of speech is `noun` and the slot refers to no term whose part of speech is `proper noun` and the slot refers to no parameter, if the person validates this specification, then the specification service shall fail the check and name the slot.

### [r160] spec check --item reports the item's lexicon problems as work ready does, and --reword-term warns as --term does
While an item holds a term that violates a rule whose severity is `error`, if the person validates this specification with the item, then the specification service shall fail the check and name the term and the rule.

### [r161] A product actor of a job held here that no actor here plays is named
While this bounded context holds a job and the job has a product actor and no agent plays the product actor, when the person validates this specification, the specification service shall name the product actor and complete the request.

### [r162] the check passes a term that redefines a verb of the request pack and tells its senses apart
While a term redefines the `request` pack and the term does not violate `v_t15`, when the person validates this specification, the specification service shall return no term that violates `v_t6` and complete the request.

### [r163] the check fails a term that redefines a verb of the request pack and does not tell its senses apart, naming the term and the pack
While a term redefines the `request` pack and the term violates `v_t15`, if the person validates this specification, then the specification service shall fail the check and name the term and the pack.

### [r164] A check for an item passes when the item holds no requirement that violates an error rule
While an item holds no requirement that violates a rule whose severity is `error`, when the person validates this specification with the item, the specification service shall complete the request.

### [r165] A check for an item fails on an operation outcome its port lines leave unhandled, naming the outcome
While an item holds a port line that governs an operation and every port line that governs the operation is in the item and the operation has an operation outcome and no core line handles the operation outcome and no port line excludes the operation outcome, if the person validates this specification with the item, then the specification service shall fail the check and name the operation outcome.

### [r167] A check for an item returns no violation of a requirement no item holds
While this specification holds a requirement that violates a rule whose severity is `error` and no item holds the requirement, when the person validates this specification with an item, the specification service shall not return the requirement.

### [r168] An item applied while the feature generator is unresponsive is refused, naming the generator
While a workspace has a specification and the workspace has a feature generator and the feature generator is `unresponsive`, if the batches service applies an item to the specification, then the specification service shall refuse the request and name the feature generator.

### [r169] A port's operation needs no table in the CLI contract
While a driven port holds an operation and no adapter contract holds an operation table of the operation, when the person validates this specification, the specification service shall complete the request.

### [r170] A lifecycle transition that no operation of its own module performs fails the check
While a module holds a lifecycle and the lifecycle has a transition and another module holds an operation that performs the transition, if the person validates this specification, then the specification service shall fail the check and name the transition.

### [r171] the coupling report names the elements one module's model refers to of another's
While a module holds an element that refers to a term and the term means an element that another module holds, when the person reports on the shop, the specification service shall return a coupling of the module and name the element.

### [r172] the coupling report names the requirements that use another module's words
While a module holds a capability and the capability has a requirement that uses a term and another module holds the term, when the person reports on the shop, the specification service shall return a coupling of the module that holds the requirement.

### [r173] the coupling report names the Python files of one module that import another module's
While a module holds a Python file and the Python file imports a Python file that another module holds, when the person reports on the shop, the specification service shall return a coupling of the module and name the Python file.

### [r174] the coupling report names the words one module borrows for another module's elements
While a module holds a term that has a word and the term means an element that another module holds, when the person reports on the shop, the specification service shall return a coupling of the module and name the word.

### [r175] the coupling report holds a word two modules each define for their own elements as a homonym
While a module holds an element and the module holds a term that means the element and the term has a word and another module holds an element and the module holds a term that means the element and the term has the word, when the person reports on the shop, the specification service shall return a coupling of the module that holds a homonym that has the word.

### [r176] A check for an item fails on a core line that uses another module's transition, naming the line and v_m9
While a module holds a lifecycle and the lifecycle has a transition and another module holds an operation that performs the transition and an item holds a core line that uses the operation, if the person validates this specification with the item, then the specification service shall fail the check and name the core line and `v_m9`.

### [r177] A file with no kind, or a kind its file form does not name, fails the check
While a file does not conform to the kind form, if the person validates this specification, then the specification service shall fail the check and name the file.

### [r178] A file whose id is not of the type its file form names fails the check
While a file does not conform to the id type form, if the person validates this specification, then the specification service shall fail the check and name the file.

### [r179] A file that lacks a field its file form requires fails the check
While a file does not conform to the frontmatter form, if the person validates this specification, then the specification service shall fail the check and name the file.

### [r180] A bounded context of the domain map that addresses no subdomain is named
While this product holds a bounded context that addresses no subdomain, when the person validates this specification, the specification service shall name the bounded context and complete the request.

### [r181] A third-party provider that addresses a core subdomain is named
While this product holds a third-party provider that addresses a core subdomain, when the person validates this specification, the specification service shall name the third-party provider and complete the request.

### [r182] An adapter spec that holds a contract out of the contract form is refused
While an adapter spec holds a contract that does not conform to the contract form, if the person validates the adapter spec, then the specification service shall fail the check and name the contract.

### [r183] A specification with an old modules folder is refused, not read
While this specification has an old modules folder that holds a model file, if the person validates this specification, then the specification service shall fail the check and name the old modules folder.

### [r184] A warning a new context expects is named with what clears it
While a capability violates a rule whose severity is `warning` and the rule has a remedy, when the person validates this specification, the specification service shall name the rule and the remedy of the rule and complete the request.

### [r185] A retired capability names the design-decision that retires it
While the status of a capability is `retired` and no design-decision retires the capability, if the person validates this specification, then the specification service shall fail the check and name the capability.

### [r186] A retired capability has no live requirement
While the status of a capability is `retired` and the capability has a requirement, if the person validates this specification, then the specification service shall fail the check and name the requirement.

### [r187] A capability that replaces a retired one is in the specification
While a capability that this specification does not hold replaces a capability, if the person validates this specification, then the specification service shall fail the check and name the capability.

### [r188] A retired capability with its design-decision and no live requirement passes the check
While the status of a capability is `retired` and a design-decision retires the capability and the capability has no requirement, when the person validates this specification, the specification service shall complete the request.

### [r189] A domain model element that refers to a kind of the base grammar passes the check
While the base grammar has a term and an element refers to the term, when the person validates this specification, the specification service shall complete the request.

### [r190] An element under a domain model object spelled by a kind of the base grammar passes the check
While the base grammar has a term and an element belongs to an element that the term spells and no term means the element, when the person validates this specification, the specification service shall complete the request.

### [r191] the check reads a frame whose slot names a term whose word begins with a preposition as that term
While a frame of a term has a slot that refers to a term whose word begins with a preposition, when the person validates this specification, the specification service shall complete the request.

### [r192] The check names a relation whose phrase is no preposition and that no term means
While a relation has a relation phrase that stands for no preposition and no term means the relation, when the person validates this specification, the specification service shall name the relation and complete the request.

```given
the domain model `spec/modules/specification.md` holds:
  object note
    relations: counters → note (many)
```

### [r193] A refusal outcome a reply trigger names by its reason is handled
While a driven port holds an operation that has an operation outcome and a core line that uses `reply-reason` handles the operation outcome, when the person validates this specification, the specification service shall complete the request.

### [r194] A refusal outcome of a reason no reply trigger names is not handled
While a driven port holds an operation that has an operation outcome and a core line that uses `reply-reason` has a replied reason that the operation outcome does not have and no core line handles the operation outcome and no port line excludes the operation outcome, if the person validates this specification, then the specification service shall fail the check and name the operation outcome.

### [r195] A port operation that a core line requests without parameters is requested
While a driven port holds an operation and a core line that uses `response-request` uses the operation and the response of the core line has no parameter, when the person validates this specification, the specification service shall complete the request.

### [r196] An operation requested only by a response without parameters is requested
While a requirement uses `response-request` and the requirement uses an operation and the response of the requirement has no parameter and no requirement governs the operation, when the person validates this specification, the specification service shall complete the request.

### [r199] Two graph declarations of one operation fail the check
While this specification holds two graph declarations for an operation, if the person validates this specification, then the specification service shall fail the check and name the operation.

### [r200] A graph declaration of an operation no service declares fails the check
While this specification holds a graph declaration for an operation and no domain model holds the operation, if the person validates this specification, then the specification service shall fail the check and name the graph declaration and the operation.

### [r201] An operation a graph declaration's requirement requests with no node binding fails the check
While a graph declaration holds a requirement that requests an operation that has no graph declaration and no adapter contract holds a node binding for the operation, if the person validates this specification, then the specification service shall fail the check and name the operation.

### [r202] A node binding of an operation no domain model holds fails the check
While an adapter contract holds a node binding for an operation and no domain model holds the operation, if the person validates this specification, then the specification service shall fail the check and name the node binding and the operation.

### [r203] A node binding of an operation no graph declaration's requirement requests fails the check
While an adapter contract holds a node binding for an operation and no graph declaration holds a requirement that requests the operation, if the person validates this specification, then the specification service shall fail the check and name the node binding.

### [r204] An aggregate that holds an element no domain model holds fails the check
While an aggregate holds an element that no domain model holds, if the person validates this specification, then the specification service shall fail the check and name the aggregate and the element.

### [r205] An element two aggregates hold fails the check
While two aggregates hold an element, if the person validates this specification, then the specification service shall fail the check and name the element.

### [r206] A use case of an operation no domain model holds fails the check
While this specification holds a use case for an operation and no domain model holds the operation, if the person validates this specification, then the specification service shall fail the check and name the use case and the operation.

### [r207] Two use cases of one operation fail the check
While this specification holds two use cases for an operation, if the person validates this specification, then the specification service shall fail the check and name the operation.

### [r208] A use case that adds an element no aggregate holds fails the check
While a use case adds an element that no aggregate holds, if the person validates this specification, then the specification service shall fail the check and name the use case and the element.

### [r209] A use case that removes an element no aggregate holds fails the check
While a use case removes an element that no aggregate holds, if the person validates this specification, then the specification service shall fail the check and name the use case and the element.

### [r210] A use case that adds a part of an aggregate passes the check
While a use case adds an element and an aggregate holds the element, when the person validates this specification, the specification service shall complete the request.

### [r212] A requirement that restates one an aggregate's structure gives fails the check
While a requirement restates a derived requirement, if the person validates this specification, then the specification service shall fail the check and name the requirement and the derived requirement.

### [r211] An aggregate named after no object of the domain model fails the check
While an aggregate has a root and no domain model holds the root, if the person validates this specification, then the specification service shall fail the check and name the aggregate.

### [r213] A derived requirement that does not parse fails the check
While a derived requirement has no parse, if the person validates this specification, then the specification service shall fail the check and name the derived requirement.

### [r214] A refusal reason a derived requirement gives needs no requirement of its own
While a derived requirement gives a reason, when the person validates this specification, the specification service shall complete the request.

### [r215] A relation marked derived passes the check
While a use case removes an element and an aggregate holds the element and the element reaches the element, when the person validates this specification, the specification service shall complete the request.

### [r216] A scenario of a derived requirement passes the check
While a feature has a scenario and a derived requirement has the scenario, when the person validates this specification, the specification service shall complete the request.

### [r218] A context request asked of this bounded context on its thread cites its thread as its origin
While a context request addresses this bounded context and the context request does not originate from this bounded context and the context request has a thread, when the person validates this specification, the specification service shall return no context request that violates `v17`.

```given
the context request `.shop/requests/q1.md` holds:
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
```

### [r219] A resolution of a context request this bounded context asked of an upstream names the upstream's requirement
While a context request originates from this bounded context and the context request addresses another bounded context, when the person validates this specification, the specification service shall return no context request that violates `v3`.

```given
the context request `.shop/requests/q1.md` holds:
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
```

### [r220] A context request with a job-thread does not violate v17
While a context request has a job-thread, when the person validates this specification, the specification service shall return no context request that violates `v17`.

### [r221] A context request the product asked of this bounded context on its thread cites its thread as its origin
While a context request addresses this bounded context and the context request originates from no bounded context and the context request has a thread, when the person validates this specification, the specification service shall return no context request that violates `v17`.

```given
the context request `.shop/requests/q1.md` holds:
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
```

### [r222] A record about an initiative of the old system passes v10c
While a record concerns an initiative, when the person validates this specification, the specification service shall return no record that violates `v10c`.

### [r223] An observation about an initiative of the old system passes v10c
While an observation concerns an initiative, when the person validates this specification, the specification service shall return no observation that violates `v10c`.

### [r224] the check fails a capability with no language, naming its recodification in an item
While a capability has no language, if the person validates this specification, then the specification service shall fail the check and name the capability.

### [r225] In a bounded context with no command line, an operation needs no table in a CLI adapter contract
While the cli of this bounded context is `absent` and the domain model holds an operation and no adapter contract holds an operation table of the operation, when the person validates this specification, the specification service shall complete the request.

### [r227] A definition that only says where a file lives is a warning
While a term has a location definition, when the person validates this specification, the specification service shall name the term and complete the request.

### [r228] A definition naming an id form no file of its kind has is a warning
While a definition of a term uses an id form and no id follows the id form, when the person validates this specification, the specification service shall name the term and the id form and complete the request.

### [r229] A term a design-decision revises whose entry was not written again after it is a warning
While a design-decision revises a term and the term predates the design-decision, when the person validates this specification, the specification service shall name the term and the design-decision and complete the request.

### [r230] An object of the domain model that no noun, proper noun or imported pack's noun names is a warning
While the domain model holds a model object and no term whose part of speech is `noun` means the model object and no term whose part of speech is `proper noun` means the model object and no term of a pack that this bounded context imports means the model object, when the person validates this specification, the specification service shall name the model object and complete the request.

### [r231] A relation row declared twice on one model object fails the check
While a relation row violates `v_t10`, if the person validates this specification, then the specification service shall fail the check and name the relation row.

```given
the domain model `spec/modules/specification.md` holds:
  object conversation
  object mailbox
    relations: holds → conversation (many)
    relations: holds → conversation (many)
```

### [r239] the check refuses a capability still in requirement groups, naming `migrate upgrade`
If the person validates this specification with a capability that has a requirement group, then the specification service shall refuse the request and name the capability.

### [r240] A capability whose requirement serves a job is not unserved
While this bounded context has a job and a requirement of a capability serves the job, when the person validates this specification, the specification service shall return no capability that violates `w_unserved_cap`.

### [r241] A job a requirement here serves that the product assigns to another bounded context fails the check
While a requirement serves a job and this bounded context has the job and another bounded context holds the job, if the person validates this specification, then the specification service shall fail the check and name the job.

### [r242] A job assigned here that no requirement serves is named
While this bounded context holds a job and no requirement serves the job, when the person validates this specification, the specification service shall name the job and complete the request.

### [r243] A guarantees capability contributes to the jobs a requirement serves
While this bounded context has a job and a requirement serves the job and the group of a capability is `guarantees`, when the person validates this specification, the specification service shall return no capability that violates `w_unserved_cap`.

### [r244] A job an item's requirement serves is not unserved in a check for the item
While this bounded context holds a job and an item holds a requirement that serves the job, when the person validates this specification with the item, the specification service shall return no job that violates `w_unserved_job`.

### [r245] A check for an item reports no requirement of the item without a scenario
While an item holds a requirement, when the person validates this specification with the item, the specification service shall return no requirement that violates `v_s3`.

### [r246] A scenario of neither a requirement nor a derived requirement fails the check
While a feature has a scenario that no requirement has and no derived requirement has the scenario, if the person validates this specification, then the specification service shall fail the check and name the scenario.

### [r247] A capability of requirements that break no rule passes the check
While a capability has a requirement and nothing violates a rule, when the person validates this specification, the specification service shall return `0 violations` and complete the request.

### [r248] A scenario that names no requirement fails the check, naming the scenario and v_s1
While a capability has a requirement and a scenario of the feature of the capability refers to no requirement id, if the person validates this specification, then the specification service shall fail the check and name the scenario and `v_s1`.

### [r249] A scenario generated from more than one requirement fails the check, naming the scenario and v_s2
While a capability has a requirement and a scenario of the feature of the capability refers to at least two requirement ids, if the person validates this specification, then the specification service shall fail the check and name the scenario and `v_s2`.

### [r250] A requirement with no scenario fails the check, naming the requirement and v_s3
While a capability has a requirement and no scenario refers to the requirement id of the requirement, if the person validates this specification, then the specification service shall fail the check and name the requirement and `v_s3`.

### [r251] A requirement is not held against v_s4
While a capability has a requirement, when the person validates this specification, the specification service shall return no requirement that violates `v_s4`.

### [r252] A requirement that joins an operation with no graph declaration fails the check, naming the requirement, the operation and v_graph_undeclared
While a requirement joins an operation that has no graph declaration, if the person validates this specification, then the specification service shall fail the check and name the requirement, the operation and `v_graph_undeclared`.

### [r253] A catalogue entry that names an item neither delivered nor in a batch fails the check
While a catalogue entry mentions an item and the status of the item is not `delivered` and the status of the item is not `in-batch`, if the person validates this specification, then the specification service shall fail the check and name the catalogue entry and the item.

### [r254] A catalogue entry that names an item in a batch is not named by the check
While a catalogue entry mentions an item whose status is `in-batch`, when the person validates this specification, the specification service shall not name the catalogue entry.

### [r258] A requirement that uses an interface word the domain model does not declare is a warning
While the interface word list holds an interface word and the interface word spells no element and a requirement of a capability uses the interface word and the capability does not specify the pages service, when the person validates this specification, the specification service shall name the requirement and the interface word, not name an interface word that spells an element and complete the request.

### [r259] A check for an item names each requirement of the item that uses an interface word the domain model does not declare
While the interface word list holds an interface word and the interface word spells no element and an item holds a requirement that uses the interface word and no capability that specifies the pages service has the requirement, when the person validates this specification with the item, the specification service shall name the requirement and the interface word, not name an interface word that spells an element and complete the request.

### [r260] The requirements of the pages capability that use an interface word the domain model does not declare are given as one count
While a capability specifies the pages service and the interface word list holds an interface word and a requirement of the capability borrows the interface word, when the person validates this specification, the specification service shall return the number of requirements of the capability that borrow an interface word, not name the requirement and complete the request.

### [r261] A refusal reason of an operation a graph's node runs that no routing decision takes and no run ending names fails the check, naming the operation and the reason
While a graph declaration holds a requirement that requests an operation and an adapter contract holds a node binding for the operation and the operation has an operation outcome that has a replied reason and no routing decision of the graph declaration takes the operation outcome and the node binding has no run ending for the replied reason, if the person validates this specification, then the specification service shall fail the check and name the operation and the replied reason.

### [r262] A refusal reason named as one that ends the run by intent, with why, is not named by the check
While an adapter contract holds a node binding for an operation and the operation has an operation outcome that has a replied reason and the node binding has a run ending for the replied reason and the run ending has an ending rationale, when the person validates this specification, the specification service shall not name the replied reason.

### [r263] A refusal reason named as one that ends the run with no why fails the check, naming the operation and the reason
While an adapter contract holds a node binding for an operation and the node binding has a run ending for a replied reason and the run ending has no ending rationale, if the person validates this specification, then the specification service shall fail the check and name the operation and the replied reason.

### [r264] A use case that reads an element passes the check
While a use case reads an element, when the person validates this specification, the specification service shall complete the request.

### [r265] A requirement that restates one a query's operation gives fails the check
While a use case reads an element and the use case has a derived requirement and a requirement restates the derived requirement, if the person validates this specification, then the specification service shall fail the check and name the requirement and the derived requirement.

### [r266] A requirement marked is taken out of the unbuilt ones of its capability
While the progress of a requirement is `unbuilt`, when a session marks the requirement id of the requirement, the specification service shall set the progress of the requirement to `built`.

### [r267] Marking a requirement that is built already is refused
While the progress of a requirement is `built`, if a session marks the requirement id of the requirement, then the specification service shall refuse the request and name the requirement id.

### [r268] Marking a requirement id that no requirement has is refused
If a session marks a requirement id that no requirement has, then the specification service shall refuse the request and name the requirement id.

## Dropped
- design-model-check#r2@0.29: retired with checking#r4 by b370.
- design-model-check#r3@0.29: retired with checking#r4 by b370.
- spec-integration#r16@0.29: retired with checking#r4 by b370.
- design-model-check#r4@0.29: retired with checking#r5 by b370.
- design-model-check#r5@0.29: retired with checking#r6 by b370.
- design-model-check#r8@0.29: retired with checking#r10 by b370.
- design-model-check#r107@0.29: retired with checking#r11 by b370.
- design-model-check#r120@0.29: retired with checking#r12 by b370.
- design-model-check#r116@0.29: retired with checking#r13 by b370.
- design-model-check#r52@0.29: retired with checking#r14 by b370.
- design-model-check#r53@0.29: retired with checking#r15 by b370.
- design-model-check#r54@0.29: retired with checking#r16 by b370.
- design-model-check#r103@0.29: retired with checking#r17 by b370.
- design-model-check#r104@0.29: retired with checking#r17 by b370.
- design-model-check#r11@0.29: retired with checking#r25 by b370.
- design-model-check#r12@0.29: retired with checking#r28 by b942.
