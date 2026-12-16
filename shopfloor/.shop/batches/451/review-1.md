---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-451/review-1
kind: review
batch: batch-451
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/483
head: e2f77bb25fba543e9367de19956a4e30df53317e
range: 368b22d932ec7881ffce7baa004822e7f94effed..e2f77bb25fba543e9367de19956a4e30df53317e
result: clean
---

# batch-451 review 1

## Verdict

The batch builds i1681. Every vocabulary entry and model object that its requirement lines give is in the change, worded as the lines give them. These are slice, the noun go-ahead, bounded context, pull request, review finding apart from the lint finding, and job's has → slice. They also include the reworded job, use case, capability, design-decision, record, epic, epic start, epic.status, context request, question, item, observation and the go-ahead attribute. The old entries are taken out. One plugin script, `spec_rgl_vocab.py`, changes so that the new noun go-ahead does not break the frames `gives the go-ahead to <item>` and `withdraws the go-ahead of <item>`. The batch's commit 9150a1117 refused items#r150 and r151 under the new vocabulary, and 699a53b60 made them read again. The grammar corpus and `cli.toml` end the range as they were at the base, so no existing reading changed. Every run passed at `Head:` as at the base. No `.feature` file or test is touched, no Python file is added, and the change is well under the size limit. There is nothing to fix now. I raise one observation.

## Findings

### f1 Minor observation: the new frame reading has no test of its own
- item: i1681
- where: plugin/scripts/spec_rgl_vocab.py:137
`written` and `_tokens` add a second way to read a verb's `Frame:`. A word outside angle brackets stays fixed even where it names a kind, and `pieces` is used only when that reading fails. The only things that use this path are the corpus readings of items#r150 and r151, and those lines merely stay as they were at the base. No test under `tests/scripts/` calls `written`. Two of its cases are never exercised: two slots with no fixed word between them, which it refuses, and written tokens that do not line up with the frame's words, which falls back to `pieces`. So a later change could break this path and only a corpus difference on those two lines would show it. Suggested hardening: add a case beside `tests/scripts/test_spec_frames_fixed.py`. It would give a vocabulary in which a frame's fixed word is also a noun term, and assert that the frame reads with that word fixed and its slot as the kind.
