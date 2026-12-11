---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-350/review-1
kind: review
batch: batch-350
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/371
head: 1cac224ccd8ed75bb56e14674eb7943caf86cf92
range: 67ad10383d245592c607a8e5c97cb84f93c25ccf..1cac224ccd8ed75bb56e14674eb7943caf86cf92
result: fix-now
---

# batch-350 review 1

## Verdict

The batch builds i1432 and the chore i1433. It does not fully build i1431: `work ready` adds conditions that items#r133 does not name, so in some of the states the line covers the item is readied when it should be refused. One finding to fix, plus two observations.

## Findings

### f1 Important fix now: work ready refuses an unoffered operation only where a CLI contract exists and does not already name it
- item: i1431
- where: plugin/scripts/backlog_adapter_ops.py:56
items#r133 sets four conditions for the refusal. The item holds a model line that specifies the operation, the domain model does not hold it, the item holds no operation table of it, and the item does not hold it. When all four hold, the backlog service refuses and names the operation. Commit 4fedee370 added conditions of its own:

```
    if not wanted or not path.is_file():
        return []
    ...
            and not adapter_tables.table(text, ident) and ident not in adapter_tables.unexposed(text)]
```

So the bar says nothing when:
- the context has no `spec/adapters/cli.toml`, or
- the contract already holds a table of the new operation, or
- the contract already lists the operation under `[unexposed]`.

In each of these the item still meets every condition of r133, and `work ready` readies it. The item's own notes reject this narrowing: "The line refuses any new operation with neither, not only one of a service the CLI contract already binds". The code map row added for `unoffered` also says "whatever the contract holds", which no longer matches the code.

The r133 scenario runs on the domain-model fixture, which has a CLI contract, so it cannot catch this.

Fix: remove the contract-path, contract-table and `[unexposed]` conditions from `unoffered`, so it refuses whenever the four conditions hold. Then fix whatever led to 4fedee370 (an item or fixture adding an operation with no expose or withhold) by giving that item `--expose` or `--withhold`, as test_readiness_speed and the tutorial now do. If the narrower rule is what is wanted, it needs a new line, not a change in the code alone.

### f2 Minor observation: the build prompt says to run a lint command even when the brief gives none
- item: i1432
- where: plugin/workflows/batch.js:95
`implementerBrief`, and the `implementers.build` template in `plugin/scripts/langgraph_prompts.py` that copies its words, always say "Before you reply, run your task's lint command as the brief gives it". Under r384, when no settings file holds the layout rule, the brief has no lint command. A builder in such a context is told to run a command its brief does not hold. It might then run `shop tools check` somewhere of its own choosing, which is the base-checkout mistake from i1265 run 6 X2.

Reproduction (read, not run): in a context whose `.shop/delivery.toml` has no `layout` code rule, `batch_driver._tasks` writes no `- Lint command` line, while the build prompt still asks for it. A cheap hardening: "run your task's lint command, where the brief gives one, as written".

### f3 Minor observation: the readiness_bar docstring no longer keeps the file's line width
- item: i1431
- where: plugin/scripts/readiness_bar.py:9
The rewrap leaves one long line ("...readiness_titles, b581); every stage after the lexicon's runs") far wider than the 120-column lines around it. ruff passed, so no rule breaks; this is polish only.
