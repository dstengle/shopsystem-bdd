---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/work-structure
kind: capability
title: Work structure
narrator: the person
group: service
module: specification
specifies: service language
language: codified-2
retired: []
unbuilt: []
---

# Work structure

## Purpose
The work structure of this bounded context, its work objects, the relations between them, their lifecycles and the meaning of each term, drawn from the domain model and the vocabulary as markdown with Mermaid, and kept as a page of the plugin's documentation that never differs from it.

## Behaviour
### [r1] The flowchart of the work structure draws each work object
While the domain model holds a work object, when the person shows the work structure, the specification service shall return a work structure that has a flowchart that holds the work object.

### [r2] The flowchart draws an arrow for each relation of a work object to another that is not derived
While a work object has a work relation, when the person shows the work structure, the specification service shall return a work structure that has a flowchart that holds an arrow for the work relation.

### [r3] The flowchart draws no arrow for a derived relation
While a work object has a derived relation, when the person shows the work structure, the specification service shall not return an arrow for the derived relation.

### [r5] The work structure has a state diagram for each lifecycle of a work object
While a work object has a lifecycle, when the person shows the work structure, the specification service shall return a work structure that has a state diagram for the lifecycle.

### [r6] The state diagram of a lifecycle draws each of its transitions
While a lifecycle of a work object has a transition, when the person shows the work structure, the specification service shall return a work structure that has a state diagram for the lifecycle that holds the transition.

### [r7] The term table gives each noun of the vocabulary with its meaning
While the part of speech of a term is `noun`, when the person shows the work structure, the specification service shall return a work structure that has a term table that holds the term.

### [r8] The work structure page renewed is the work structure
When the person renews the work structure page, the specification service shall keep a work structure page that does not differ from the work structure.

### [r9] A work structure page that differs from the work structure fails its audit
While the work structure page differs from the work structure, if the person renews the work structure page with the audit, then the specification service shall fail the check, name the work structure page and change no file.
