---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-406/review-1
kind: review
batch: batch-406
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/427
head: dd9bebcc2f8b44e197e3e3fa9812cfcf9cebfa10
range: 38aa8fb3f369c1e5bea2818c63d3644817d105cf..dd9bebcc2f8b44e197e3e3fa9812cfcf9cebfa10
result: clean
---

# batch-406 review 1

## Verdict

The batch builds all seven lines of i1598 (checking r204-r210). Each of the six rules fails the state its line names and names what the line asks for, and r210's state passes. No test was removed or weakened, the feature file is the generated one, the new Python files have their code-map rows, every run passed and the change is under the size limit. Nothing to fix before the merge; three observations.

## Findings

### f1 Minor observation: an aggregate that holds a declared element other than an object, an actor or a service is failed as undeclared
- item: i1598
- where: shopfloor/plugin/scripts/domain_model_aggregates.py:64
The risk was that "an element that no domain model holds" (r204) is read more narrowly than the vocabulary defines it. `spec/vocabulary/specification.md` says an element is "an object, an attribute, a value, a relation, a service, an operation, an event or an actor". `model_facts` gives `model_element` only for objects, actors and services. From reading the code, an aggregate with `holds: a note is filed`, an event the model declares, is failed by `v_aggregate_undeclared` although the model holds that element, and so is a use case's world under r210 with such an element.

The reference page does state the narrower set ("an object, an actor or a service"), and no part planned today (product actor, job) is of another kind, so this does not hold the merge. Fix: either give the facts for the other kinds, or say in the vocabulary or in a line which elements an aggregate may hold.

### f2 Minor observation: an aggregate named after no declared object passes the check
- item: i1598
- where: shopfloor/plugin/scripts/domain_model_aggregates.py:41
The reference page and the vocabulary entry say an aggregate is named after the object that is its root. Nothing checks that name: `element` takes any text after `aggregate`, and `model_facts` uses the name only to label the `aggregate_holds` facts. From reading the code, `aggregate nothing` with `holds: tag` passes `shop spec check` in a model with no object `nothing`, so a misspelt root goes unseen. No line of the batch asks for the check. Fix: a later line, and a rule beside `v_aggregate_undeclared`, for a root that no domain model holds.

### f3 Minor observation: the notes-cli example still says the model holds no rules
- item: i1598
- where: -
The batch rewrites "no rules" in `concepts.md`, `glossary.md` and `reference/domain-model.md`, to say that the model holds the structural rules (decision 0207). `shopfloor/plugin/docs/examples/notes-cli/README.md`, line 147, still reads "The model holds the structure and no rules", and links to the page that now says otherwise. Fix: word it as the reference page does, the structural rules in the model and the domain rules in requirement lines.
