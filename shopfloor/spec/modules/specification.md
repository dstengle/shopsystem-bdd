---
id: module/missingmass.io/shopsystem/shopsystem-bdd/specification
kind: module
imports: [tracking, upgrades, execution, analysis, registry, measurement, graph-runner, transactions, agents]
---

# The specification

## Purpose

The bounded context's specification: its domain model, vocabulary, requirements and decisions, how a line is read and checked, the scenarios generated from its requirements, and the records kept beside it.

```model
object bounded context
  relations: has → fact | index file | requirement grammar | channel (many); holds → upstream entry | term (many)
  relations: has → job (many, derived)
  relations: has → contract (many)
  relations: has → id (one)
  attributes: availability: available | unreachable
  attributes: health: sound | failing
  relations: addresses → subdomain (one or more); is hosted by → shop (one, optional)
  relations: holds → job | product actor (many)
  attributes: cli: present | absent
  relations: holds → use case (many)
  relations: holds → external dependency (many)

object capability kind of file
  attributes: group: service | guarantees | model | operations; language: codified-1 | codified-2
  relations: has → section | requirement | feature | requirement group | Behaviour line (many); holds → requirement id | count | order | given block (many)
  relations: specifies → service (one)
  relations: has → stem (one)
  attributes: status: live | retired
  relations: replaces → capability (many)
  relations: withdraws → requirement id (many)
  relations: has → purpose (one)
  relations: has → derived requirement (many)

object requirement kind of text
  relations: has → precondition | trigger | logical form | consequence | parse | compiled grammar | translation | response | act | restriction | upper bound | requirement id (many); omits → requirement (many); allows → act (many); oblige → requirement (many); overrides → requirement (many); adds → consequence (many); permits → act (many); retires → requirement id (many); uses → construct | rule (many)
  relations: governs → operation (many)
  relations: has → ambiguous text | plural object (many)
  relations: supports → requirement id (many)
  relations: has → requester (many)
  relations: handles → operation outcome (many); excludes → operation outcome (many); relies on → requirement (many)
  relations: has → subject (many)
  relations: uses → perfect | passive form (many)
  relations: has → zero count (many)
  relations: has → reply result (many)
  relations: has → replied reason (many)
  relations: has → replied operation (one)
  relations: requests → operation (many)
  relations: reaches → operation outcome (many)
  relations: has → shared referent (many)
  relations: has → forwarded referent (many)
  relations: precludes → requirement (many)
  relations: covers → requirement (many)
  relations: has → joint precondition (many)
  attributes: progress: built | unbuilt
  relations: restates → derived requirement (many)
  relations: repeats → restriction (many)
  relations: cites → design-decision (many)
  relations: has → tree (one)
  relations: has → refusal (many)
  relations: has → recipient (many)
  relations: has → requirement title (one, optional)
  relations: has → requirement tag (one, optional)
  relations: serves → job (many)
  relations: joins → operation (one, optional)
  relations: has → given block (one, optional)
  relations: has → scenario (many)
  relations: has → self-relation | self-comparison (many)
  relations: uses → interface word (many)
  relations: borrows → interface word (many)

object requirement group
  relations: has → requirement | scenario (many)
  relations: has → group title (one)
  relations: serves → job (many)
  relations: joins → operation (one, optional)
  relations: restates → requirement id (many)
  relations: has → given block (one, optional)
  relations: has → group id (one)

object universal condition kind of text
  relations: has → universal condition id | translation (many); entails → step (many)

object term
  attributes: part of speech: noun | verb | adjective | attribute | proper noun | artifact; aspect: state | action
  relations: has → subject | object | recipient | frame | sense | noun phrase | value order (many); redefines → pack (many); agrees with → subject (many)
  relations: means → element (one)
  relations: clashes with → term (many)
  relations: spells → element (many)
  relations: has → word (one)
  relations: fits → element (many)
  relations: has → definition (one)
  relations: predates → design-decision (many)

object design-decision kind of file
  attributes: status: proposed | accepted | rejected | superseded; tier: check | requirement | judgement
  relations: supersedes → design-decision (many); has → route | index entry | section | id (many); holds → qualifier (many); supersedes (supersede) → design-decision (many); verifies → universal condition (many)
  relations: has → enforcer | foundation (many)
  relations: retires → capability (many)
  relations: revises → term (many)
  relations: cites → design-decision (many)
  relations: names → external dependency (many)
  attributes: decision number (number)
  relations: has → summary (one)
  relations: has → short name (one)
  attributes: audience: any code

object feature kind of file
  relations: has → scenario | step (many); holds → scenario (many)
  relations: has → check result (many)

object scenario kind of text
  relations: has → capability | tag | requirement tag | scenario title | replacement | counter-example | boundary | order counter-example | step (many); refers to → requirement id (many); satisfies → precondition (many); succeeds in → workspace (many); breaks in → workspace (many)
  relations: succeeds alone in → workspace (many)
  relations: has → failure (many)
  relations: breaks alone in → workspace (many)
  relations: has → requirement title (one, optional)
  relations: has → group tag (one, optional)

object step kind of text
  relations: has → handler (many); asserts → act (many)
  relations: has → ambiguous text (many)

object fact

object file kind of text
  relations: holds → finding (many)

object text
  relations: forbids → act (many); contains → text (many); precedes → act (many); follows → act (many); introduces → instance (many); mentions → text (many); identifies → bounded context (many)
  relations: denotes → node | item | batch (many)
  relations: has → artifact kind | artifact title (one)
  relations: has → artifact status (one, optional)
  relations: holds → artifact mention (many)
  relations: holds → mention list (many)
  relations: has → artifact field (many)
  relations: has → connection (many)
  relations: has → text part (many)
  relations: fits in → answer limit (many)
  relations: has → matched passage (one, optional)

object test
  attributes: verdict: passed | failed
  relations: executes → function (many); enforces → design-decision (many)
  relations: reads → file (many)
  relations: has → test error (one, optional)
  relations: breaks at → step (one, optional)
  relations: passes later on → kept change (many)
  relations: has → check result (many)
  relations: succeeds alone in → workspace (many)
  relations: breaks alone in → workspace (many)

object violation
  relations: has → violation detail (one)
  attributes: cause: unbound graph node | node binding of a retired operation | requirement of another item | specification content

object route kind of text
  attributes: kind: scenario | check | judgement | monitor

object rule
  relations: has → catalogue entry (many)
  attributes: severity: error | warning
  relations: has → remedy (one)
  relations: has → violation (many)

object decisions index kind of file
  relations: holds → index entry (many); lacks → index entry (many)

object rule catalogue kind of file
  relations: holds → catalogue entry (many)

object interpreter
  relations: imports → interpreter (many)

object file form
  attributes: writer: command | item | hand

object pack kind of file
  relations: has → term (many)

object logical form kind of text
  relations: holds → value in use (many)
  relations: holds → replied request (many)
  relations: holds → shared image (many)
  relations: holds → reply result (many)
  relations: holds → fan-out (many)
  relations: holds → replied reason (many)
  relations: holds → response request (many)
  relations: holds → count (many)

object verb kind of term
  relations: has → participle form | perfect | passive form (many)

object frame kind of text
  relations: has → preposition (many); takes → noun phrase (many)
  relations: has → fixed phrase (many)
  relations: has → slot (many); ends → term (one)

object subject
  relations: has → word (one)

object object

object recipient

object preposition

object job
  relations: has → id (one); has → job statement (one); has → product actor (one or more); needs → job (many); depends on → job (many, derived)
  attributes: coordination: port request | long-running process | saga
  relations: reaches → requirement | capability | bounded context (many, derived)
  relations: has → earlier assignment (many)
  relations: has → holder (one, optional)
  relations: has → slice (many)
  attributes: mode: involved | delegated

object index entry kind of text

object catalogue entry kind of text
  relations: has → purpose (many)

object section kind of text
  attributes: heading: Purpose | Terms | Relations | Behaviour | Context | Decision | Consequences

object id kind of text
  relations: matches → adapter spec (one)
  relations: covers → id (many)
  relations: follows → id form (one)

object precondition kind of text
  relations: has → comparison (many); holds → count (many)
  relations: has → logical form (one)

object trigger kind of text
  relations: repeats → option (many)

object noun phrase
  relations: has → indefinite article (one)
  relations: has → word (one)
  relations: has → determiner (one)

object passive form
  relations: has → by-phrase (many)

object by-phrase

object sense kind of text
  relations: has → value order (many)

object definite noun phrase kind of noun phrase
  relations: has → antecedent (many)

object antecedent

object negated indefinite

object fragment kind of text

object code
  relations: unifies → code (many)

object act
  relations: holds → order (many); brings in → referent (many)

object consequence

object perfect

object count
  relations: has → boundary (many); contradicts → count (many)

object clock trigger

object number
  relations: has → unit (many)

object unit

object refusal

object corpus kind of file
  relations: holds → requirement | logical form (many)

object parse cache kind of file
  relations: holds → parse (many)

object compiled grammar kind of file

object parse kind of text
  relations: has → tree (many)

object translation

object comparison

object value order
  relations: holds → code (many)

object order
  relations: on → term (many)

object response kind of text
  relations: has → parameter (many)

object closing comma

object construct catalogue kind of file
  relations: holds → catalogue entry (many)

object referent
  relations: has → description (many)
  relations: has → instance (one)

object description kind of text

object restriction kind of text

object upper bound

object counter-example kind of text

object given step kind of step

object instance

object boundary

object order counter-example kind of text

object repository
  attributes: release: 0.23.1 < 0.24.0 < 0.25.0 < 0.29.0 < 0.30.0 < 0.31.0 < 0.32.0 < 0.32.1 < 0.33.0 < 0.34.0 < 0.34.1 < 0.45.0 < 0.85.0 < 0.86.0 < 0.99.0; store: taking | rejecting
  relations: holds → old-layout directory | uncommitted change (many); has → decision ledger | plugin version file | shop directory | capability | decisions index | frozen notice | initiative (many); rejects → kept change (many)
  relations: has → context scaffold (one)
  relations: has → scenario conftest (one)
  relations: has → ignore file (one)
  relations: has → instructions file (many)
  relations: holds → index file | layout file (many)
  relations: has → context folder (one)
  relations: holds → kept change (many)
  relations: has → head (one)

object construct
  relations: has → catalogue entry (many)

object language reference kind of artifact

object clingo

object final layout kind of artifact

object request form kind of artifact

object entry form kind of artifact

object capability id form kind of artifact

object feature form kind of artifact

object node id form kind of artifact

object L1

object L7

object L8

object no findings kind of text

object specification
  relations: holds → requirement | capability | feature | corpus | index file | adapter contract (many)
  relations: has → old modules folder (one)
  relations: holds → graph declaration (many)
  relations: holds → invariant (many)
  relations: holds → use case (many)
  relations: holds → aggregate (many)
  relations: holds → violation (many)
service language
  operation parse(text, logical form (flag))
    outcomes: returned → the reading | refused: requirement not in the language, requirement of more than one logical form, reading rule broken, construct with no catalogue entry, fragment
  operation explain(text)  outcomes: returned | refused: requirement id of no requirement
  operation look up(pack)  outcomes: returned → every term of the pack
  operation preview(text, item, logical form (flag))
    outcomes: returned → the reading | refused: requirement not in the language

service specification
  operation check(specification, capability, item)  outcomes: passed → findings | failed → findings | refused: capability not in the language
  operation examine(specification, capability)  outcomes: passed → logic findings | failed → logic findings
  operation consult(rule catalogue)  outcomes: returned → every rule
  operation renew(rule catalogue, audit (flag))  outcomes: done | failed → the stale rule catalogue
  operation inventory(specification, audit (flag))  outcomes: returned → every file form | failed → each form written by hand
  operation translate(specification)  outcomes: returned → every fact
  operation annotate(adapter contract, audit (flag))  outcomes: done → the adapter contract | failed → each stale adapter contract
  operation describe(catalogue entry, purpose, item)
    outcomes: done → the catalogue entry | refused: catalogue entry of no rule or construct
  operation prepare(contract)  outcomes: returned → the contract
  operation publish(contract, version) by the person
    outcomes: done → the contract | refused: version already published, version not in the version form, requirement not in the language
  operation fetch(contract, version) by downstream context
    outcomes: returned → the contract | refused: version not published
  operation obtain(contract, bounded context, version) by the person
    outcomes: done → the contract | refused: bounded context with no contract, id not in the context id form, bounded context unreachable, bounded context failing, bounded context not an upstream
  operation report coupling(shop)  outcomes: returned → every coupling
  operation apply(item, specification)  outcomes: done → the specification | refused: feature generator unresponsive
  operation compile(specification, capability, compile target, operation, Mermaid format (flag))  outcomes: returned → the graph | done → each feature | refused: compile target the compiler does not have, operation with no graph declaration, operation the compile target does not read, Mermaid format the compile target does not read, requirement no routing decision takes, routing decision taking no member requirement, operation outcome no member requirement handles, replied reason no member requirement has
  operation start(graph, shared referent) by the person  outcomes: done
  operation renew graph(shipped graph, audit (flag))  outcomes: done | failed → the stale shipped graph
  operation derive(aggregate)  outcomes: returned → every derived requirement | refused: aggregate outside the domain model
  operation start node(graph node, request) by the person  outcomes: done
  operation show work structure()  outcomes: returned → the work structure
  operation renew work structure page(work structure page, audit (flag))  outcomes: done | failed → the stale work structure page
  operation compose(line form)  outcomes: returned → the requirement | refused: form slot holding no element it accepts
  operation list form slots(line form)  outcomes: returned → every form slot
  operation read capability(capability, section, search phrase)  outcomes: returned → the capability | refused: capability that does not exist, section outside the capability
  operation read module(module, section, element)  outcomes: returned → the module | refused: module that does not exist, section outside the module, element outside the module
  operation read terms(module)  outcomes: returned → every term | refused: module that does not exist
  operation read adapter contract(adapter contract, contract table)  outcomes: returned → the adapter contract | refused: adapter contract that does not exist, contract table outside the adapter contract
  operation read product(product)  outcomes: returned → the product | refused: product that does not exist
  operation read settings file(settings file)  outcomes: returned → the settings file | refused: settings file that does not exist
  operation read index file(index file)  outcomes: returned → the index file
  operation derive use case(use case)  outcomes: returned → every derived requirement | refused: use case outside the domain model
  operation mark requirement(requirement id)  outcomes: done | refused: requirement id of a built requirement, requirement id of no requirement

service decisions
  operation enter(design-decision, title, summary, tier, wording, route, supersedes, foundation, item, audience)
    outcomes: done → the design-decision | refused: no tier, no summary, no wording, design-decision not in force, foundation that refers to no universal condition
  operation rebuild(decisions index, audit (flag))  outcomes: done | failed → each failing design-decision
  operation amend(design-decision, enforcer, foundation, audience)
    outcomes: done → the design-decision | refused: design-decision not in force, foundation that refers to no universal condition
  operation list judgement decisions()  outcomes: returned
  operation read(design-decision)  outcomes: returned → the design-decision | refused: design-decision that does not exist
  operation read short name(short name)  outcomes: returned → the design-decision | refused: short name that identifies no design-decision

service records
  operation file(record, title, summary, text)  outcomes: done → the record | refused: text not a node id, record exceeding the file name limit
  operation file design(design, title, summary)  outcomes: done → the design | refused: design exceeding the file name limit
  operation file plan(plan, design, title)  outcomes: done → the plan | refused: design that does not exist
  operation file observation(observation, summary)  outcomes: done → the observation

service scenarios
  operation generate(feature, capability, audit (flag))  outcomes: done → the feature | failed → each stale feature
  operation audit(feature)  outcomes: passed | failed → each step with no handler | refused: bounded context with no step vocabulary
  operation run(context folder, test argument, guide (flag))  outcomes: passed → the number of tests | failed → each test that breaks, the test output | returned → the scenario guide

object adapter contract kind of file
  relations: holds → operation (many)
  relations: holds → operation table (many)
  relations: holds → node binding (many)
  relations: holds → contract table (many)

object operation
  relations: holds → requirement (many)
  relations: makes → referent (many)
  relations: has → operation table (one)
  relations: has → property (many)
  relations: has → operation outcome (many)
  relations: performs → transition (many)
  relations: uses → operation (many)
  relations: has → graph declaration (one, optional)
  relations: takes → referent (many)
  relations: accepts → element (many)
  relations: declares → reason (many)

object reading rule kind of rule

object collection
  relations: has → member (many)

object member
  relations: has → order (many)

object purpose kind of text

object release kind of text

object ambiguous text kind of text

object plural object kind of noun phrase

object when step kind of step

object value in use kind of text

object enforcer kind of text

object foundation kind of text
  relations: refers to → universal condition (one)

object operation table kind of text
  relations: names → operation (one)

object node

object design kind of file
  relations: holds → plan (many)
  relations: exceeds → file name limit (many)

object plan kind of file

object element
  relations: refers to → term (many)
  relations: holds → member line (many)
  relations: belongs to → element (many)
  relations: has → element form (one, optional)
  relations: requires → element (many)
  relations: links to → element (many)
  relations: reaches → element (many)
  relations: admits → element (many)

object contract kind of artifact
  relations: holds → operation | property | requirement (many)
  attributes: status: published | superseded
  lifecycle status: published → superseded
  relations: has → version (one); holds → term (many)

object contract form kind of artifact

object property kind of text
  relations: refers to → operation (many)

object group title kind of text

object requester

object downstream context kind of agent

event contract published: raised by specification.publish

object version form kind of artifact

object adapter spec kind of specification
  relations: has → id (one); realises → requirement id (many); has → provider (many); holds → adapter decision | contract (many)
  relations: has → requirement (many); renames → term (many); holds → assumed description (many)
  relations: holds → old modules folder (many)
  relations: holds → modules folder (many)

object provider kind of bounded context
  relations: has → version (one)

object adapter decision kind of design-decision

object adapter spec id form kind of artifact

object context id form kind of artifact

object port line kind of requirement

object core line kind of requirement

object operation outcome
  relations: yields → reply result (many)
  relations: has → replied reason (many)

object lifecycle
  relations: has → transition (many)

object transition

object member line kind of text
  relations: has → model attribute (many)
  relations: holds → model value (many)

object event kind of element

object actor kind of element
  relations: triggers → requirement (many); plays → product actor (many)

object requirement id kind of text

object universal condition id kind of text

object given block kind of text

object upstream entry kind of text
  relations: holds → shared store (one)

object requirement grammar kind of artifact

object index file kind of file
  relations: has → context purpose (one)
  relations: holds → capability (many)

object Behaviour line kind of text
  relations: has → line id (many)

object line id kind of text

object context purpose kind of text

object assumed description kind of artifact
  relations: has → provider (one); holds → requirement id | term (many)

service product
  operation declare(product, id, purpose)  outcomes: done → the product | refused: product not in the product form, id not in the product id form, id other than the product's id
  operation declare actor(product actor)  outcomes: done → the product actor | refused: product not in the product form, product with no id, product actor not in the product actor form
  operation declare job(job, id, product actor, job statement, need)
    outcomes: done → the job | refused: job statement not in the job statement form, product actor outside the product, need outside the product, need that depends on the job, product not in the product form, job statement mentioning another product actor, id not in the job id form
  operation declare subdomain(subdomain, id, subdomain type, job)  outcomes: done → the subdomain | refused: subdomain type not in the subdomain type form, job outside the product, id not in the subdomain id form, product with no id
  operation declare context(bounded context, id, subdomain, shop)  outcomes: done → the bounded context | refused: id outside the product, subdomain outside the product, id not in the context id form, bounded context with no subdomain, product with no id
  operation assign(job, bounded context)  outcomes: done → the job | refused: job assigned already, id not in the context id form, bounded context outside the product, job outside the product
  operation map(product actor, bounded context, actor)  outcomes: done → the product actor | refused: product actor outside the product, id not in the context id form, actor outside the domain model, bounded context outside the product
  operation trace(job, item)  outcomes: returned | refused: job that no requirement serves, job outside the product
  operation unassign(job, bounded context)  outcomes: done → the job | refused: job not assigned to the bounded context, job outside the product
  operation drop job(job)  outcomes: done → the job | refused: job a job needs, job a bounded context holds, job a subdomain serves, job outside the product
  operation drop actor(product actor)  outcomes: done → the product actor | refused: product actor of a job, product actor a bounded context holds, product actor outside the product
  operation drop subdomain(subdomain)  outcomes: done → the subdomain | refused: subdomain a bounded context addresses, subdomain outside the product
  operation drop context(bounded context)  outcomes: done → the bounded context | refused: bounded context that holds a job, bounded context outside the product, id not in the context id form
  operation reassign(job, bounded context)  outcomes: done → the job | refused: job not assigned, job assigned already, id not in the context id form, bounded context outside the product, job outside the product
  operation declare slice(slice, id, job, use case name, bounded context)  outcomes: done → the slice | refused: job outside the product, bounded context outside the product
  operation mark slice(slice, mode: involved | delegated)  outcomes: done → the slice | refused: slice outside the product
  operation unmark slice(slice)  outcomes: done → the slice | refused: slice outside the product
  operation run(slice)  outcomes: done → the slice | refused
  operation close slice(slice, transaction)  outcomes: done → the slice
  operation check slice(slice, transaction)  outcomes: done → the slice | refused: item
  operation order slice(slice, earlier slice)  outcomes: done → the slice
  operation pursue(job, mode: involved | delegated) by the person  outcomes: done → the job | refused
  operation change mode(job, mode: involved | delegated) by the person  outcomes: done → the job
  operation change slice mode(slice, mode: involved | delegated) by the person  outcomes: done → the slice

object product
  relations: has → id (one); has → purpose (one); holds → product actor (many); holds → job (many)
  relations: holds → product detail (many)
  relations: holds → subdomain | bounded context (many)
  relations: holds → slice (many)

object product actor kind of text in the product actor form
  relations: is called → actor (many)

object job statement kind of text in the job statement form

object job statement form kind of artifact

object need kind of job

object product detail kind of text

object product form kind of artifact

object subdomain
  relations: has → id (one); has → subdomain type (one); serves → job (many)

object subdomain type kind of text in the subdomain type form

object subdomain type form kind of artifact

object replied request kind of text

object coupling
  relations: holds → word | element | requirement (many)
  relations: holds → homonym (many)

object word kind of text
  relations: begins with → preposition (many)

object homonym kind of text
  relations: has → word (one)

object fixed phrase kind of text

object product id form kind of artifact

object product actor form kind of artifact

object subdomain id form kind of artifact

object slot kind of text
  relations: refers to → term | parameter (many)

object module
  relations: holds → operation | capability (many)
  relations: holds → lifecycle (many)
  relations: holds → model line | term | element (many)
  relations: imports → module | driven port (many)
  relations: has → coupling (many)
  relations: holds → Python file (many)
  relations: has → service (many)
  relations: has → stem (one)
  relations: has → section (many)

object driven port
  relations: holds → operation | capability (many)
  relations: holds → model line | term | element (many)
  relations: imports → module (many)
  relations: has → service (many)
  relations: has → stem (one)

object third-party provider kind of bounded context

object core subdomain kind of subdomain

object holder kind of bounded context

object earlier assignment
  relations: holds → bounded context (one)

object job id form kind of artifact

object remedy kind of text

object participle form kind of text

object relation kind of element
  attributes: cardinality
  relations: has → relation phrase (one)

object shared image kind of text

object base grammar kind of file
  relations: has → term (many)

object relation phrase kind of text
  relations: stands for → preposition (one)

object zero count kind of count

object reply result kind of text

object fan-out kind of text
  relations: holds → read object (many)
  relations: holds → trigger referent (one)
  relations: holds → restriction (many)

object replied reason kind of text

object response request kind of text

object replied operation kind of operation

object graph
  relations: holds → graph node | graph transition (many)
  relations: has → entry node (one)
  relations: holds → requirement (many)
  relations: has → node run (many)
  relations: for → operation (one)
  relations: holds → agent model | agent effort (many)

object graph node
  relations: for → operation (one); holds → operation outcome (many)
  relations: ends with → operation outcome (one)
  relations: has → node run (many)

object graph transition
  relations: for → requirement (one); holds → operation outcome | replied reason | precondition (many); leaves → graph node (one); reaches → graph node (one)
  relations: binds → shared referent (many)
  relations: holds → fan-out (many)
  relations: forwards → forwarded referent (many)
  relations: inherits → shared referent (many)

object Mermaid flowchart kind of artifact

object compiler
  relations: has → compile target (many)

object compile target

object gherkin target kind of compile target

object graph target kind of compile target

object graph declaration
  relations: holds → requirement (many)
  relations: for → operation (one)
  relations: has → routing decision (many)

object entry node kind of graph node

object exit node kind of graph node
  relations: for → operation outcome (one)

object missing exit kind of graph node
  relations: for → operation outcome (one)

object shared referent kind of referent
  relations: satisfies → precondition (many)

object node run
  relations: takes → read object (one)
  relations: has → operation outcome (one)
  relations: has → cost (one)
  relations: for → graph node (one)
  relations: has → replied reason (one, optional)
  relations: takes → question (one, optional)
  relations: has → next request (many)
  relations: has → exit node (one, optional)
  relations: takes → next request (many)
  relations: has → agent model (one, optional)
  relations: has → agent tool (many)
  relations: has → agent prompt (one, optional)
  relations: denies → tool call (many)
  relations: has → agent effort (one, optional)
  relations: has → plugin agent (one, optional)
  attributes: agent operation: build | repair | look at | correct | review
  relations: has → digression (one, optional)

object read object
  relations: satisfies → restriction (many)

object forwarded referent kind of referent

object trigger referent kind of referent

object routing decision
  relations: takes → requirement (one)
  relations: takes → operation outcome (many)

object langgraph target kind of compile target

object gap
  relations: holds → operation outcome | replied reason (many)

object gap form kind of artifact

object failure kind of text

object node binding
  relations: for → operation (one)
  relations: has → agent role (one, optional)
  relations: grants → agent tool (many)
  relations: has → plugin agent (one, optional)
  relations: has → run ending (many)

object option kind of code

object indefinite article kind of text
  relations: agrees with → word (many)

object determiner kind of text

object agent tool
  attributes: effect: read-only | writing

object agent prompt kind of text
  relations: holds → agent tool (many)
  relations: holds → slice rule (one, optional)

object tool call
  attributes: effect: read-only | writing
  relations: for → agent tool (one)

object slice rule kind of text

object node setting kind of setting
  relations: overrides → node binding (one)
  relations: has → agent model (one, optional)
  relations: has → agent effort (one, optional)
  relations: has → plugin agent (one, optional)

object step vocabulary kind of file

object artifact name
  relations: identifies → text (one, optional)
  relations: stands for → requirement id (one, optional)

object artifact kind

object artifact title

object artifact status

object link
  relations: for → artifact mention | capability (one)
  relations: for → requirement (one)
  relations: for → item | Python file (one)
  relations: marks → passage (one, optional)
  relations: for → epic | batch (one)
  relations: marks → job statement (one, optional)
  relations: for → test module (one)
  relations: for → requirement id (one)
  relations: for → front page (one)
  relations: for → old number (one)
  relations: marks → purpose (one, optional)
  relations: for → quote | design-decision | review (one)
  relations: for → work page (one)

object page
  relations: holds → text | artifact status (many); has → link (many)
  relations: has → link back (many)
  relations: has → unbuilt mark (many)
  relations: holds → product (one, optional)
  relations: has → search box (one)
  relations: has → note entry (many)

service pages
  operation open(artifact name)  outcomes: returned → the page | refused: artifact name that identifies no text
  operation open front page(front page)  outcomes: returned → the page
  operation search(search phrase)  outcomes: returned → the page
  operation open work page(work page)  outcomes: returned → the page
  operation read data(work page)  outcomes: returned → the data object
  operation read artifact data(artifact name)  outcomes: returned → the artifact data object | refused: artifact name that identifies no text
  operation read listing(artifact listing, search phrase, text part)  outcomes: returned → the artifact listing | refused: artifact listing that does not exist, text part outside the artifact listing
  operation show(text, text part)  outcomes: returned → the text | refused: text that does not exist, text part outside the text

object artifact mention
  relations: identifies → text (one, optional)
  relations: stands for → artifact name (many)

object link back
  relations: for → text (one)

object passage

object invariant kind of text
  relations: has → translation (many); rules out → precondition | joint precondition (many); contradicts → invariant (many)

object joint precondition kind of text

object shipped graph kind of file
  relations: for → operation (one)
  relations: has → graph run (many)
  relations: differs from → graph declaration (many)

object unbuilt mark
  relations: for → requirement (one)

object front page kind of page

object search phrase kind of text
  relations: matches → text (many)

object search box
  relations: holds → search phrase | artifact name (one, optional)

object no matches kind of text

object search result
  relations: for → text (one)

object old number kind of text
  relations: stands for → artifact name (one)

object no product kind of text

object aggregate
  relations: holds → element (many)
  relations: has → derived requirement (many)
  relations: has → root (one)

object use case
  relations: for → operation (one); adds → element (one, optional); removes → element (one, optional)
  relations: cites → design-decision (many)
  relations: serves → job (many)
  relations: has → use case name (one)
  relations: reads → element (one, optional)
  relations: has → derived requirement (many)

object derived requirement kind of text
  attributes: basis: reference | dependent | cardinality | form | presence | whole | part | absence
  relations: for → operation (one)
  relations: has → scenario (one)
  relations: gives → reason (many)
  relations: has → parse (one, optional)

object element form kind of artifact

object root kind of element

use case product.declare actor: adds product actor

use case product.declare job: adds job

use case product.drop actor: removes product actor

use case product.drop job: removes job

use case product.declare subdomain: adds subdomain

use case product.declare context: adds bounded context

use case product.drop subdomain: removes subdomain

use case product.drop context: removes bounded context

object use case name kind of text

object nothing waits on the person kind of text

object work page kind of page
  relations: has → work list (many)
  relations: has → data object (one, optional)
  relations: has → front end (one)

object no batch being built kind of text

object mention list kind of text

object L2

object record kind of file
  relations: concerns → node | item | batch | initiative (one)
  relations: exceeds → file name limit (many)

object slice
  attributes: mark: marked | unmarked
  attributes: status: open | closed
  relations: has → id (one); has → use case name (one); has → bounded context (one)
  relations: has → earlier slice (many)
  relations: waits for → earlier slice (many, derived)
  relations: reworks → design-decision (one, optional)
  attributes: mode: involved | delegated

object work structure kind of text
  relations: has → flowchart (one); has → state diagram (many); has → term table (one)

object work object kind of element
  relations: has → lifecycle (many)
  relations: has → work relation | derived relation (many)

object flowchart kind of text
  relations: holds → work object | arrow (many)

object arrow
  relations: for → relation (one)

object state diagram kind of text
  relations: for → lifecycle (one); holds → transition (many)

object term table kind of text
  relations: holds → term (many)

object work structure page kind of file
  relations: differs from → work structure (one)

object work relation kind of relation

object derived relation kind of relation

object model object kind of element
  relations: inherits → relation (many)

object definition kind of text

object location definition kind of definition

object id form kind of text

object product file kind of file
  relations: holds → product (one)

use case product.declare slice: adds slice

aggregate product
  holds: product actor; job
  holds: product actor; job; subdomain; bounded context
  holds: product actor; job; subdomain; bounded context; slice

graph product.run

service context
  operation run(transaction)  outcomes: done → the transaction | refused
  operation receive(transaction, mode: involved)  outcomes: done → the transaction | refused: transaction running
  operation find upstream use cases(transaction, design-decision)  outcomes: done → every transaction | failed
  operation stub upstream port(transaction)  outcomes: done → the test double
  operation integrate(transaction)  outcomes: done → the transaction | refused: item
  operation change mode(transaction, mode: involved | delegated) by the person  outcomes: done → the transaction

graph context.run

object violation detail kind of text

graph product.pursue

object earlier slice kind of slice

object later slice kind of slice

actor the mailbox watcher kind of agent

object context run
  attributes: status: running | ended
  lifecycle status: running → ended
  relations: holds → transaction (one)

object external dependency

object note entry
  relations: for → shaping note (one)
  relations: precedes → note entry (many)

object line form kind of text
  relations: has → form slot (many); has → tree (one)

object form slot
  relations: holds → element (one, optional); accepts → element (many)
  attributes: necessity: optional | required

object condition slot kind of form slot
  relations: has → comparison slot (one)

object tree

object refusal slot kind of form slot

object setting slot kind of form slot

object negation slot kind of form slot

object second act slot kind of form slot

object owner slot kind of form slot

object parameter slot kind of form slot

object response slot kind of form slot
  relations: has → order slot (one)

object model service kind of element

object model operation kind of element
  relations: admits → recipient (many)

object missing parameter slot kind of form slot

object refusal reason slot kind of form slot

object trigger slot kind of form slot

object agent object kind of model object

object second object slot kind of form slot
  relations: has → determiner slot (one)
  relations: has → relative clause slot (one)

object second condition slot kind of form slot
  relations: has → form slot (many)

object condition negation slot kind of form slot

object condition container slot kind of form slot
  relations: has → determiner slot (one)

object condition member slot kind of form slot

object determiner slot kind of form slot
  relations: has → construct (one)

object relative clause slot kind of form slot
  relations: has → construct (one)

object thing slot kind of form slot
  relations: has → determiner slot (one); has → relative clause slot (one)

object comparison slot kind of form slot
  relations: has → construct (one)

object order slot kind of form slot
  relations: has → construct (one)

object value slot kind of form slot

object intransitive verb kind of element

object requirement title kind of text

object group tag kind of text

object model attribute kind of element
  relations: has → model value (many)

object model value kind of element

object test argument kind of code

object test error kind of text
  relations: has → error line (one)

object test output kind of file

object earlier test output kind of file

object refusal verb kind of element

object self-relation kind of text

object self-comparison kind of text

object interface word kind of word
  relations: spells → element (many)

object interface word list kind of file
  relations: holds → interface word (many)

object check result kind of text
  relations: for → head (one)

object scenario guide kind of text

object scenario guide form kind of artifact

object pytest guide kind of text

object run ending
  relations: for → replied reason (one)
  relations: has → ending rationale (one, optional)

object ending rationale kind of text

object work list
  relations: holds → item | epic | batch (many)

object data object

object data object form kind of artifact

object front end

object work not read kind of text

object short name kind of text
  relations: identifies → design-decision (one, optional)

object judgement list kind of text
  relations: exceeds → answer limit (many)

object answer limit

object contract table kind of text

object artifact field

object connection
  relations: for → text (one)
  relations: has → connection kind (one)
  relations: has → artifact name | artifact kind | artifact title (one)
  relations: has → artifact status (one, optional)

object connection kind kind of text

object artifact data object kind of data object

object artifact data form kind of artifact

use case specification.read capability: reads capability

use case specification.read module: reads module

use case specification.read terms: reads term

use case specification.read adapter contract: reads adapter contract

use case specification.read product: reads product

use case specification.read settings file: reads settings file

use case specification.read index file: reads index file

object text part
  relations: has → next part (one, optional)

object next part

object part notice
  relations: for → next part (one)

object artifact listing
  relations: has → text part (many); holds → listing entry (many)
  relations: fits in → answer limit (many)

object first part kind of text part

object listing entry kind of text
  attributes: closeness: whole name < whole title < name and title < words
  relations: for → text (one)

use case pages.show: reads text

use case pages.read listing: reads artifact listing

object artifact page kind of page
  relations: has → front end (one)

object shop listing kind of artifact listing

object matched passage
```
