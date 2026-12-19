---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-492/review-1
kind: review
batch: batch-492
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/537
head: 0fc7e30eabc852fcf8b13871201e0626330bcd39
range: d8de6f1ca61fdc152f4cf04fb842d068a3826511..0fc7e30eabc852fcf8b13871201e0626330bcd39
result: clean
---

# batch-492 review 1

## Verdict

The batch builds all seven requirement lines of i1745 (composition r6 to r12). Nothing needs fixing before the merge. I found no test removed or weakened, no scenario written by hand, and no judgement decision the change goes against. Every run given in the brief passed. Two observations follow: the change is over the size limit, and the capability's Purpose is out of date.

## Findings

### f1 Minor observation: the change is over the review size limit
- item: i1745
- where: -
The brief's Size section gives 18 files, +962 -211, which is 1173 changed lines against a limit of 1000. i1745 is the batch's only item, so it makes all of it. The item's own notes say it may be split by construct when shaped if it passes the limit. Most of the code is in `plugin/scripts/spec_compose.py`, the new `plugin/scripts/spec_compose_facts.py` and `plugin/scripts/spec_compose_slots.py`, and part of that is facts moved from the first file to the second.

### f2 Minor observation: the capability's Purpose still describes only the first slice's slots
- item: i1745
- where: -
The Purpose of `spec/capabilities/composition.md` still says a line form is "an optional condition, a trigger's actor, verb and object and a response's service, verb and object". With r6 to r12 a line form also has refusal, setting, negation, second act, owner and parameter slots, so a reader of the Purpose is told of a narrower form than the lines under it. The change adds the groups g6 to g12 to that file and leaves the Purpose as it was. Fix: name the new slots in the Purpose when the file is next changed.
