---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-241/review-1
kind: review
batch: batch-241
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/263
head: 684a161c971ab218f8838866a9b58acf6b72f930
range: 57a378adf2dcc4bad904097b7b109e22ffe68e4e..684a161c971ab218f8838866a9b58acf6b72f930
result: clean
---

# batch-241 review 1

## Verdict

The batch does what b1154's chore asks. In `plugin/README.md`, `plugin/docs` and `plugin/skills`, the person's turn is now "type" or "tell", and the session's turn is "replies". No "You say", "talk with Claude", "You talk" or "Talking with Claude" is left. `talking-with-claude.md` was renamed to `working-with-claude.md`. Every link to the page and to its renamed anchors (`#redirecting-or-telling-it-to-stop`, `#the-product-walk-from-what-you-type-to-each-jobs-trace`) was updated, and so were the tests that name it (`test_agents.py`, `test_docs.py`). The tutorial's `**You type:**` headers changed together with `docs_tutorial._said`, `test_tutorial_steps.py` and `tutorial-steps.json`'s `about`. Every commit touches only the chore's paths, and the item's requirement-lines commit (e298e71ef) changes no file. No test was removed or weakened: one test was renamed and still asserts the same thing. The CHANGELOG has no link to the old page, and its past sections keep their wording as the item asks. All runs passed at Head and at the base, and the change is well under the size limit. There are two minor observations.

## Findings

### f1 Minor observation: the code-map row for docs_tutorial still says "You say"
- item: b1154
- where: docs/reference/code-map.md:555
The batch updated the `test_tutorial_steps.py` row (line 556) to "You type". The `test_docs_tutorial.py` with `docs_tutorial.py` row just above it still ends with:

```
`docs_tutorial.sections`, the page's `## ` sections with their You say and steps
```

`docs_tutorial._said` now looks for `type:**`, so this row no longer describes what the file does. The code map is binding, and `docs/reference/code-map.md` is one of the chore's files. The chore's check does not grep it, which is why the check did not catch this. Fix: change "You say" to "You type" in that row.

### f2 Minor observation: one leftover "say so" for the person's input in writing-requirements
- item: b1154
- where: plugin/docs/writing-requirements.md:619
The line reads `If you meant every item, say so, and the form shows an \`every\` box:`. This is the person telling the session what they meant, the same case the batch changed to "tell the session" or "tell it so" in troubleshooting.md, internals-tour.md and working-with-claude.md. The item's check does not cover it, and the other "say" uses on this page are about how a line is worded, which the item keeps. Fix: "If you meant every item, tell the session, and ...".
