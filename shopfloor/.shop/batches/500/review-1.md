---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-500/review-1
kind: review
batch: batch-500
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/545
head: 3aa3c0da978c5baa2301750562e291887eff6cdd
range: 4c861d7d2129aef5bf66232073828e9cfad09239..3aa3c0da978c5baa2301750562e291887eff6cdd
result: clean
---

# batch-500 review 1

## Verdict

The batch builds both items: each of the nine lines is met by the code and has a scenario. No test was removed or weakened. The change breaks no `judgement` decision and stays within the size limit. Nothing needs fixing before the merge; two minor points are noted. The brief's runs include no pytest run, so I judged the scenarios and script tests by reading them, not from a result.

## Findings

### f1 Minor observation: the vocabulary still says a determiner slot and a relative clause slot stand only beside a thing slot
- item: -
- where: -
The risk I checked was that the terms the new lines stand on no longer match what the slots do. In `shopfloor/spec/vocabulary/specification.md`, **determiner slot** (line 633) and **relative clause slot** (line 634) are each defined as the form slot "beside a thing slot". **thing slot** (line 635) lists the things it covers, and neither the second object slots nor the condition container is among them.

After this batch, a determiner slot also stands beside a condition container slot (r39, r43) and a second object slot (r44, r46), and a relative clause slot beside a second object slot (r45, r46). The domain model has the new relations, but the definitions were not widened. The glossary in `shopfloor/plugin/docs/work-structure.md` (lines 317, 586 and 717) carries the same text. No behaviour is wrong.

Fix in a later item: word the two definitions as "beside a thing slot, a second object slot or, for the determiner, a condition container slot".

### f2 Minor drop: the docstring of spec_compose.py leaves out i1763's lines
- item: i1763
- where: -
The first line of `shopfloor/plugin/scripts/spec_compose.py` lists the composition lines the module builds and adds only r44 and r45. Its code-map row and the docstring of `spec_compose_cli.py` also name r36 and r40-r43. The docstring of `spec_compose_condition.py`, which holds that code, does list them, so a reader can still find the place.
