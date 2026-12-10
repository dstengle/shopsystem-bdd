---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-318/review-1
kind: review
batch: batch-318
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/340
head: 2fddce7d70cd344dcb7d71c5bc88b720a700281a
range: ee5e17c2fbb978b3a0ac6b187828c6087b88e71a..2fddce7d70cd344dcb7d71c5bc88b720a700281a
result: clean
---

# batch-318 review 1

## Verdict

The batch builds all nine lines of i1333 (batches r301-r309). `shop work batch status --json` now returns the batch, its tasks, items, workspaces, kept changes, proposed change, review findings, refused finishes and reasons. Each one comes back as an object with its id, its kind, the attributes the domain model gives that kind, and its relations in both directions. The attributes and relation words match `spec/modules/execution.md` and `spec/modules/tracking.md`. The old keys are kept beside the new ones, so existing readers of the JSON are not broken. Every run passed at `Head:`. The change is within the size limit, both new Python files are under 300 lines, and both have a row in the code map. Nothing needs fixing now; there are two observations.

## Findings

### f1 Minor observation: the vocabulary's relation words for the read object form leave out `has` and `for`, which the output uses
- item: i1333
- where: spec/vocabulary/execution.md:150
The definition of "the read object form" lists the relation words as `of`, `in`, `holds`, `on`, `touches`, `cites`, `conflicts with`. The changelog entry gives the same list. The output also uses `has` (the batch, a task, a refused finish) and `for` (a kept change for a review finding):
```
FORM = {"batch": (None, ("status",), ("holds", "has")),
        ...
        "kept change": ("kept changes", (), ("of", "in", "for", "touches", "cites", "conflicts with")),
```
Both words come from the domain model (`kept change` has `for → review finding`, and the batch and task have `has` relations), so the output is right. The list in the definition is just incomplete. Someone writing a graph's read bindings from the vocabulary would not expect those two keys. The definition was copied word for word from the item, and an accepted line or term is not edited in place. A later item could give the full list or drop the list from the definition.

### f2 Minor observation: every `status --json` call now runs `git merge-tree` for each pair of tasks and `git log` for each task
- item: i1333
- where: plugin/scripts/batch_read_form.py:140
`_conflicts` calls `batch_merge.clashes` (`git merge-tree --write-tree`) once for every earlier/later pair of tasks whose branch exists. `_kept` runs one `git log --name-only` per task. So the cost of each `--json` call grows with the square of the number of tasks. This is fine at today's batch sizes, but graph reads that poll the command will pay it on every read. I checked that the plain-text `status` does not use `as_json`, so only `--json` pays it. If polling becomes frequent, a later item could cache the result by branch heads.
