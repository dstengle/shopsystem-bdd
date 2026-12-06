---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-258/review-1
kind: review
batch: batch-258
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/280
head: b6c576bc17b373385d7a477075371bc838a0e9fd
range: 58f40dc3f3f716b7ac8a224c09dadef9a02d926e..b6c576bc17b373385d7a477075371bc838a0e9fd
result: fix-now
---

# batch-258 review 1

## Verdict

The batch builds all four items. One finding needs fixing: grammar 4 reads b206's new line checking#r190 wrongly, so its logical form and its generated scenario say an element belongs to itself.

## Findings

### f1 Important fix now: r190's logical form and scenario say the element belongs to itself
- item: b206
- where: features/checking.feature:61
r190 says "... the term spells an element and no term means the element and another element belongs to the element". The element meant here is the one the term spells (x3). Grammar 4 reads "the element" as "another element" itself. The corpus reading at grammar/corpus/spec/checking.md:158 has:

```
    distinct(x5, x3)
    belong(subject: x5, to: x5)
```

`shop features generate` writes that reading into the g190 scenario:

```
    And an element e2
    And the element e2 belongs to the element e2
```

So the requirement's checked form says nothing about an element declared under the object the base kind spells. The scenario's Givens describe a self-relation that no domain model has, and the logical form of the line is wrong. The handler (tests/scenarios/checking_handlers_base.py) ignores the Givens and builds the right world, so the test passes and hides the misreading. The line is new in this batch and not yet merged, so it can be reworded on b206's branch. Fix: reword r190 so that the anaphor reaches the spelled element, and check that the corpus reads `belong(subject: x5, to: x3)` and the scenario reads "the element e2 belongs to the element e1". One way is to name the element first, for example "... an element belongs to the element that the term spells ...". The other way is to fix grammar 4's resolution of "the K" after "another K" and add a construct case for it. Then regenerate the feature.

### f2 Minor observation: the relabelling regex now spans lines inside one bullet
- item: b99
- where: plugin/scripts/upgrades/migrate_upgrade_frames.py:21
With `re.DOTALL`, `[^)]*` and `.+?` can now cross the newline inside a joined bullet. In a bullet whose bold text is followed by plain words and whose continuation line has `**y** (z):`, or whose label's `(` is closed only on a later line, a span that is no label gets relabelled. No glossary in the fixtures has this shape. Reproduction: `relabelled("## Glossary\n- **x** is\n  like **y** (kind): z.\n", "Glossary")` reads `(kind)` on the continuation line as x's label.

### f3 Minor observation: the readiness bar does not report a necessity as unread
- item: b196
- where: plugin/scripts/readiness_bar.py:177
`spec_solve.unread` reports necessities only when `necessities=True`, and only `spec logic` (model_report.cmd_logic) passes it. The readiness bar still accepts an "always/never" line as fully read. consistency#r51 asks this only of the examine request, so this is not a fault of the batch. It is recorded so that the bar's handling of necessities is decided on purpose.
