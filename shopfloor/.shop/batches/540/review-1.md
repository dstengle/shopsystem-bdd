---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-540/review-1
kind: review
batch: batch-540
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/592
head: e43c5c98e04c8ff4a2c55aac829f069b938dcb55
range: 9590418779e15ffe0d4a01a80eceeb13a7646aa1..e43c5c98e04c8ff4a2c55aac829f069b938dcb55
result: clean
---

# batch-540 review 1

## Verdict

The batch builds i1848's chore as its notes describe it, read from the code: the app with one heading in one MUI theme, light and dark, `npm run check` in the order given, and the suite's test that runs it. No finding holds the merge; two observations.

## Findings

### f1 Minor observation: the shipped bundle carries no licence notice for the packages built into it
- item: i1848
- where: shopfloor/web/vite.config.ts:7
The built app in `plugin/web/` is published with the plugin and contains React, MUI and Emotion code, whose MIT licences ask that the copyright and permission notice go with copies. The risk was that the minified build drops those notices. A case-insensitive search of `plugin/web/assets/index-HeBkDPoy.js` for "license", "licence" and "copyright" finds none, and the change does not touch `plugin/THIRD_PARTY_NOTICES.md`, where the plugin keeps the notice of the superpowers text it adapted. No line of the item asks for it, and that file is outside the chore's files. Fix, in a later item: have the build write the bundled packages' licences into `plugin/web/`, or add them to `plugin/THIRD_PARTY_NOTICES.md`.

### f2 Minor observation: the chore's own check is not among the runs given to this review
- item: i1848
- where: -
The brief's Runs section lists five checks, and none is the chore check `python3 -m pytest -q tests/web/test_front_end.py`. So this review saw no evidence that the types, the lint, the Vitest test and the comparison of `plugin/web/` with a fresh build pass at the head; it read the code only. The brief says `shop work batch done` runs that check, and GitHub's test workflow installs Node 26 before the suite. Confirm that the pull request's test run passed before merging.
