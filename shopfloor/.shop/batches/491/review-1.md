---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-491/review-1
kind: review
batch: batch-491
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/536
head: dfd0f4f9fd34ad9ba5b3ab6a7cb1bfe7ae54c99e
range: 0677c4fd8976c98ba6ad1da5f5acc34c9b7339de..dfd0f4f9fd34ad9ba5b3ab6a7cb1bfe7ae54c99e
result: clean
---

# batch-491 review 1

## Verdict

The batch builds both items. `shop spec slots` lists every slot with its necessity and what it accepts (composition r4, r5). `shop work line` keeps the composed sentence, or refuses the form as `shop spec compose` does (drafting r151 to r154). Nothing needs fixing before the merge. No test is removed or weakened, the code map has its rows, every run passed, and the change is under the size limit. Two observations are recorded.

## Findings

### f1 Minor observation: a state in the form hides the attributes the thing admits
- item: i1743
- where: plugin/scripts/spec_compose_slots.py:53
The risk I checked was composition r5 read literally: while a slot holds an element, every element that element admits is returned. The new entry for "admit" says a thing admits "each of its attributes and states". With `{"condition thing": "item", "condition state": "stall"}`, `by_state` is true, so `condition attribute` and `condition value` are listed as accepting nothing. The attributes that `item` admits are then returned nowhere.

This agrees with r4 and with `Builder.condition`, which refuses an attribute or a value beside a state, naming nothing it accepts. `commands.md` documents it and `test_a_filled_slot_narrows_the_slots_after_it` asserts the empty value slot. The behaviour is the useful one, and only the vocabulary entry is looser than the code. A later item could say in the entry that a state held by the form leaves the attribute and the value nothing to admit.

### f2 Minor observation: the shaping skill offers the line form without naming the command that lists its slots
- item: i1743
- where: plugin/skills/shaping-items/SKILL.md:60
The paragraph tells a session that `shop work line` takes the JSON object `shop spec compose` takes, but does not mention `shop spec slots`. A search of `plugin/skills` and `plugin/agents` for `spec compose` finds only this paragraph, and the batch's change to the skill adds no mention of `spec slots`. A session following the skill therefore learns the slots only from a refusal or from `commands.md`, although i1743 exists so that it can ask for them. No requirement line asks for the mention. Adding "`shop spec slots '{}'` lists its slots and what each accepts" to that sentence would do it.
