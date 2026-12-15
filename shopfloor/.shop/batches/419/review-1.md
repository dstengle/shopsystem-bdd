---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-419/review-1
kind: review
batch: batch-419
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/439
head: 20b0bce3f1011a59c7547b694b94af0371a3118f
range: 7dae8b68ce974e2511e73f2e08119ff65d3328b1..20b0bce3f1011a59c7547b694b94af0371a3118f
result: fix-now
---

# batch-419 review 1

## Verdict

The batch builds i1622 (batches#r462) and most of i1624 (pages#r64, r65). For pages#r63, the link it gives for each product feature opens no page of that feature. One finding to fix, two observations.

## Findings

### f1 Important fix now: the Up next's link for a product feature opens no page of the product feature
- item: i1624
- where: shopfloor/plugin/scripts/spec_page_upcoming.py:55
pages#r63 says the pages service returns "a link for the product feature". `drawn` notes `{"for": name, "opens": name, "kind": "product feature"}` and draws `anchor(name, name)`, which is `<a href="/<feature id>">`. I named the risk that nothing serves that address as a product feature and checked it. `spec_pages.py`'s `NAMES` has no product-feature form: a bare slug such as `stir-soup` is read only by the last form, `capability`. So `/stir-soup` either names nothing or, when a capability shares the feature's id (for example a feature `pages`), opens that capability's page. No `spec_page_*.py` file draws a product feature's page; only `spec_page_batch.py` mentions a feature, and only as text. The link is therefore dead or goes to the wrong artifact. The noted `"opens": name` also claims a page that does not exist. The scenario handler checks only the link's `for` (`then_does`, `linked(page, "product feature")`), so it passes. Fix: give the product feature a page at an address that reads as one, with what `product_show_feature` gives (its items and how many are delivered), and link to that. Add a test that opening the link's `opens` returns the product feature.

### f2 Minor observation: a task's agent time leaves out the subagents that fix its review findings
- item: i1622
- where: shopfloor/plugin/scripts/batch_spend.py:15
`_task_of` counts a subagent for a task only when its description is `<batch> t<k> ...`. In `plugin/workflows/batch.js`, the build and the fix-done and fix-task repairs are labelled that way (lines 110, 119, 189). The review-finding fixer is labelled `${B} fix ${f.finding}` (line 164), so its time goes to no task, although it works on the item's task branch. The module docstring says a task's agent time covers "the task's build and its fixes". Reproduction: during a batch `building` after a review, `shop work batch status --json` gives each `t<k>-agent-time` without the fixer's session time, while `batch-<n>-cost` includes that time. It holds no merge. Either name the task in the fixer's label or narrow the docstring.

### f3 Minor observation: the Up next's empty message is text no line asks for
- item: -
- where: shopfloor/plugin/scripts/spec_page_upcoming.py:12
`NONE = "No started epic holds an item."` is printed when no started epic holds an item. No line of pages (r63-r65) and no Implementation section asks for this text. The same goes for the epic's title in each `upcoming` entry and the `duration` beside `seconds` on an agent time (batch_read_form.py `_spent`). These are presentational, and this is noted so a later line can claim them.
