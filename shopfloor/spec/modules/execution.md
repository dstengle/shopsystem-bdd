---
id: module/missingmass.io/shopsystem/shopsystem-bdd/execution
kind: module
imports: [tracking, specification, upgrades, measurement, analysis, agents, transactions]
---

# Work execution

## Purpose

Work being done: batches of ready items, their tasks and workspaces, the change put up for review, its reviews and their findings.

```model
object review kind of text
  relations: holds → review finding (many)
  relations: holds → reply (one)
  relations: confirms → review finding (many)
  relations: holds → status reason (many)

object review finding kind of text
  attributes: grade: Critical | Important | Minor; triage: fix now | observation | drop
  relations: on → proposed change (many)
  relations: cites → item (one)
  attributes: status: open | corrected | fixed
  lifecycle status: open → corrected; corrected → fixed; open → fixed
  relations: holds → title (many)
  relations: has → place (one, optional)
  relations: has → finding text (one)

object workspace
  relations: holds → file | repository | kept change | requirement (many); has → workspace name | shared workspace (many)
  relations: has → feature generator (one)
  relations: has → specification (one)
  relations: has → branch (one)
  relations: holds → uncommitted change (many)
  relations: holds → handler (many)

object kept change
  relations: for → review finding (many); touches → file (many); cites → item (many)
  relations: conflicts with → kept change (many)
  relations: merges → branch (many)
  relations: joins → requirement (many)
  relations: writes → passage (many)
  relations: has → merge date (one, optional)
  relations: matches → kept change (many)

object batch kind of file
  attributes: status: building | in-review | awaiting-merge | merged | abandoned
  lifecycle status: building → in-review; in-review → building; in-review → awaiting-merge; awaiting-merge → merged; in-review → merged; building → abandoned; in-review → abandoned
  relations: holds → item (many); has → task | proposed change | review folder | batch plan | kept change | measurement | wall time | session time | token | role | workspace | review (many)
  lifecycle status: awaiting-merge → in-review
  lifecycle status: awaiting-merge → building
  relations: has → batch summary (many)
  relations: has → batch brief (one)
  relations: has → start-up (one)
  relations: has → digression (many)
  relations: has → head (one)
  relations: has → dispatch (many)
  relations: has → test run (many)
  relations: has → refused submit (many)
  relations: has → refused conclude (many)
  relations: has → base revision (one)
  relations: has → graph run (many)
  relations: has → run log (one, optional)
  relations: has → merge date (one, optional)
  relations: precedes → batch (many)
  relations: has → cost (one)
  relations: has → branch (one)
  relations: has → test failure (many)
  relations: has → agent cost (one, optional)
  relations: has → node cost (one, optional)
  relations: has → cost difference (one, optional)
  relations: has → model name (many)
  relations: shares a number with → batch (many)
  relations: has → opening time (one, optional)
  relations: has → opening phase (many)

object batch plan kind of file

object task
  attributes: status: pending | running | done | failed
  relations: has → workspace (many)
  relations: has → test run (many)
  relations: has → refused finish (many)
  relations: has → changelog entry (one)
  relations: has → kept change (many)
  relations: follows → task (many)
  relations: has → agent time (one)
  relations: has → answer (many)

object proposed change
  relations: holds → kept change (many); has → review (many)
  relations: holds → uncommitted change (many)
  relations: holds → place (many)

object review folder kind of file
  relations: holds → findings file (one)
  relations: holds → review brief (one)

object pr-reviewer kind of dispatch

object shared workspace kind of workspace

service batches
  operation open(batch)  outcomes: done → the batch | refused: no shared store, issue host denying access, shared store unreachable, batch being built, batch in review
  operation resume(batch)  outcomes: done
  operation finish(task, batch)  outcomes: done | refused: chore breaking, file outside the chore, kept change touching a feature, Python file adding a layout path, Python file exceeding the size limit, kept change citing no item, breaking scenario, kept change joining a requirement, changelog entry mentioning a retired name, Python file adding a finding, step with no handler, specification violating a rule, audit check breaking
  operation park(item, batch, question)  outcomes: done
  operation submit(batch)  outcomes: done → the proposed change | refused: task not done, kept change citing no item, batch with no base merge, conflicting kept change, breaking scenario
  operation merge(proposed change)  outcomes: done
  operation abandon(batch)  outcomes: done
  operation monitor(batch)  outcomes: returned → the batch
  operation amend(item, review finding)  outcomes: done | refused: item not in batch, uncommitted change in a dependent workspace
  operation configure(setting, setting value)
    outcomes: done → the settings file | refused: setting outside the delivery settings form, setting value outside the delivery settings form
  operation reopen(batch, review finding)  outcomes: done → the review | refused: batch not awaiting merge, batch being built
  operation run(batch) by the person  outcomes: returned → the batch step | done → the batch | refused
  operation brief(batch)  outcomes: done → the review brief
  operation route(node run, batch)  outcomes: returned → every next request and the exit node | refused: graph node outcome no graph transition takes, graph node refused with no next request
  operation end(driving run) by the driver  outcomes: done

service reviews
  operation review(change)  outcomes: done → the review | failed
  operation conclude(review, batch)  outcomes: done | refused: reply outside the findings form
  operation mend(review, slip) by the driver  outcomes: done → the review | failed
  operation read(reply)  outcomes: returned → every review finding | refused: reply outside the findings form
  operation read findings(batch, review finding)  outcomes: returned → every review finding | refused: review finding outside the batch

object capability form kind of artifact

object index form kind of artifact

object virtual environment kind of file

object setting kind of text

object setting value kind of text

object settings file kind of file
  relations: holds → setting (many)
  relations: holds → batch rule (many)
  relations: holds → test invocation (many)
  relations: holds → code rule (many)
  relations: holds → review check (many)

object delivery settings form kind of artifact

object base merge kind of kept change

object batch rule kind of text

object batch summary kind of text

object batch summary form kind of text

object review limit

object amendment kind of kept change

service shop
  operation keep(bounded context, id, project folder, context purpose)  outcomes: done → the bounded context | refused: id outside the product, id kept already, id not in the context id form, project folder outside the shop folder
  operation list(shop)  outcomes: returned → every bounded context
  operation inspect(shop)  outcomes: passed | failed
  operation locate(context folder)  outcomes: returned → the spec folder | refused: layout file not in the layout file form, shop file of a shop folder with no context
  operation locate contexts(shop folder)  outcomes: returned → every context folder
  operation run(plugin tool, context folder)  outcomes: done | refused: two context folders given
  operation converse(conversation message, conversation handoff) by the person  outcomes: done → the conversation answer | failed
  operation route(conversation message, conversation handoff)  outcomes: done
  operation start run(batch)  outcomes: done

actor the driver kind of agent

object findings file kind of file
  relations: holds → reply (one)

object batch step
  attributes: instruction: prepare task | build task | finish task | submit batch | review change | fix finding | fix task | look at failure | park item | abandon batch | stop
  relations: holds → task | batch brief | review folder | findings file | review finding (many)
  relations: holds → agent model (one)

object shop
  relations: holds → bounded context (many); has → product (one)
  relations: has → context configuration (one)
  relations: has → context folder (many)

object fix kind of kept change

object feature generator kind of file
  relations: has → feature (many)
  attributes: responsiveness: responsive | unresponsive
  relations: rewrites → feature (many)

object corpus form kind of artifact

object variable kind of text

object base checkout
  relations: holds → virtual environment (many)
  relations: holds → handler (many)

object context configuration kind of file

object context configuration form kind of artifact

object review brief kind of file
  relations: for → head (one)
  relations: holds → code rule (many)
  relations: holds → lint check (many)
  relations: holds → design-decision (many)
  relations: holds → summary (many)

object head

object context folder kind of file
  relations: holds → layout file (one)
  relations: holds → repository (many)
  relations: has → context name (one, optional)
  relations: holds → settings file (one, optional)
  relations: holds → batch (many)

object layout file kind of file
  relations: has → spec folder (one)
  relations: has → shop directory (one)

object layout file form kind of artifact

object spec folder kind of file
  relations: holds → design-decision (many)

object default layout kind of text

object shop file kind of file
  relations: holds → context folder (many)

object project folder kind of context folder
  relations: holds → index file | shop directory | pytest configuration (many)
  relations: holds → context scaffold (one)

object pytest configuration kind of file

object shop folder kind of context folder
  relations: holds → shop file | index file (one)
  relations: holds → project folder (many)
  relations: holds → product file (one, optional)

object issue host
  attributes: access: granted | denied

object code rule kind of text

object layout rule kind of code rule

object size rule kind of code rule

object review check kind of text

object agent role kind of setting
  relations: has → agent model (one)
  relations: has → agent effort (one, optional)
  relations: has → plugin agent (one, optional)

object implementer kind of agent role

object fixer kind of agent role

object reviewer kind of agent role

object shaper kind of agent role

object judge kind of agent role

object runner kind of agent role

object agent model kind of setting value
  attributes: variant: haiku | sonnet | opus

graph batches.run

object refused finish
  relations: has → reason (one)

object changelog kind of file
  relations: holds → changelog entry (many)

object changelog entry kind of file

object read object form kind of artifact

object next request
  relations: for → operation (one)
  relations: holds → referent (many)

object open question kind of question
  relations: on → task | review finding (one)

object refused submit
  relations: has → reason (one)

object findings form kind of artifact

object status reason kind of text
  relations: for → review finding (one)

object batch brief kind of text
  relations: holds → chore (many)
  relations: holds → batch rule (many)
  relations: holds → batch summary form (many)
  relations: holds → test invocation (many)
  relations: holds → lint check (many)
  relations: holds → audit check (many)
  relations: holds → chore check (many)
  relations: holds → design-decision (many)

object refused conclude
  relations: has → reason (one)

object plugin tool
  relations: has → context folder (one, optional)

object chore check kind of text
  relations: holds → workspace (many)

object correction
  relations: for → review finding (one)

object graph library
  attributes: presence: installed | missing
  relations: has → version (many)
  attributes: availability: available | unavailable

object langgraph kind of graph library

object agent effort kind of setting value

object plugin agent kind of text

object driving run
  attributes: status: running | ended | lost
  lifecycle status: running → ended; running → lost; lost → ended
  relations: holds → batch (one)

object compiled graph kind of file
  relations: for → base revision (one)
  relations: has → graph run (many)

object graph run
  relations: has → operation outcome (one)
  attributes: ending: done | refused | broken

object driving instruction kind of text
  attributes: chosen driver: graph runner | batch workflow

object test invocation kind of text
  relations: holds → virtual environment | variable (many)
  relations: holds → workspace (many)

object retired name

object lint check kind of text

object audit check kind of text
  relations: breaks in → workspace (many)

object slip kind of text

object place kind of text
  relations: has → excerpt (one, optional)

object merge date kind of text

object pull request

object conversation message kind of text
  relations: has → conversation route (one, optional)
  relations: has → conversation handoff (one, optional)
  relations: asks for → item (many)
  relations: asks about → directive (many)

object conversation handoff kind of text

object conversation answer kind of text
  relations: holds → batch | item | question | reason (many)

graph shop.converse

object finding text kind of text

object excerpt kind of text

object later item kind of item

object settler kind of agent role

object prior change kind of text

object reopened task kind of task
  relations: waits for → prerequisite (many)

object context check kind of setting
  relations: watches → file (many)
  relations: has → test (many)

object route rule kind of text
  relations: matches → conversation message (many)
  relations: has → conversation route (one)

object conversation route
  attributes: destination: recall | keep | discuss | decide | shape | build | investigate | reports | release | session | ask | answer
  relations: permits → tool call (many)
```
