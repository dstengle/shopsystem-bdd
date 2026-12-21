---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-21-open-issues-and-the-optimizations-left-after-batches-487-523
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-21
---

# Open issues and the optimizations left after batches 487-523

# Open issues, and the optimizations left after batches 487-523

Asked for by the person on 2026-12-21: review the open GitHub issues and see what other optimizations there are. Evidence: the open issues of both repositories, the measurements of batches 487-523, 170 agent transcripts of those batches, the diffs of their 33 merge commits, and timed runs of `spec parse`.

## What the issues hold

- shopsystem-bdd#213 (driver waits, mechanical steps) is the only open issue about cost or time. b635, b1002, b1003 and b1004 are delivered. In batch-523 planning cost $0.09 (the issue measured $1.31) and the review wait was 4 s (the issue: about 1 min 47 s).
- The five open reports of dstengle/shopfloor each have an item: #14 i1740, #15 b243, #17 i1742, #5 b577, #6 i1299. All are ideas but i1299, which is shaped and has waited on the reporter's answer since 2026-12-09.
- shopsystem-bdd#2 to #14 are requests of 2026-10-26. `work list` shows only #2 (q14) live. Several name commands since removed (`work run`, `initiative-round`).

## Where the time and cost stand

- The recommendations of 2026-12-18 with items i1732 to i1738 are delivered. The merge wait of batch-523 was 11 s.
- Agents of batches 487-523: implementing $116.86, review about $29, fixing about $8.
- 14 of 106 implementer sessions grew past 200,000 tokens of context. They cost $54.18, 46% of implementing: $3.87 each against $0.68 for the others.

## Optimizations left

1. **A refused line's hint.** A refusal on a prefix not yet cached took 9.7 s and 24.6 s, a line that parses 1.3 s. Profiled on another line, the hint was 10.2 of 12.2 s: `spec_follow4._next` parses the prefix again with each of about 160 candidate words. `readiness_bar.py:78` and `request_lines.py:42` pay for that list and print only the prefix and nearest words. Related item: i1725.
2. **Large implementer sessions.** Split a large item before its batch (i1219), or manage what an implementer's context holds (i1526).
3. **The review diff.** `docs/reference/code-map.md` is 18% of the text of the 33 diffs, 726,169 characters for 35,188 of changed words, since a row is one long line; it was 70% of batch-523's. Generated features, corpus, work-structure.md and group_ids.json are another 16%. `batch_brief.py:273` writes the diff. No item found.
4. **The whole suite at review.** Steady at about 134 s a run. b1198 (checks run twice) and b1202 (long tests) are ideas.
5. **A cheaper reviewer.** Haiku named every seeded defect at 0.03 of the cost on a small sample, and failed 4 of 20 on form and places; a larger, subtler trial is due (i1226). The implementer stays on Opus (decision 0202).

## Limits

The saving of 3 is not measured: reviewers do not always read the whole diff. The requests #3 to #14 were not checked one by one against today's behaviour. The unprofiled timings are one run each.
