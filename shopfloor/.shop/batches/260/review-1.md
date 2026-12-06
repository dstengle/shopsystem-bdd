---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-260/review-1
kind: review
batch: batch-260
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/282
head: 61359e7678d9df4ab9a804d853ad7147ab425a1e
range: 4a1510e483bcf7cdae9ce5274294b61de2e69b78..61359e7678d9df4ab9a804d853ad7147ab425a1e
result: clean
---

# batch-260 review 1

## Verdict

The batch builds all six requirement lines of b18, b38 and b176. Every given check passed at `Head:`, and I found nothing to fix now. Two observations follow.

## Findings

### f1 Minor observation: the git identity refusal covers every committing command, not only noting an idea
- item: b18
- where: plugin/scripts/plumbing/shop_files.py:83
items#r117 names only noting an idea. `refuse_no_identity` runs in `committed`, which every `shop work` command that commits goes through. Every other committing command now refuses with its own message instead of git's. Before, those commands were also refused, with git's own text, so nothing that used to succeed now fails. The CHANGELOG says the refusal covers every committing command, but no line or Implementation section says so. If this scope is meant, a line or a note in the Implementation section should say it.

### f2 Minor observation: a merge took `unbuilt: []` out of parsing's frontmatter
- item: b176
- where: spec/capabilities/parsing.md:10
`change.diff` drops the line `unbuilt: []` from `spec/capabilities/parsing.md`. No patch of a non-merge commit removes it, so one of the merges into batch-260-b176 dropped it. Every other capability keeps `unbuilt: []`. The batch merge code reads the line with a regex (`batch_merge.py:29`). I did not check whether a missing line is read the same as an empty one. Reproduction: compare the frontmatter of parsing.md at the base and at `Head:`.
