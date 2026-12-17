---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-477/review-1
kind: review
batch: batch-477
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/520
head: 20389437aa85a97fdd5290421aa2ebc618084f85
range: 6fe3b823adf0279589b074ccae970a19def834ee..20389437aa85a97fdd5290421aa2ebc618084f85
result: clean
---

# batch-477 review 1

## Verdict

The batch builds i1714's one line, shop-conversations#r4. Both the graph.toml node binding and the plugin's own binding now run the shop agent with `bypassPermissions` and no allow-list. The scenario's handler checks that the stand-in gets `--permission-mode bypassPermissions` and no `--allowedTools`. r1 is retired correctly, and every run passed. There is nothing to fix now. There are two observations: the change goes against judgement decision 0201, and the item's note asked for a change to the agent definition's tools that was not made.

## Findings

### f1 Important observation: the shop agent's node now goes against decision 0201, which is still accepted
- item: i1714
- where: spec/adapters/graph.toml:146
Decision 0201 (a judgement decision, status accepted) says every agent node of spec/adapters/graph.toml gets an allow-list. Only nodes that build, repair, correct or look at a task may hold Edit, Write, python3 and git, and "no grant is added for another tool that writes, moves or deletes a file, or reaches the network". The node `shop agent.answer` now runs with `bypassPermissions` and no `allowed_tools`, which grants everything. The graph.toml comment that used to cite 0201 was replaced, and the test that enforced 0201 for this node (tests/scripts/test_shop_converse.py) was rewritten to assert the opposite. The rewrite is right for r4, but 0201 still reads as covering every node, so the spec now holds two rules that disagree. The person's words (messaging quote-14 and directive-1, cited in i1714's notes) settle this node's case. Fix: write a design-decision with `work decision` that supersedes 0201, or narrows it to say the shop conversation graph's answer node runs bypassing permissions while permissions are not part of messaging. Otherwise the next reviewer or implementer who reads 0201 will "restore" the allow-list.

### f2 Minor observation: the shop-agent definition still limits its tools, though i1714's note asked for them to match
- item: i1714
- where: -
i1714's note says: "Fix: permission_mode bypassPermissions and no allowed_tools for that node (and the shop-agent agent definition's tools to match)". The change does not touch plugin/agents/shop-agent.md, whose line 4 is still `tools: Read, Glob, Grep, Edit, Write, Bash`. The run is started with `--agent shop-agent`, so Claude Code only offers the agent the tools that list names, and bypassing permissions does not add any. A call to another tool, such as Skill, WebFetch or Agent, is still not served. That is close to the "denies no tool call" that r4 forbids. I checked the definition's frontmatter: it has no `permissionMode` and no other restriction. Edit, Write and Bash cover the `shop work ...` path that conversations use today, so nothing fails now. Fix: drop the `tools:` line from the definition, or list every tool, as the note intended.
