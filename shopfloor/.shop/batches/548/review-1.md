---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-548/review-1
kind: review
batch: batch-548
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/600
head: 45bb470f9906e3d7428f5837fde5f6732faacd4f
range: aec36822c92cda23a81c86fca1322dd83b15384d..45bb470f9906e3d7428f5837fde5f6732faacd4f
result: clean
---

# batch-548 review 1

## Verdict

The batch builds all seven lines of i1861, with nothing to fix before the merge. There is one observation: a skill the change does not touch now describes the old brief.

## Findings

### f1 Minor observation: deciding-a-screen still says every brief tells the implementer to read the judgement decisions
- item: i1861
- where: -
The risk I checked was a text that still relies on the implementer reading the whole list of judgement decisions, which this batch removes. `plugin/skills/deciding-a-screen/SKILL.md:51` does:

```
A judgement decision is followed by every agent that writes code (each brief tells it to read them), so the screen is built to it.
```

After this change that is false. The batch brief holds only the decisions an item is linked to, and the review brief adds only the summaries of those for any code. The skill's step 7 cites the screen's decision by `shop work annotate` alone, which does not write the item's `decisions:` header. So the decision's text reaches neither brief unless someone also runs `shop work link decision`.

The implementer is partly covered: its definition tells it to read a decision its item names besides the linked ones, and the Look note names this one. The reviewer's definition has no such instruction, so the review can miss a screen built against the person's pick.

Fix: in step 6, drop the claim. In step 7, add `python3 <scripts>/shop work link decision --item <item> --decision <short name>` beside the annotation.
