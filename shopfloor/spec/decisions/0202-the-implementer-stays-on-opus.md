---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-implementer-stays-on-opus
kind: design-decision
summary: "The implementer's default model stays opus: Sonnet holds Opus's quality at half the cost on the evaluation's small tasks, but both batches built on it needed a round of fixes that used up the saving"
date: 2026-12-12
status: accepted
tier: judgement
verified_by: [judgement]
---

# 0202. The implementer stays on Opus: on real batches Sonnet's saving is spent on fixes

## Context

The evaluations of 2026-12-12 compared the implementer on the notes sample. Sonnet 5.5 passed 36 of 36 attempts as Opus 5.5 did, at 0.48 of the cost, and asked rightly in 24 of 24 attempts of two contradictions. Haiku 5.5 asked rightly in 1 of 23 attempts of the contradiction that no test shows, and in 11 of 12 of the one a test shows. Whole graphs with their builders on Sonnet ended right in 10 of 10 at 0.71 of the cost, with repairs or a second review in 3 of 10 against none on Opus.

Two batches of this repository were then built on Sonnet, with fixes and reviews on Opus. Their first reviews held two and three findings to fix, where the first reviews of the nine Opus batches of that night held none in seven and one in each of two. Building, fixing and review together cost 3.87 dollars for 1629 changed lines and 5.29 for 1091; the two Opus batches nearest in size cost 3.68 for 1493 and 4.24 for 1165. The batches differ in difficulty, and two are few.

## Decision

The implementer's default model stays `opus`, in the plugin and in this repository. Sonnet is not the default while its batches need a round of fixes that Opus's do not: what its builds save is spent on the fixes and the second review, and each finding is one more that the review may miss. A repository may still set `[agents] implementer` to `sonnet`. Haiku builds nothing by default, as it builds over a contradiction that no test shows.

A default is changed on an evaluation that tells the models apart at the work a batch holds, not on one where both pass every attempt, and on real batches whose first reviews hold no more findings to fix than Opus's.

## Alternatives

- Sonnet as the default, on its half price in the evaluations: their tasks are small and both models pass every attempt, so they do not show what the two real batches showed.
- More batches on Sonnet before deciding: possible at any time by the setting; until then the default is the one whose reviews are cleaner.
