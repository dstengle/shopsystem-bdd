---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-470/review-1
kind: review
batch: batch-470
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/508
head: 43c0c748c102bb6cd6658402781cfb506ce21905
range: c0c35b05f6011c5e31bbfb8ed39b99d4cda56c5c..43c0c748c102bb6cd6658402781cfb506ce21905
result: fix-now
---

# batch-470 review 1

## Verdict

The batch builds r148, r149 and r150 of i1698. `work decision --supersedes` names what cites the decision it supersedes. For each use case that cites it, the command declares an unmarked, open rework slice under each job the use case serves. When no use case cites the decision, it says so and keeps no slice. The scenarios are generated, every run passed, the code map has rows for the new files and the change is within the size limit. There is one finding to fix: an item can be named as citing the decision only because its text holds a longer decision id that starts with the superseded one's id. There are also two observations.

## Findings

### f1 Minor fix now: an item is named as citing a decision when it only names a longer id that starts with that decision's id
- item: i1698
- where: plugin/scripts/decision_cited.py:43
`_item_cites` checks whether an item cites the decision with a plain substring test, `ident in text`. An item that names only a longer id starting with the superseded decision's id therefore counts as citing it. This repository has such a pair:

```
design-decision/missingmass.io/shopsystem/shopsystem-bdd/u4-is-checked-after-every-scenario
design-decision/missingmass.io/shopsystem/shopsystem-bdd/u4-is-checked-after-every-scenario-enforced-by-its-test
```

Superseding a decision like the first would name every item whose notes cite only the second. r148 says the product service names every item that cites the decision. Naming an item that does not cite it is a wrong answer against that line. The `source` comparisons and the number match (`\b`, `\d{4}`) do not have this problem. Fix: match the id only where it ends at an id boundary. For example, use a regex of the escaped id followed by `(?![A-Za-z0-9-])`. Add a test case with two ids where one starts with the other.

### f2 Minor observation: nothing writes the product file's `use_cases` table, so r149 can fire only on a table written by hand
- item: -
- where: plugin/scripts/product_store.py:35
The batch adds `[use_cases."<id>"]` (`name`, `context`, `serves`, `cites`) to the product file's form, and `decision_cited` reads it. No command keeps a use case or gives it `cites` or `serves`. The scenarios write the table directly through `product_store.render`. No line of the batch asks for such a command, so this is not a defect of the batch. Until an item adds one, a real superseded decision always takes r150's path. I checked with a grep for `use_cases` under `plugin/scripts/`: outside `product_store`, only `decision_cited` and the unrelated domain-model files have it. This should be captured as an item.

### f3 Minor observation: the decision is committed before the rework slices, so a refusal while keeping the product file leaves the decision written
- item: -
- where: plugin/scripts/decision_write.py:247
`found` reads the citations before `write`, so an unreadable backlog or product file refuses the request before anything is written. However, `product_rework.rework` commits the product file in a second commit after the decision's commit. If `product_store.kept` refuses there, the new decision and the superseded status are already committed, and the command reports a refusal with no rework slices kept. Today's lines never reach this, because `declare_slice` refusals are caught and named. It is hardening only: the rework could be kept in the decision's own commit, or the refusal could say that the decision was written.
