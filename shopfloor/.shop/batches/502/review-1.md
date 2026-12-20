---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-502/review-1
kind: review
batch: batch-502
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/547
head: 4e36a2245dd46566b0282976cda92326cf4fdaca
range: cede4d18c9e5218a93ef724596f42c3346aee27c..4e36a2245dd46566b0282976cda92326cf4fdaca
result: clean
---

# batch-502 review 1

## Verdict

The batch builds the four lines of i1759 (scenarios r59 and r60, checking r232 and r233), and I found nothing to fix before the merge. I found no test removed or weakened. The change is within the size limit, the checks under `## Runs` passed, and the new Python files have their code map rows. There is one observation, about a submit gate outside the change that does not know the new form.

## Findings

### f1 Important observation: the submit gate reads every requirement with no group as having no scenario
- item: i1759
- where: -
The risk I checked was a reader of `spec_read.capability(...).groups` that still assumes each id is a `g<n>`. `plugin/scripts/batch_scenarioless.py`, which the change does not touch, is one. It says it reads v_s3 "as model.lp says it", but the batch changes v_s3 in `model.lp` and not this copy of the rule.

```
TAG = re.compile(r"(?<!\S)@(g\d+)(?!\S)")
...
out += ["%s#%s" % (path.stem, g.id) for g in doc.groups if g.id not in tags]
```

A requirement with no group is now in `doc.groups` with the id `r<n>`, and its generated scenario is tagged `@r<n>` alone. `TAG` collects only `@g<n>` tags, so `r<n>` is never in `tags`.

`batch_review.py` calls `batch_scenarioless.check` on the merged tree before the tests run. Once a context holds one service capability written in the new form, every `shop work batch review` there would be refused with `v_s3`, even though `shop spec check` passes and the scenarios exist. The refusal's advice to run `shop features generate` would not clear it.

I read this from the code and did not run it. It does not hold this merge: no line of the batch names the submit, and the commands still write groups. It does block the item's stated aim that one capability can be written this way.

Fix, before any capability is written in the new form (i1761, which restates the scenario checks, is the natural place): match `@([gr]\d+)` in `TAG`. A grouped capability is unaffected, since its group ids are all `g<n>`. Add a test of an ungrouped capability with its scenario, and one without.
