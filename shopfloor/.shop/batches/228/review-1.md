---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-228/review-1
kind: review
batch: batch-228
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/251
head: cecc9517027143226f54c7929d9c7bfeaf7ff1ac
range: 1d3e417790fb1fd9984df90660fd1141a597182d..cecc9517027143226f54c7929d9c7bfeaf7ff1ac
result: clean
---

# batch-228 review 1

## Verdict

The batch builds b1084 as its notes and decision 0172 describe. `release/publish.py` refuses publishing unless the tag is on main, plugin.json gives the version and CHANGELOG.md has a section for it. It splits `plugin/` at the tag and pushes the split to the published main without force, refusing a non-fast-forward. It pushes the tag on the split commit, and makes the GitHub release with that CHANGELOG section as its notes, keeping GH_TOKEN from gh. A second run changes nothing, and `--check` exits 1 naming the newest tag and the published main when the published repository is behind.

The test covers every case the notes ask for and uses no network. The code map has rows for all four new files. Every file is under 300 lines, every check in `## Runs` passed at Head, and the change is +489 lines, under the 1000 limit. The release-notes pattern matches the real CHANGELOG headings (`## 0.51.0: ...`). No finding holds the merge; there are two observations.

## Findings

### f1 Minor observation: publishing a version older than the published main can be refused as a non-fast-forward
- item: b1084
- where: release/publish.py:88
`remote_moves` first asks whether the split is already in the history of the published main (`shop.contains(split, main)`). In a clone that has never fetched the published main, that commit is not local, so the answer is False. It then fetches the main and asks only the opposite question, `shop.contains(main, split)`. When the published main is already ahead of the split, this is also False, so the script refuses with "non-fast-forward". The right result is to push only the tag.

The fetch is also run with `check=False`. If it fails, the outcome still says non-fast-forward when the real cause was the fetch.

Reproduction (what I read):
1. Publish 0.2.0 from one clone.
2. In a fresh clone, run `python3 release/publish.py 0.1.0`.
3. The script refuses, although the 0.1.0 split is an ancestor of the published main.

No line names this case, and the tests always publish in version order from one repository.

Hardening: after `fetch_main`, check `shop.contains(split, main)` again before refusing, and report a failed fetch as `failed`.

### f2 Minor observation: a refusal exits 1, where decision 0156 has a refusal exit 0
- item: b1084
- where: release/publish.py:155
Decision 0156 (judgement tier) says every command exits 0 when it ran and gave its response, a refusal included. Decision 0172 and the item's notes do ask for exit 1 when `--check` finds the published repository behind. Neither says what exit code a publish refusal should have, and the script returns 1 for it.

This is not wrong today: the script is the shop's own release tooling outside `plugin/`, not a `shop` command, and 0172 itself departs from 0156 for `--check`. If refusals are meant to follow 0156 here too, the place to say so is a line in 0172 or in the CLAUDE.md change that directive-17 will make after the merge.
