---
id: module/missingmass.io/shopsystem/shopsystem-bdd/tracking
kind: module
imports: [specification, upgrades, execution, analysis, measurement, transactions]
---

# Work tracking

## Purpose

Work to do: the backlog's items and their lines, the context requests between bounded contexts, and the person's quotes and directives.

```model
object context request kind of text
  attributes: status: open | awaiting-asker | awaiting-upstream | accepted | delivered | refused | withdrawn; side: asker | upstream
  relations: has → request line | thread | turn (many); holds → entry | request line (many); addresses → bounded context (many); originates from → bounded context (many); for → context request (many)
  relations: has → title (many)
  relations: has → short title (one)
  relations: has → first mention (many)
  relations: has → job-thread (one, optional)

object request line kind of text
  attributes: line outcome: accepted | rewritten | refused | withdrawn | question
  relations: has → line reason (many); counters → request line (many)

object question kind of text
  relations: on → item | context request (many)
  relations: holds → replied reason (one, optional)

object answer kind of text
  relations: on → item (many)

object session kind of agent
  relations: has → workspace | transcript (many)
  relations: works in → context folder (one)
  relations: runs → plugin (one)
  relations: replies to → conversation message (one, optional)

object item kind of file
  attributes: status: shaped | ready | in-batch | delivered | refused | withdrawn | idea | needs-input | refined; provenance: human | self | other-bounded-context | product | not-known; value: low-value | medium-value | high-value; urgency: low-urgency | medium-urgency | high-urgency; size: small | medium | large
  lifecycle status: idea → refined; refined → shaped; refined → idea; shaped → idea; shaped → ready; ready → shaped; ready → in-batch; in-batch → delivered; in-batch → needs-input; in-batch → ready; needs-input → shaped; idea → refused; refined → refused; shaped → refused; idea → withdrawn; refined → withdrawn; shaped → withdrawn; ready → withdrawn; needs-input → withdrawn
  relations: has → dependency | request line | title | shaping note | scenario | requirement | task | defect (many); holds → relation row | universal condition | upstream entry | given block | requirement | capability | term | requirement id | requirement group | chore (many); proposes → requirement (many); meets → readiness bar | bar check (many)
  relations: holds → model line (many)
  relations: holds → operation table | operation (many)
  relations: exceeds → review limit (many)
  relations: derives from → item (one)
  relations: moves → term (many)
  relations: holds → module | driven port (many)
  relations: imports → pack (many); retires → model line | term (many)
  relations: retires → module (many)
  relations: imports → module (many)
  relations: overflows → names limit (many)
  relations: refers to → report (many)
  relations: displaces → item (many)
  relations: has → short title (one)
  relations: has → first mention (many)
  relations: has → item id (one)
  relations: follows → item (many)
  relations: retires → capability (many)
  relations: precedes → item (many)
  relations: belongs to → capability (one)
  relations: holds → graph line (many)
  relations: cites → quote | design-decision (many)
  relations: has → plain title (one, optional)
  relations: has → benefit (one, optional)
  attributes: go-ahead: granted | withheld
  relations: serves → transaction (one, optional)
  relations: has → specification (one)
  relations: holds → list entry (many)
  relations: refers to → quote | design-decision | context request (many)
  relations: has → origin (one, optional)
  relations: has → scratch copy (one, optional)

object backlog

object quote kind of file
  relations: from → session (many)

object message
  relations: mentions → item | batch (many)
  relations: holds → first mention (many)
  relations: mentions → context request (many)
  relations: mentions → requirement (many)
  relations: holds → code span (many)
  relations: holds → code block (many)
  relations: holds → batch mention (many)

object dependency kind of text
  relations: on → item (many)

object title kind of text

object workspace name kind of text
  relations: holds → item id (one)
  relations: holds → context name (one, optional)

object shaping note kind of text
  relations: holds → old number (many)
  relations: precedes → shaping note (many)

object transcript kind of file

object queued message kind of message

object directive kind of file
  attributes: status: live | promoted | dropped
  lifecycle status: live → promoted; live → dropped
  relations: has → quote (many)
  relations: outlasts → directive age limit (many)

object relation row kind of text

object readiness bar
  relations: has → bar check (many)

object bar check

object chore kind of text
  relations: holds → file (many)

object resolution kind of text

object observation
  relations: concerns → node | item | batch | initiative (one)

object thread
  attributes: status: open | closed; status: open | closed
  relations: on → channel (many)

object entry kind of text
  attributes: side: asker | upstream
  relations: on → context request (one); holds → field | requirement | term | given block (many)
  relations: on → report (many)
  relations: holds → reason (many)

object channel
  relations: holds → thread (many)
  attributes: availability: available | rejecting
  relations: provides → thread (many)

object field kind of text
  attributes: side: asker | upstream

object line reason kind of text

object relation-row form kind of artifact

object upstream-entry form kind of artifact

object example-data form kind of artifact

object universal kind of capability

object idea
object turn
object shared store
  attributes: availability: available | rejecting | unreachable
  relations: has → rejection (one)
  relations: holds → kept change (many)
object brainstorming session kind of session

service backlog
  operation note idea(title, note, origin, provenance)  outcomes: done → the item | refused: git identity missing, origin that does not exist, provenance other than self
  operation shape(item, note)  outcomes: done | refused: item not refined
  operation rate(item, value, urgency, size)  outcomes: done
  operation link(item, prerequisite)  outcomes: done | refused: prerequisite that does not exist
  operation ready(item)
    outcomes: done → the item | refused: item not shaped, bar check unmet, term violating a rule, requirement with no translation, universal condition with no translation, requirement group violating a rule, request line not settled, requirement group joining no graph, requirement covering another requirement, prerequisite not meeting the readiness bar, scenario succeeding in a scratch copy
  operation decline(item)  outcomes: done
  operation withdraw(item, reason)  outcomes: done
  operation answer(item, answer)  outcomes: done
  operation show(item)  outcomes: returned → the item
  operation list()  outcomes: returned → every item
  operation reopen(item)  outcomes: done | refused: item not ready
  operation annotate(item, note)  outcomes: done | refused: item closed
  operation merge(item, successor, reason)  outcomes: done | refused: item closed, successor closed, successor that is the item
  operation retitle(item, title)  outcomes: done | refused: item not open
  operation split(item, requirement)  outcomes: done → the item | refused: item not an idea or shaped, requirement not in the item
  operation allocate(item)  outcomes: done | refused: item not ready
  operation deliver(item)  outcomes: done | refused: item not in-batch
  operation restore(item)  outcomes: done | refused: item not in-batch
  operation suspend(item, question)  outcomes: done | refused: item not in-batch
  operation link report(item, report)  outcomes: done | refused: item that does not exist, report that does not exist
  operation unlink(item, report, quote, design-decision)  outcomes: done
  operation list reports()  outcomes: returned → every report
  operation answer report(report, answer)  outcomes: done
  operation decline report(report, reason, original)  outcomes: done
  operation take in(report)  outcomes: done → the item
  operation take in to(report, item, shaping note)  outcomes: done
  operation display(message)  outcomes: returned → the message
  operation place(item, capability)  outcomes: done | refused: capability that does not exist, item closed
  operation describe(item, plain title, benefit)  outcomes: done | refused: plain title exceeding the plain title limit
  operation give go-ahead(item)  outcomes: done
  operation withdraw go-ahead(item)  outcomes: done
  operation refine(item, note)  outcomes: done | refused: item not an idea, no note
  operation send back(item, question)  outcomes: done | refused: item not refined or shaped
  operation link quote(item, quote)  outcomes: done | refused: item that does not exist, quote that does not exist
  operation link decision(item, design-decision)  outcomes: done | refused: item that does not exist, design-decision that does not exist
  operation link origin(item, origin)  outcomes: done | refused: item not open, item that does not exist, origin that does not exist

service context requests
  operation raise(context request, origin, thread, text, bounded context)
    outcomes: done → the context request | refused: job-thread missing, origin beside a thread, text that does not identify this bounded context, bounded context with no channel, repository rejecting
  operation ask(question)  outcomes: done
  operation reply(context request, answer)  outcomes: done | refused: context request asked of this bounded context
  operation offer(context request, capability)  outcomes: done
  operation serve(context request)  outcomes: done | refused: repository rejecting
  operation propose(context request)  outcomes: done
  operation settle(request line, line outcome: accepted | rewritten | refused | withdrawn | question, line reason)
    outcomes: done | refused: context request not this side's turn, request line that does not parse, line reason missing
  operation pass turn(turn)  outcomes: done | refused: context request not this side's turn, repository rejecting
  operation accept(context request)  outcomes: done → the item | refused: request line not settled
  operation resolve(context request)  outcomes: done | refused: context request not accepted
  operation catch up()  outcomes: done
  operation watch(bounded context)  outcomes: notifies → each entry not held
  operation survey(bounded context)  outcomes: returned → every context request
  operation inspect(context request)  outcomes: returned → the context request
  operation suggest(context request, term proposal) by the person
    outcomes: done → the term proposal | refused: term proposal not in the vocabulary-entry form, context request not this side's turn
  operation link(context request, job-thread)  outcomes: done

service conversation
  operation quote(message)  outcomes: done → the quote
  operation prompt(session)  outcomes: done
  operation give(directive)  outcomes: done → the directive
  operation promote(directive, item)  outcomes: done | refused: directive not live, item that does not exist
  operation drop(directive, reason)  outcomes: done | refused: directive not live
  operation read(quote)  outcomes: returned → the quote
  operation hand off(handoff, summary)  outcomes: done → the handoff
  operation take up(handoff)  outcomes: done | refused: handoff not open, handoff that does not exist

actor the person kind of agent

object model line kind of text
  relations: restates → element (one)
  relations: specifies → operation (one)
  relations: holds → member line (many)
  relations: moves to → module (one); leaves → module (one)

object retirement list kind of file
  relations: holds → requirement id | requirement (many)

object domain model kind of file
  relations: holds → model line | operation (many)
  relations: holds → element (many)
  relations: holds → member line (many)
  relations: holds → module | driven port (many)

object operation-table form kind of artifact

object successor kind of item
  relations: replaces → item (many)

object term proposal kind of request line
  relations: concerns → term (many)

object vocabulary-entry form kind of artifact

service drafting
  operation draft(item, relation row, universal condition, universal condition id, upstream entry, given block, requirement id, requirement, capability, module, driven port, line form)
    outcomes: done → the item | refused: relation row not in form, upstream entry not in form, given block not example data, requirement id of no requirement, universal condition id of no condition, chore in the item, capability that exists, form slot holding no element it accepts
  operation recodify(capability, item)  outcomes: done
  operation reword(requirement, text)  outcomes: done | refused: requirement of a capability, form slot holding no element it accepts
  operation remove(requirement)  outcomes: done | refused: requirement of a capability
  operation assign(chore, item)  outcomes: done | refused: requirement in the item
  operation write(term, item)  outcomes: done | refused: term violating a rule
  operation declare(model line, item)  outcomes: done
  operation apply(retirement list, item)  outcomes: done | refused: requirement id of no requirement
  operation expose(operation table, item)  outcomes: done | refused: operation table of no operation
  operation withhold(operation, item)  outcomes: done
  operation retract(capability, item)  outcomes: done
  operation remove model line(model line, item)  outcomes: done | refused: model line not in the item
  operation reword model line(model line, item)  outcomes: done | refused: model line not in the item
  operation remove term(term, item)  outcomes: done | refused: term not in the item
  operation reword term(term, item, capability)  outcomes: done | refused: term not in the item, term violating a rule
  operation write into pack(term, pack, item)  outcomes: done | refused: term in the pack
  operation take out(item, universal condition, upstream entry, given block)  outcomes: done | refused: universal condition not in the item, upstream entry not in the item, given block not in the item
  operation replace(item, universal condition, upstream entry, given block)  outcomes: done | refused: universal condition not in the item, upstream entry not in the item, given block not in the item
  operation move(model line, item)  outcomes: done | refused: model line not in the domain model
  operation move term(term, item)  outcomes: done | refused: term not in the vocabulary
  operation dedicate(requirement group, job, item, requirement)  outcomes: done | refused: job outside the product
  operation import pack(pack, item)  outcomes: done | refused: no such pack
  operation retire model line(model line, item)  outcomes: done | refused: model line not in the domain model
  operation retire term(term, item)  outcomes: done | refused: term not in the vocabulary
  operation reinstate model line(model line, item)  outcomes: done | refused: model line not retired by the item
  operation reinstate term(term, item)  outcomes: done | refused: term not retired by the item
  operation remove import(pack, item)  outcomes: done | refused: pack not imported by the item
  operation reinstate requirement(requirement id, item)  outcomes: done | refused: requirement id not retired by the item
  operation retire module(module, item)  outcomes: done | refused: module not in the domain model, module holding a model line, module holding a term, module holding a requirement
  operation import module(module, capability, item)  outcomes: done | refused: module not in the domain model, module already imported
  operation write into shared vocabulary(term, shared vocabulary, item)  outcomes: done | refused: term in the shared vocabulary
  operation retire capability(capability, item, design-decision)  outcomes: done | refused: requirement of the capability, capability with no design-decision
  operation join graph(requirement group, operation, item, requirement)  outcomes: done | refused: requirement group of no capability and not in the item, requirement of no capability and not in the item
  operation remove graph line(graph line, item)  outcomes: done | refused: graph line not in the item
  operation remove operation(operation, item)  outcomes: done
  operation write piece(piece, item, piece parameter)  outcomes: done | refused: piece parameter the piece does not use

object record context kind of bounded context
  relations: holds → quote | directive (many); records → shop folder (one)

object names limit

object report kind of text
  attributes: status: open | closed
  relations: refers to → item (many)
  relations: has → answer | reason (many)
  relations: duplicates → original (many)

object original

object directive review

object directive age limit

object short title kind of text
  relations: follows → first mention (one)

object first mention kind of text

object item id kind of text
  relations: exceeds → item id (many)

object shared vocabulary kind of vocabulary file
  relations: has → term (many)

object git identity

object code block kind of text

object code span kind of text

object rejection kind of text

object pull first kind of remedy

object epic kind of file
  attributes: status: draft | started | closed; rank (number)
  lifecycle status: draft → started; started → closed; draft → closed
  relations: has → title (one)
  relations: has → goal (one)
  relations: has → quote (many)
  relations: holds → item (many)
  relations: precedes → item (many)
  relations: outranks → epic (many)

object goal kind of text

object prerequisite kind of item

service epics
  operation open(epic, title, goal, quote)  outcomes: done → the epic | refused: no title, no goal
  operation start(epic) by the person  outcomes: done | refused: epic not a draft
  operation join(item, epic)  outcomes: done | refused: epic that does not exist, epic closed, item in another epic
  operation remove(item, epic)  outcomes: done | refused: item not in the epic
  operation close(epic)  outcomes: done | refused: epic closed
  operation show(epic)  outcomes: returned → the epic | refused: epic that does not exist
  operation rank(epic, rank) by the person  outcomes: done | refused: epic that does not exist, epic closed
  operation show roadmap()  outcomes: returned → every epic
  operation draft(release note) by the person  outcomes: returned → the release note
  operation show flow()  outcomes: returned → every flow step
  operation note follow-up(follow-up, item)  outcomes: done → the follow-up
  operation show clusters()  outcomes: returned → every cluster

object release note kind of text
  relations: holds → item (many)

object follow-up kind of item

object item id form kind of artifact

object earlier item id form kind of artifact

object cluster kind of text
  relations: holds → item (many)

object handoff kind of file
  attributes: status: open | taken | superseded
  lifecycle status: open → taken; open → superseded
  relations: holds → plugin (many)
  relations: holds → summary | batch | item | epic | number (many)

object earlier handoff kind of handoff

object summary kind of text

object installed plugin kind of plugin

object graph line kind of text
  relations: for → requirement group (one)
  relations: for → requirement (one, optional)

object file name limit

object names listing kind of text

object plain title kind of text
  relations: exceeds → plain title limit (many)

object benefit kind of text

object plain title limit

object flow step kind of text
  attributes: instruction: refine item | ask the person | shape item | ready item | batch item

object context name kind of text

object job-thread

object go-ahead

object intervening change kind of kept change

object piece
  relations: uses → piece parameter (many)

object piece parameter

object list entry kind of text
  relations: for → requirement (one)

object origin
  relations: names → quote | report | review finding | batch | observation | context request | job | slice | item (one)
  relations: leads back to → origin (many, derived)

object source item kind of item

object opening note kind of shaping note

object scratch copy kind of workspace

object concurrent change kind of kept change

object batch mention
  relations: mentions → batch (many)
  relations: has → context name (one, optional)

object today

object review notice kind of text
  relations: falls on → today (one, optional)
```
