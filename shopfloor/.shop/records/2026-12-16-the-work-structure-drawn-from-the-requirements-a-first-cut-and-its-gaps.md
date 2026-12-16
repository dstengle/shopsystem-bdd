---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-16-the-work-structure-drawn-from-the-requirements-a-first-cut-and-its-gaps
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-16
---

# The work structure drawn from the requirements: a first cut and its gaps

# The work structure, drawn from the requirements: a first cut and the gaps it found

Asked by the person (quote-373): take the work structure, which should be fully described in the requirements, and
visualize and document it from them, so a user does not get lost between the terms and their meaning.

## How the first cut was made

Generated, not drawn: the work-structure objects' relations and lifecycles taken from the `model` blocks of
spec/modules/*.md, and each term's meaning from spec/vocabulary/*.md (`- **<term>** (noun) → object <term>. <meaning>`).
The scripts are in this record's folder (extract.py, render.py). Objects taken: product, actor, job, product feature,
use case, bounded context, epic, slice, item, batch, task, finding, context request, request line, quote, directive,
design-decision, record, handoff, observation, report, capability, requirement, question, go-ahead. Derived relations
are left out of the diagram.

## Gaps: where the requirements do not yet describe the work structure, or say it wrongly

1. **slice** is in no model and no vocabulary, though decision 0206 makes it what completes a product feature, and
   epics are delivered in slices.
2. **go-ahead** is an attribute of item (granted | withheld) but has no term; a product feature's mark (marked |
   unmarked) is its other half, and nothing names the two together as what lets an item be built (decision 0213).
3. **epic start** is defined as "the person gives an epic the go-ahead, so that its items flow to delivery", which
   decision 0213 overturned: starting an epic is no go-ahead. epic.status's meaning says the same.
4. **context request** is defined as "the one way work enters a bounded context"; the person's model (messaging
   quote-7, decision messaging 0001) has two ways: a conversation with a person, and a transaction with another
   context.
5. **item** is defined as `.shop/backlog/b<n>.md`, named `b<n>`; items are now named `i<n>` (both still read).
6. **finding** means what ruff, vulture or import-linter report; a pull request review's finding, the batch's sense,
   has no term of its own: one word, two meanings.
7. **bounded context** has no definition at all.
8. **pull request** (the proposed change a batch closes by) is in no model.
9. Several definitions say only where a file lives, not what it means: design-decision ("one file under
   spec/decisions/"), capability, record, observation.
10. **product feature** is declared with its use cases and queries (decision 0209), but the model gives it only
    `serves → job`: no relation to use case or query, and use case has none to it.
11. **epic** has no relation to job or product feature: nothing ties an epic's goal to what the product needs.
12. **product holds product feature** in the model, while the person asked whether a bounded context should own its
    features (open, i1679).
13. **question** is "on a node or a request line"; the model also has it on an item, and a question a context's work
    puts to the person (messaging decision 0001) is not covered.
14. **job** is "a job of the product that a capability of a bounded context serves", which does not say what a job is
    to the person (a job to be done).

## The first cut

```mermaid
flowchart LR
  product["product"]
  actor["actor"]
  job["job"]
  product_feature["product feature"]
  use_case["use case"]
  bounded_context["bounded context"]
  epic["epic"]
  item["item"]
  batch["batch"]
  task["task"]
  finding["finding"]
  context_request["context request"]
  request_line["request line"]
  quote["quote"]
  directive["directive"]
  design_decision["design-decision"]
  record["record"]
  handoff["handoff"]
  observation["observation"]
  report["report"]
  capability["capability"]
  requirement["requirement"]
  question["question"]
  product -- "holds" --> job
  product -- "holds" --> bounded_context
  product -- "holds" --> product_feature
  actor -- "triggers" --> requirement
  product_feature -- "serves" --> job
  bounded_context -- "holds" --> job
  epic -- "has" --> quote
  epic -- "holds" --> item
  epic -- "precedes" --> item
  item -- "has" --> request_line
  item -- "has" --> requirement
  item -- "has" --> task
  item -- "holds" --> requirement
  item -- "holds" --> capability
  item -- "proposes" --> requirement
  item -- "refers to" --> report
  item -- "retires" --> capability
  item -- "belongs to" --> capability
  item -- "cites" --> quote
  item -- "cites" --> design_decision
  item -- "moves forward" --> product_feature
  batch -- "holds" --> item
  batch -- "has" --> task
  context_request -- "has" --> request_line
  context_request -- "holds" --> request_line
  context_request -- "addresses" --> bounded_context
  context_request -- "originates from" --> bounded_context
  directive -- "has" --> quote
  design_decision -- "retires" --> capability
  record -- "concerns" --> item
  record -- "concerns" --> batch
  handoff -- "holds" --> batch
  handoff -- "holds" --> item
  handoff -- "holds" --> epic
  observation -- "concerns" --> item
  observation -- "concerns" --> batch
  report -- "refers to" --> item
  capability -- "has" --> requirement
  question -- "on" --> item
  question -- "on" --> context_request
```

### epic lifecycle

```mermaid
stateDiagram-v2
  draft --> started
  started --> closed
  draft --> closed
```

### item lifecycle

```mermaid
stateDiagram-v2
  idea --> refined
  refined --> shaped
  refined --> idea
  shaped --> idea
  shaped --> ready
  ready --> shaped
  ready --> in_batch
  in_batch --> delivered
  in_batch --> needs_input
  in_batch --> ready
  needs_input --> shaped
  idea --> refused
  refined --> refused
  shaped --> refused
  idea --> withdrawn
  refined --> withdrawn
  shaped --> withdrawn
  ready --> withdrawn
  needs_input --> withdrawn
```

### batch lifecycle

```mermaid
stateDiagram-v2
  building --> in_review
  in_review --> building
  in_review --> awaiting_merge
  awaiting_merge --> merged
  in_review --> merged
  building --> abandoned
  in_review --> abandoned
  awaiting_merge --> in_review
  awaiting_merge --> building
```

### directive lifecycle

```mermaid
stateDiagram-v2
  live --> promoted
  live --> dropped
```

### handoff lifecycle

```mermaid
stateDiagram-v2
  open --> taken
  open --> superseded
```

| term | meaning (the vocabulary's) | module |
|---|---|---|
| product | What the bounded contexts of one product id are built for, with its purpose, its actors and its jobs to be done. Plural: products. This: the product this bounded context belongs to. | specification |
| actor | An element of the domain model that requests operations, declared by a line that opens with `actor`. | specification |
| job | A job of the product that a capability of a bounded context serves. | specification |
| product feature | Something the product can do that a job needs, declared with its id, the jobs that need it and each use case and query it is made of by name (decisions 0206, 0209). Plural: product features. | specification |
| use case | What carries out one operation of a driving port: it loads the aggregate, asks it for the change and saves it, its `use case <service>.<operation>:` line naming the element it adds to or removes from the aggregate that holds it. Plural: use cases. | specification |
| bounded context | **no definition** | specification |
| epic | A goal with a finish that the person states, kept as a file under `.shop/epics/` with its title, its goal in the person's words, the quotes it rests on, the items in it and its status. Plural: epics. | tracking |
| slice | **no definition** | **not in the model** |
| item | One file of the backlog, `.shop/backlog/b<n>.md`: work this bounded context may do, with its requirement lines, its provenance and its ratings, named by its id `b<n>` and its title. | tracking |
| batch | Ready items built together on one branch and closed by its pull request, named `batch-<n>`, kept as the directory `.shop/batches/<n>/`. Plural: batches. | execution |
| task | One unit of a batch plan, built in its own worktree. | execution |
| finding | What ruff, vulture or import-linter reports. | analysis |
| context request | The one way work enters a bounded context: lines that its asker (another context, the product level, or the context itself) proposes to its upstream (the context asked). | tracking |
| request line | One proposed statement of a request, with its line outcome. | tracking |
| quote | A file under `.shop/quotes/` of the person's words cited by another file, with its session, its message and the messages around it. | tracking |
| directive | A file under `.shop/directives/` that cites a quote of the person's words which every session follows until the directive is promoted or dropped. | tracking |
| design-decision | One file under `spec/decisions/`. | specification |
| record | A file under `.shop/records/` whose frontmatter id has a record kind. Not: log entry. | specification |
| handoff | A file under `.shop/handoffs/`, named `handoff-<n>`, that keeps a session's summary and what was in flight when it was written, for the next session to start from. Plural: handoffs. | tracking |
| observation | An entry of `.shop/records/observations.md`, with its id and its date. | tracking |
| report | A fault or a wish that a user of the plugin files outside the backlog, kept by the report's own host, whose record names the items linked to it. Plural: reports. | tracking |
| capability | One file under `spec/capabilities/`, with a group and a narrator. Plural: capabilities. | specification |
| requirement | One codified statement of a capability, named `<capability>#r<n>`, that parses to one tree in the requirement grammar. Not: behaviour requirement, capability requirement, carry, carries, carried, carrying. Redefines: spec. | specification |
| question | An open point on a node or a request line, with its readings and a recommended reading. | tracking |
| go-ahead | **no definition** | **not in the model** |
