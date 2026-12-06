---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-253/review-1
kind: review
batch: batch-253
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/275
head: a6104b8927b268dc52635709fb95cebfe22627de
range: 055a05de17a45ccc2dfd366a763551c7c4a42181..a6104b8927b268dc52635709fb95cebfe22627de
result: clean
---

# batch-253 review 1

## Verdict

The batch builds all four lines of b398. `work line <item> --shared --term` keeps the entry in the item's `### shared model` block. It refuses an entry whose word `spec/vocabulary/shared.md` already has, naming the term (drafting r131, r132). The model block's lay appends the entry to shared.md's `## Terms`, and makes the file with no `module:` when it is missing (applying r70). The readiness bar lays the item, shared block included, so a line that uses the entry's word passes (items r109).

No test was removed or weakened. The `.feature` changes are the ones `features generate` writes, and its `--check` passed. The new files each have a code-map row and stay under 300 lines, and every run passed at both `Head:` and the base. The change is 30 files, +484 -37, under the limit of 1000. I found nothing to fix now: one hardening observation and one polish item, dropped.

## Findings

### f1 Minor observation: --shared also refuses a word the item's own shared block holds, which no line names
- item: b398
- where: plugin/scripts/backlog_shared.py:47
`held` joins the words of shared.md with the words already in the item's `### shared model` block. So a second `--shared --term` with the same word on one item is refused as "the shared vocabulary has the term ... already". r131 names only the shared vocabulary.

The line can be read as the vocabulary once the item is laid, which is also how r109 reads the item. On that reading the guard holds. It also matches `--pack`, which refuses a word its own block holds without a line of its own (g52's precedent), and it keeps a duplicate entry out of shared.md.

Reproduction: on an item, run `shop work line b1 --shared --term "- **the keeper** (proper noun) → actor the person. X."` twice. The second run is refused, naming `the keeper`. A line of its own, or a sentence in drafting's Implementation, would make this refusal one the spec asks for.

### f2 Minor drop: the shared layer's name is now defined in two places
- item: b398
- where: plugin/scripts/backlog_model.py:25
`backlog_model.SHARED = "shared"` is a second copy of `spec_vocabulary.SHARED`. `backlog_shared` and the tests use the `spec_vocabulary` one. `_skeleton` could use `spec_vocabulary.SHARED` too, so the name lives in one place.
