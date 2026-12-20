---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-20-trial-i1748-attempts-per-accepted-line-forms-first-against-sentences-on-0-84-0
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-20
---

# Trial i1748: attempts per accepted line, forms first against sentences on 0.84.0

# Trial i1748: attempts per accepted line, forms first against sentences (0.84.0)

## What was run

Two trial-runner agents on the same ten statements (/tmp/trial-i1748/statements.md), paraphrases of epics#r2, r4, r6, r9, r13, r18, handoffs#r3, r5, r6 and quotes#r3. Neither read spec/capabilities/, features/, tests/ or the backlog. One arm wrote forms first (`spec slots`, `spec compose`) with a sentence fallback, as shaping-items step 2 of 0.84.0 says; the other wrote sentences only (`spec parse`). An attempt is each compose or parse call of a candidate; at most 8 per statement. Each final line was then scored against the reference line it was drawn from.

## Results

| # | ref | forms: route | forms: attempts | forms: against ref | sentences: attempts | sentences: against ref |
|---|---|---|---|---|---|---|
| 1 | epics#r4 | form | 4 | same | 3 | same meaning, other construct (keep the epic whose status is started, no set) |
| 2 | epics#r13 | fallback | 3 | same | 1 | When in place of If |
| 3 | epics#r18 | fallback | 2 | same | 1 | When in place of If |
| 4 | handoffs#r5 | fallback | 2 | same | 2 | same meaning, other construct |
| 5 | handoffs#r6 | fallback | 5 | wrong verb (name for notify) | 1 | same |
| 6 | quotes#r3 | fallback | 3 | same | 2 | same |
| 7 | epics#r2 | fallback | 2 | When in place of If | 1 | same |
| 8 | epics#r9 | fallback | 2 | different for another | 8 | given up (name bound to the other epic) |
| 9 | handoffs#r3 | fallback | 3 | same | 1 | same |
| 10 | epics#r6 | fallback | 4 | same | 1 | same |
| | | 1 form, 9 fallbacks | 30 (3.0 a line) | 7 same, 2 near, 1 wrong | 21 (2.3 a line, 9 lines) | 5 same, 4 near, 1 given up |

Wall time: about 463 s for the forms arm, about 508 s for the sentences arm; both lost 100-150 s to single calls past the tool's 120 s timeout (a cold grammar).

Report #16's baseline was 3.4-4.0 candidates per accepted line by sentence. Both arms did better here (statements given in plain words, by agents that know the language), so the comparison between arms, not with the baseline, is the measure.

## Findings

1. On 0.84.0 the form said only 1 of the 10 statements. Forms first cost attempts (compose calls refused before the fallback) and gave nothing back on the other nine: 3.0 attempts a line against 2.3.
2. Why the form fell back, by statement: a refusal with no reason (2, 3, 7) - `spec slots` names the refusal reason optional but `spec compose` refuses a form without it, a defect of i1745; a trigger actor that is a session (4, 5, 9) - the slot offers only the proper-noun actors; a construct no slot gives (6, 8, 10: every, a relation, and, a negation; 7 also a missing parameter).
3. Where the form did speak, and where the forms arm then wrote sentences close to the form's shape, its lines matched the reference more often (7 same against 5): the If of a refusal and the set of a status came out as the spec writes them. Sentences drifted to a nearby construct (When for If, keep-whose for set) that parses but is a different line.
4. Statement 8 shows the form's promise: the sentence arm gave up after 8 attempts because "name the epic" bound to the wrong epic; a form names its slot's thing.

## What follows

- i1754: the refusal reason optional in compose (the defect, recorded as defect-1 of batch-492).
- i1755: the trigger actor takes any kind of agent (a session).
- i1756: an act's second object (notify X of Y, join X to Y).
- i1746, i1750, i1751, i1752 already cover 6, 8, 10 and 7's missing parameter.
- i1748 stays open: the trial is run again on the same statements once these are delivered, the epic's measure of its goal.
