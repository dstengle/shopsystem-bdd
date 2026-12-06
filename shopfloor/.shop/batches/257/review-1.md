---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-257/review-1
kind: review
batch: batch-257
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/279
head: 72d0abf245a8ed551c01cd3748ad024d28f2d3f8
range: 4eb06e228bfa9b92a29fc7808b99b99481e26ea3..72d0abf245a8ed551c01cd3748ad024d28f2d3f8
result: fix-now
---

# batch-257 review 1

## Verdict

The batch builds all eight of b101's requirement lines. One finding to fix: `work retire capability` has two refusals that no requirement line asks for. Two observations.

## Findings

### f1 Important fix now: work retire capability refuses two cases no line asks for
- item: b101
- where: shopfloor/plugin/scripts/backlog_retire_capability.py:68
`retire_capability` refuses in four cases. Two of them are what drafting r134 and r135 ask for: the capability holds a live requirement, or no design-decision is given. The other two have no line:
- reason `capability not in the specification`, at line 68;
- reason `design-decision not in the specification`, at line 81.

drafting.md has no Implementation section that gives them. The model's own operation in spec/modules/tracking.md:251 also lists only two refusals:
```
outcomes: done | refused: requirement of the capability, capability with no design-decision
```
So the reasons the code gives are not the ones the model says the operation has. No scenario tests either refusal. plugin/docs/reference/commands.md and the CHANGELOG still document them ("and so is a capability or a design-decision the specification does not hold").

The rest of drafting writes lines for refusals like these, for example r123 for a module the domain model does not hold and r128 for a module import. These two are not cheap to drop, though: without the first, an item could name a capability that does not exist, and its apply would only fail later in `lay`.

Fix: on b101, add a line and a scenario for each refusal, in the form of r123:
```
If the person retires a capability that this specification does not hold in an item, then the drafting service shall refuse the request and name the capability.
```
Add one for the design-decision too, and add both reasons to the operation's `outcomes:` in the tracking model. Or, if they are not wanted, take the two refusals out.

### f2 Minor observation: r185 counts any decision whose id ends in the slug, a rejected or superseded one too
- item: b101
- where: shopfloor/plugin/scripts/model_retired.py:24
`decision_slugs` takes the last segment of every id in `model_decisions.decisions`. I read that function at model_decisions.py:83, and it does not filter by `status:`. The drafting check at backlog_retire_capability.py:81 uses the same set.

Reproduction: retire a capability with `retired_by: design-decision/<slug>`, where that decision has `status: rejected` or `superseded`. `spec check` passes, though no decision in force retires the capability. A decision from another context with the same last segment would also match.

Hardening: count only decisions that are `accepted`, and match the full id when one is given.

### f3 Minor observation: the term for the retire operation says the command names the capabilities that replace it, which it does not
- item: b101
- where: shopfloor/spec/vocabulary/tracking.md:246
The new entry for `drafting.retire capability` says the person names "the design-decision that retires it and the capabilities that replace it, which its batch writes into the capability's frontmatter". The command takes no option for the replacing capabilities, and `lay` writes only `status:` and `retired_by:`. `replaced_by:` is only ever written by hand, and r187 checks it.

Also, in `lay` (backlog_retire_capability.py:100), a capability file with no closing `---` gives `end == 0`. The new fields are then written in front of the whole file.

Fix: when the vocabulary is next reworded, drop "and the capabilities that replace it", or give a later item a `--replaced-by` option.
