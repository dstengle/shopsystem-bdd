---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-193/review-1
kind: review
batch: batch-193
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/215
head: de254454dad9cdde0a51c86ed442d772e9974f3a
range: 7a6ef312f5db34eb06a22b8f6f1d992cc3d835bc..de254454dad9cdde0a51c86ed442d772e9974f3a
result: clean
---

# batch-193 review 1

## Verdict

The batch builds b952. The skill, the notice (checked word for word against superpowers 7.0.2's `LICENSE`), the two skill edits, the docs and the tests do what its notes say, within its chore files. No test is removed or weakened, and the judgement decisions, 0158 included, are met. The new test file needs no module-map row of its own: the `tests/scripts/` row covers it. Nothing to fix now; three observations.

## Findings

### f1 Minor observation: an only-thinking conversation keeps its idea only when the person stops, quotes nothing and does not say it was kept
- item: b952
- where: skills/brainstorming/SKILL.md:52
The idea is written "when they stop". A person who stops by closing the session sends no further turn, so nothing is kept. The item's reason for this ending is "so a stated intention is not lost", and this repository's `CLAUDE.md` wants a stated intention in the backlog in the same turn. The reworded line also dropped the earlier "and say so", so the person need not be told the idea exists. The quote instruction sits only in the list of the shaping ending, so this path keeps none of their words, while shaping-guarantees r3 has the brainstorming session quote a message when the person prompts it. Shown by reading lines 41-52 and the second commit's patch; not reproduced in a conversation. A later change could write the idea as soon as its open question is known, annotate it as the talk goes on, quote as the other ending does, and tell the person.

### f2 Minor observation: "ask what should be treated differently" does not say differently from what
- item: b952
- where: skills/brainstorming/SKILL.md:52
The sentence was added after card 5 failed twice on its hidden detail, and it passed on the next run. Neither the item's notes nor superpowers' skill has such a question, and it reads as fitted to that card: in another thinking-only conversation a session cannot tell which things are meant. It also tells the session to ask always, beside the rule that a question is asked only when its answer changes what is built. A general wording, such as asking about the cases and exceptions they care about, would serve more conversations.

### f3 Minor observation: the trial's report leaves pass conditions unstated
- item: b952
- where: -
The item's pass conditions include one question a message, no options before the why, no design document, no `docs/superpowers` and no approval asked. The second commit's message reports which skill fired, how each card ended and the hidden details, but none of these. It says openly that card 4's details were not observed in an item, that some details in card 1 reached the item as the session's own calls rather than from a question, and that the cards other than 5 ran on the earlier wording (the item asks only for the failed card to be run again). Shown by reading the messages of 1f1055aba and b3e29a85f; the implementer's reply is not in the brief, so it may say more. The record the batch session files with `shop work record` should state these conditions for each card.
