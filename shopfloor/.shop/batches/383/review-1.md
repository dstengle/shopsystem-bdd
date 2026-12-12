---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-383/review-1
kind: review
batch: batch-383
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/404
head: b04c36ef414faffbb48780c40f5fa9c456b6fd5d
range: 0df457c61705a7474cae2635daa29c3a851486c7..b04c36ef414faffbb48780c40f5fa9c456b6fd5d
result: clean
---

# batch-383 review 1

## Verdict

The batch builds all six lines of i1536, and nothing has to be fixed before the merge. There are four observations: three on artifact names written in forms the pages do not read fully, or shown unrendered, and one on the size.

## Findings

### f1 Minor observation: a requirement's full id is refused when opened, and links its capability when mentioned
- item: i1536
- where: plugin/scripts/spec_pages.py:32
Decision 0036 gives a requirement's full form as `capability/<context path>/<name>#r<n>`. `ID` holds no `#`, so `find` matches neither `ID` nor any form of `NAMES` for such a name, and opening it is refused.

In a text, `IDS` matches the part before the `#`. The link therefore goes to the capability, and the `#r<n>` after it is left as plain text.

Read, not run. `spec/decisions/0072-work-list-and-work-show-replace-work-status.md` line 7 holds such ids (`capability/missingmass.io/shopsystem/shopsystem-bdd/work-queue#r34@0.29`). It is the only file I found in `spec/`, the backlog, the batches, the quotes, the epics, the directives or the handoffs that does.

The module's docstring says the id of any of the kinds is read. The vocabulary names only `<capability>#r<n>` for a requirement, so no line is answered wrongly. Fix: let a capability's id take an optional `#r<n>`, and resolve it as the requirement.

### f2 Minor observation: a name at the head of a range, and the later numbers of a list, are no link
- item: i1536
- where: plugin/scripts/spec_pages.py:33
The trailing guard of the mention patterns refuses a name followed by `-` and a word character. That rightly keeps `batch-4-i1` from linking `batch-4`, but it also drops the requirement in `checking r84-r87` or `batches r253-r256`, so neither end of a range links.

In `decisions 0171, 0172` only the first number links, since `0172` alone is no artifact name by the vocabulary.

Read, not run: both forms occur in `spec/decisions/` and `.shop/backlog/`. A person following links meets a name there that cannot be followed. Fix: let a requirement mention be followed by `-r<n>`, and consider linking each number of a list.

### f3 Minor observation: a heading that names an artifact shows its Markdown as written
- item: i1536
- where: plugin/scripts/spec_page_html.py:111
A heading that holds any mention is written by `said` and not `inline`, so its backticks and `**` appear literally.

Read, not run: review findings have headings such as the one below. On that review's page the code spans are shown with their backticks, while a heading with no mention is rendered.

```
### f1 Important fix now: `tools check` fails at Head on b801's blind exception (BLE001)
```

No word or link is lost. Fix: use `said(text, True)` only when the whole heading is one bare name, else `inline(text)`, which links the mentions as well.

### f4 Minor observation: the change is over the size limit
- item: i1536
- where: -
The range changes 1136 lines (+1134 -2) in 19 files, against a limit of 1000. All of it is i1536's, the batch's only item. The largest parts are the renderer (217 lines), the name resolver (179) and the tests (361).
