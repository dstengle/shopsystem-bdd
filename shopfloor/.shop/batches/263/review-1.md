---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-263/review-1
kind: review
batch: batch-263
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/285
head: 1b79a6e94a1ddc9de8d5aa4f1bbcc0a35347accb
range: 8095ecefc05d805c7b445c52b7e3fdd21827be8a..1b79a6e94a1ddc9de8d5aa4f1bbcc0a35347accb
result: clean
---

# batch-263 review 1

## Verdict

The batch builds b207's one line, decisions#r33. `work decision --item <item>` commits the design-decision with a message that ends in the paragraph `Item: <item>`, and it is the same single commit as before. The spec, the model, `cli.toml`, the generated scenario, the corpus reading, the code-map rows and the CHANGELOG all match. Every check in `## Runs` passed, as it did at the base. Nothing needs fixing now; there are three observations.

## Findings

### f1 Minor observation: a refusal of a malformed item that no line asks for
- item: b207
- where: plugin/scripts/decision_write.py:181
`write` refuses an `--item` that is empty, contains whitespace or contains a line break, with `names=["parameter:item"]` and the reason `not one line`. That is a refusal, so it is observable behaviour, and neither r33 nor the model's refusals for `decisions.enter` list it. The model's outcomes still read `refused: no tier, no summary, no wording, design-decision not in force, foundation that refers to no universal condition`. The guard does keep a stray line break from adding fake trailers to the commit message, so it is hardening rather than wrong behaviour. Two loose ends:
- The reason `not one line` is wrong when the cause is a space: `--item "b1 b2"` is one line.
- The name is never checked against the backlog. `--item nonsense` is committed as `Item: nonsense`.

If the guard stays, a refusal line or a model outcome should cover it.

### f2 Minor observation: the batch's runs do not include the scenario tests
- item: b207
- where: tests/scenarios/decision_tiers_handlers_item.py:1
`## Runs` lists only size, `tools check`, features generate/bindings and `spec decisions --check`. Nothing ran pytest. So nothing shown here proves the new g33 scenario passes. That covers the `--item` branch of `work_decision` (`tests/scenarios/decision_tiers_handlers.py:156`) and the Thens `keeps_change` and `cites_item`. I read the handlers and they look consistent. They resolve the Given's item through `step.context["items"]`, check that HEAD's parent is the head recorded before the run, and compare the `Item:` trailers to `[<item stem>]`. Not checked: whether the When step actually gives `step.options` an `--item` entry for the phrase "with the item i1".

### f3 Minor observation: the item's own notes still say r29
- item: b207
- where: -
`.shop/backlog/b207.md` gives the line as `[g29]/[r29]`, and its notes keep the refusal from `work batch start` (`decisions#r29: does not parse at foundation`). The capability now holds it as g33/r33, because r29 was already taken. The item file is under `<shop>/` and outside the change, so this is recorded only. Anyone reading the item will see a different id from the spec.
