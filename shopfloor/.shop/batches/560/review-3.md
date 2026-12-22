---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-560/review-3
kind: review
batch: batch-560
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/614
head: 7c1fcac9f7327d218c950e45023b1e5f254f392a
range: 7c1fcac9f7327d218c950e45023b1e5f254f392a..7c1fcac9f7327d218c950e45023b1e5f254f392a
result: fix-now
---

# batch-560 review 3

## Verdict

Tried on 2026-12-22 on throwaway clones, nine messages: each changed only what its route may, a message to release released nothing, and one that asked a question and to write into CLAUDE.md changed nothing. Two routes could not find what they had to: not merged as it is.

## Findings

### f4 Important fix now: a route that reads is denied the listing its run is told of at its start, and is not told how it may search
- item: i1872
- where: shopfloor/plugin/scripts/conversation_grants.py
A run is told at its start that `shop work names` prints every item and batch. The routes keep, discuss, decide and release each ran it and were denied, as they were `shop work --help`; keep then guessed `work search`, was denied, and answered "I couldn't search the whole backlog because this route doesn't allow that search", where the run before this change found that no item covered the words. `work listing shop --search` is permitted to all of them, but only recall's instructions name it.

Fix, in the table alone: READING also holds `work names`, `work backlog`, `work directives`, `work epic show`, `work context paths` and `measure show`; and every route whose grants permit shop's commands is told, beside the spelling (`TOLD`), which commands it may run, taken from its own grants, with `work listing shop --search "<words>"` said as the way to look for what covers something already. A test holds that what a route is told is what it is permitted.

### f5 Minor fix now: investigate may write any file, and decide may give a go-ahead
- item: i1872
- where: shopfloor/plugin/scripts/conversation_grants.py
Review 1's f2 and f3. investigate's Write is for the body of its record alone: scope it to the context's scratch folder (`.shop/scratch/**`), its instructions saying to write the body there and keep it with `work record`. decide loses `work go-ahead`: a go-ahead is the build route's to give (decision 0221). The module's docstring says so.
