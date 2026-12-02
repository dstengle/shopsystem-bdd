---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-213/review-1
kind: review
batch: batch-213
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/234
head: 6017be0d9479835d08298ba85120f45888f02683
range: f9428b56067484a004e7027b90c45308a32d3cb9..6017be0d9479835d08298ba85120f45888f02683
result: fix-now
---

# batch-213 review 1

## Verdict

Both items are built. b1004's brief and skill have the driver run `shop work batch advance` and act only on the step it returns. b1005 counts a reply only when it follows the brief for the branch's current head. One finding must be fixed now: the batch fails `tools check` at `Head:`, where the base passed.

## Findings

### f1 Important fix now: ruff ISC004 fails `tools check` on the rewritten loop paragraph of the batch brief
- item: b1004
- where: scripts/batch_driver.py:167
The run of `python3 scripts/tools check` exits failed at `Head:` and passed at the base:

```
== ruff ==
scripts/batch_driver.py:167:12: ISC004 Unparenthesized implicit string concatenation in collection
Found 1 error.
```

The base version of this list element ended in `% batch.name`. b1004 dropped the `shop work batch reviewed %s --reply` sentence, and the `%` went with it. What is left at lines 167-172 is a bare implicit concatenation of six string literals inside the `out` list, and ruff refuses that. This is the only failing check, and the batch should not merge with the repository's own check red. Fix: put the concatenated literals of that element (lines 167-172) in parentheses, as the `LOOP` entries already are, and run `tools check` again.

### f2 Minor observation: no test covers the findings file's "written after the brief" check in `replied`
- item: b1005
- where: scripts/batch_advance.py:42
`replied` counts a findings file only when `findings.stat().st_mtime_ns >= brief.stat().st_mtime_ns`. That is the findings-file half of the r219, r220 and r222 condition, "a reply that follows the review brief". No scenario or unit test makes a findings file that is older than its brief:
- r222's Givens (`unfollowed`) write no findings file. They cover only the transcript half: one dispatch still running, one started before the brief.
- r221's Givens (`moved`) write a reply and then move the branch. That is caught by `briefed`, not by the mtime check.

As far as I can tell, removing the mtime comparison would leave every test green. Reproduction: write `findings.md` with text, then rewrite `brief.md` at the same head (a later mtime), then advance. It should return `review change` without concluding. A scenario or unit test that does this would cover it.

### f3 Minor observation: r218 still stands beside r221 and r222 and overlaps them
- item: b1005
- where: spec/capabilities/batches.md:251
r218 is still live: "no review folder of the batch holds a findings file that holds a reply" leads to keeping a review folder with a brief and returning `review change`. b1005 retired r216 and r217 for r219 and r220. It left r218 in place, although the brief is now decided by the head (r221) and a reply is counted only when it follows the brief (r222). Two examples of the overlap:
- A brief already at the head with an empty findings file meets both r218 and r222.
- A moved branch with a stale reply in the findings file is decided by r221, but r218 says nothing of it.

The code follows r221 and r222, so nothing is wrong today. But the old line's condition no longer says what decides writing the brief. Consider retiring r218 under a new id in a later item.

I checked one risk outside the change. `review_reply.follows` treats a dispatch as finished when its meta file has `finished: true`. Claude Code's real subagent meta files in this repository's session store do carry `"finished":true` (for example `/home/vscode/.claude/projects/-home-vscode-shopsystem-bdd/d0999860-a5ec-42eb-b649-f0728fe0f332/subagents/agent-aa5aff773dd9f0292.meta.json`), so finding the reply in the transcript does not depend only on `stop_reason`.
