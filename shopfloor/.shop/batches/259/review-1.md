---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-259/review-1
kind: review
batch: batch-259
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/281
head: 95aceee419540bee86bbfb7aeacf5e16ae1a2bf2
range: 09c2f2aaebd0d19dc31859b5409d3eb975b28435..95aceee419540bee86bbfb7aeacf5e16ae1a2bf2
result: clean
---

# batch-259 review 1

## Verdict

The batch builds all three items: checking#r191, parsing#r38, scenarios#r52 and upgrades#r67, with upgrades#r30 retired correctly. Every run passed at `Head:` and at the base. The change is 27 files, +417 -52, under the limit. Nothing to fix now; three observations.

## Findings

### f1 Minor observation: the missing-preposition refusal treats any one-word fixed phrase as a preposition
- item: b111
- where: plugin/scripts/spec_refusal4.py:106
`omitted` takes the first fixed word of each frame's first piece as "the preposition". It does not check that word against `spec_frames.PREPOSITIONS`. Take a verb naming an operation whose every frame has a one-word fixed phrase before its object, such as `Frame: <actor> lists all <note>.`. Grammar 4 stops right after the verb on `the person lists the note`. The refusal then reads `the verb list takes its object after all`, which names a word that is no preposition. parsing#r38 is about prepositions only. Hardening: return None unless every first word is in `PREPOSITIONS`. Nothing sends such a frame today: the fixed phrases of b796 are several words, and those already return None.

### f2 Minor observation: the adapter's checking#r190 text was brought into step with its capability by the specification rebuild
- item: -
- where: spec/adapters/cli.toml:1977
Commit 944570b94 (the rebuild that `work` runs) changes the text of `checking#r190` in `cli.toml`. The new text is what `spec/capabilities/checking.md` already said at the base, so the adapter's copy was stale and no requirement is edited. I verified the capability's r190 text in the diff context: it is unchanged. Noted only because no line of the batch names r190.

### f3 Minor drop: upgrades g67's heading and scenario title describe the history, not the behaviour
- item: b1174
- where: spec/capabilities/upgrades.md:1094
The group heading and the generated scenario title read "upgrades#r30 is reworded to the general rule: …". That is the item's title, and it cites a retired id in place of saying what the group guarantees. Something like "An upgrade with no step after the repository's release keeps the new plugin version" would read better. Changing it now means a new group title and regenerated features, which costs more than this polish is worth.
