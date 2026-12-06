---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-266/review-1
kind: review
batch: batch-266
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/288
head: f5bc68d3569b7dad5c69480e460ce0eca75f069d
range: d88548a693d321630da4790cdd451fdff698f7a1..f5bc68d3569b7dad5c69480e460ce0eca75f069d
result: clean
---

# batch-266 review 1

## Verdict

The batch builds both items. b1205's retire, reword and apply paths now match an entry with no arrow by its word, and b1189's entailment speed-up passes its chore check. All runs passed at Head and at the base. There is nothing to fix now; two hardening observations follow.

## Findings

### f1 Minor observation: rewording an entry with no arrow into the same text does not keep a different term
- item: b1205
- where: plugin/scripts/backlog_model_edit.py:201
drafting#r136 says the drafting service shall keep a different term (`distinct(x7, x2)` in its reading). `_reword_bare` does not compare the new entry with the layer's own entry. If the new entry is that entry again, the item still records the retirement and adds the same text back, and applying the item changes nothing. The arrowed path refuses this case (`if new == bullet` in `reword_term`). Reproduction: on a layer holding `- **sort** (verb, action): the person orders the notes.`, run `work line <item> --reword-term sort "- **sort** (verb, action): the person orders the notes." --into notebook`. Today it is committed with no refusal. A check before `blocks.retirements.append` would give the same answer as the arrowed path.

### f2 Minor observation: one word with no arrow in two layers falls back to the old refusal
- item: b1205
- where: plugin/scripts/backlog_model_edit.py:192
`_bare` returns None unless exactly one layer holds an entry with no arrow for the word. When two layers hold one, the reword goes on to `_term_at` and refuses with "the item holds no term <word>". That is the message the report (dstengle/shopfloor#1) complained about, and it does not name the ambiguity. No requirement line names this case, and the 0.38.0 upgrade writes each verb in one layer. What I read: the `len(found) == 1` test at line 193 and the fallback at line 181.
