---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-523/review-1
kind: review
batch: batch-523
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/566
head: aba6979ad64606dd15e71ab851748b224fae5360
range: e2fded9629ce23e6efa4fd4d69c83f794016b53c..aba6979ad64606dd15e71ab851748b224fae5360
result: clean
---

# batch-523 review 1

## Verdict

The batch builds i1762: the chore's check pattern now matches only the upgrading page and the generated work-structure page, both of which it leaves out. The commit touches only the chore's files and its changelog entry. I checked the rewritten ids, quoted requirement text, removed rule codes and the `--retires <id>@0.29` correction against the code and `spec/`, and they hold. The judgement decisions, `CLAUDE.md`'s rules, the size limit and the runs are met. Nothing needs fixing before the merge; there are three observations.

## Findings

### f1 Minor observation: the plugin's README still says groups of lines serve a job
- item: -
- where: -
`plugin/README.md` is outside the chore's files, so the batch could not change it. Lines 186 and 229 still use the old wording, which the docs index and getting-started page no longer have:

```text
lines, each group of lines serving a job, and checks each one with `shop spec parse` and `shop spec logic`.
- its **requirement** lines, each group serving a job;
```

The README is the published plugin's front page, so a reader meets the old wording first. Fix in a later chore: "each saying the jobs it serves".

### f2 Minor observation: the given block's row of `shop spec forms` still says "a group's fenced given"
- item: -
- where: -
The risk was a leftover in a page the batch rewrites. `plugin/docs/reference/capability-file.md` line 430 still reads "a group's fenced given". I checked `plugin/scripts/model_forms.py` line 138, which holds the same text, so the page quotes the command's current output correctly. The wording has to change in the script, outside the chore's files, and then in the page.

### f3 Minor observation: the remedy given for `v15i` describes a case the rule does not read from an item
- item: i1762
- where: plugin/docs/reference/design-model.md:123
The row now says "An item adds an id a live requirement has; take a new one." In `plugin/scripts/model.lp` line 260 the rule needs an `adds` fact from something whose status is `drafted` or `awaiting-answer`. Neither is a status of a backlog item, and the same page says items are not in the graph. A search of `plugin/scripts/model*.py` found no code that emits `adds`, so the rule appears never to fire today. The old remedy (a retired `g<n>` is back) was no better, so nothing is lost. Fix later: retire the rule, or say in the row that it belongs to the frozen queue of the old system.
