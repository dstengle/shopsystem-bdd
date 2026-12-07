---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-271/review-1
kind: review
batch: batch-271
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/293
head: 95ba8a54addd3f6bf6fb9f924b83aaa1603fe99d
range: a182e06f4eec69fc3c131effb340af78a50c787d..95ba8a54addd3f6bf6fb9f924b83aaa1603fe99d
result: clean
---

# batch-271 review 1

## Verdict

The batch builds all five lines of b1213 (epics#r21, r27, r28, r29, r30). `shop work epic note` lists the delivered items under each epic that holds one, in rank order and with the epic's status, then the delivered items in no epic, and leaves out an epic that holds none. Every run passed at Head and at the base. The size (+422 -10) is under the limit. The new Python file and its test each have a code-map row and are under 300 lines. No test was removed or weakened, and the `.feature` file is the generated one (`features generate --check` passed). I found nothing to fix now, only two observations.

## Findings

### f1 Minor observation: "newest release tag" takes any tag reachable from HEAD
- item: b1213
- where: plugin/scripts/epic_note.py:21
`newest_tag` runs the command below. It returns the nearest tag of any name, annotated or lightweight, not only a release tag.
```
git describe --tags --abbrev=0 HEAD
```
The vocabulary and `commands.md` both say the note starts from "the newest release tag". In a repository that also tags other things (a checkpoint, a `batch-*` marker, an upstream's tag), the note would start from that tag and silently miss items delivered since the last release. Reproduction: tag a release `v0.1.0`, deliver b1, tag `scratch`, then run `shop work epic note`; b1 is missing. Hardening: match only the version tags a release makes (e.g. `--match 'v*'`). Nothing a client does today depends on this.

### f2 Minor observation: the r21 scenario only covers an epic with no items and a repository with no tag
- item: b1213
- where: tests/scenarios/epics_handlers.py:84
The handler treats "the epic e1 holds no item in the release note r1" as a no-op. So in the scenario, e1 holds no items at all, no item is noted, `released` never tags the repository, and the command prints "No item is delivered so far". The line's real case is an epic that holds items that were delivered before the tag, or not delivered at all. Neither the scenario nor `tests/scripts/test_epic_note.py` covers it. I read `note()` (lines 334-342): it filters each epic's items against the delivered set, so the code handles that case. Hardening: give e1 an item that is not delivered after the tag in that scenario, or add a unit case for it.
