---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-560/review-8
kind: review
batch: batch-560
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/614
head: 94596a3c2357872215788b48e044f9990aa94016
range: 94596a3c2357872215788b48e044f9990aa94016..94596a3c2357872215788b48e044f9990aa94016
result: fix-now
---

# batch-560 review 8

## Verdict

Tried a third time on 2026-12-22, in clones under /tmp: the routes state, build, release, keep and decide do what they must. investigate kept its record in one run of three.

## Findings

### f7 Important fix now: investigate loses its grant to write once its agent changes folder
- item: i1872
- where: shopfloor/plugin/scripts/conversation_grants.py
The row grants `Edit(.shop/scratch/**)`. Claude Code reads a relative path against the folder the agent stands in, not the one its run began in. In the two runs that failed the agent had run `cd <context folder>/.shop/records` to measure the records, and each write to `<context folder>/.shop/scratch/...` was then denied; in the one that kept its record it had not moved. Seen in the transcripts' `cwd` of each call.

Fix: give the scratch folder by its absolute path, in Claude Code's form for one, `Edit(//<absolute path>/**)`, worked out from the context folder the run is of when the binding is made (`binding`, which `dispatched` can hand its root). Tried with `claude -p`: an absolute rule lets the Write tool write there and nowhere else. The instructions give the same absolute folder. A test holds that the grant is absolute and of the root given, not of the plugin's or the process's folder. The docstring says why.
