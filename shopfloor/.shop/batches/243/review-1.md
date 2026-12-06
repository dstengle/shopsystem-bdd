---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-243/review-1
kind: review
batch: batch-243
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/265
head: 85d345aeec3f409b472b5555c380971757cc939b
range: 5a3cf07c288998e41aa90091b8ffa976759ac82f..85d345aeec3f409b472b5555c380971757cc939b
result: clean
---

# batch-243 review 1

## Verdict

The batch builds b1159's chore: `batch.js` now concludes a review from the pr-reviewer's transcript, which it finds by its meta file, and it writes no findings file. `args.tag` sets the reviewer's description, `building-a-batch` passes a date-and-time tag, and the new tests check the meta lookup, the tag and that no findings file is written. Every commit stays inside the chore's files. No test was removed or weakened, no Python file was added, the change is well under the size limit, and all runs passed as they did at the base. I found nothing that must be fixed now; there are two hardening observations.

## Findings

### f1 Minor observation: without a tag, the reviewer's description is not unique to the run
- item: b1159
- where: shopfloor/plugin/workflows/batch.js:21
If no tag is passed, `TAG` falls back to the constant `'run'`. The description is then `batch-<n> review <k> run`, and `k` is the script's own counter, which starts at 1 again every time the workflow is re-run. A re-run of a batch that was already reviewed therefore gives the same description as the earlier run's reviewer. The lookup takes the newest meta file by mtime, so it normally still picks the right transcript. But if the reviewer returns before its meta file's mtime is newer than an earlier run's (for example, a run that ends with an error), the earlier transcript would be concluded. Hardening: refuse to start without `args.tag`, or fall back to a timestamp taken when the script starts.

### f2 Minor observation: the tag goes into a single-quoted shell argument without escaping
- item: b1159
- where: shopfloor/plugin/workflows/batch.js:71
The `find` command passes `'${name}'` as a single-quoted shell argument, and `name` contains the caller's tag. A tag containing `'` would break the command, and the Haiku runner would report "no reviewer transcript" or run something else. The skill asks for a date and time, so no client sends such a tag today. Hardening: escape the tag, or reject anything outside `[A-Za-z0-9:._-]`.
