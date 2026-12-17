---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-475/review-2
kind: review
batch: batch-475
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/517
head: c52690a1cf2358944658e7995c19618cdd8bccbb
range: 28ec92b222dad9c1a873a8ed57d2e8f2cba251dd..c52690a1cf2358944658e7995c19618cdd8bccbb
result: clean
---

# batch-475 review 2

## Verdict

The fix closes f1. The shop agent's answer node in graph.toml and the plugin's own fallback binding (`PLUGINS`) are now both `dontAsk`, with an explicit `allowed_tools` list. That list is the three read-only lookups beside Read, Glob and Grep, plus `Bash(python3:*)` and `Bash(git:*)`, which the shop agent needs to run `shop work ...`. A new test holds both bindings to that set. All runs pass, and the change is well under the size limit. The fix leaves one observation.

## Findings

### f3 Minor observation: the graph.toml comment says the node has no tool that writes, but python3 and git can
- item: i1711
- where: spec/adapters/graph.toml:141
The new comment reads:

```
# the context folder that acts on the shop as the message asks, through `shop work ...`: the lookups and python3 and
# git, and no tool that writes a file or reaches the network (decision 0201)
```

Decision 0201 does not count `Bash(python3:*)` and `Bash(git:*)` as read-only. It gives them, with Edit and Write, only to "the nodes that build, repair, correct or look at a task", and the shop agent's node is none of these. Either grant can write files, and `git push` reaches the network. Only the shop-agent definition stands in the way: its rule "No push", in plugin/agents/shop-agent.md, which I read. The finding's own suggested fix allowed this grant set, so this is not a wrong fix. It is still an exception to 0201 that is not written down.

The comment's claim could be tightened to something like "no Edit or Write; python3 and git for `shop work ...`, push forbidden by the agent's rules". Or a design-decision could record why this node holds python3 and git.

A side effect of the grants: without Write, the shop agent cannot write the `--body <file>` that `work record` takes (the CLAUDE.md working rule on reports), except through python3.

## Earlier findings
- f1: fixed
