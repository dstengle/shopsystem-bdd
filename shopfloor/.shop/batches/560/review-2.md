---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-560/review-2
kind: review
batch: batch-560
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/614
head: 7c1fcac9f7327d218c950e45023b1e5f254f392a
range: 44ef1b34588f9553b571ba39e759e18643c2df0b..7c1fcac9f7327d218c950e45023b1e5f254f392a
result: clean
---

# batch-560 review 2

## Verdict

The fix closes f1. Every route whose grants include shop commands under the absolute prefix (`recall`, `keep`, `discuss`, `ask`, `decide`, `investigate`, `session`, `release`) now gets a line saying exactly how to write each shop command. That line is `conversation_grants.SHOP`, the prefix its grants allow. `conversation_grants.instructions` adds the line, and `shop_converse.answer` puts it into the prompt it sends.

The `build` route has no shell grants and its instructions are never sent, so it is rightly left without the line. The routes that bypass permissions (`shape`, `reports`, `answer`) are rightly left without it too.

The new test sends each route with shell grants through `answer`. It checks that the prompt holds the exact prefix and that every shell grant starts with it. `READS` holds no shell grant, so the test's check that every shell grant starts with the prefix is sound.

Every check in the brief's runs passed, as it did at the base. The specification rebuild changed nothing in the range's net change: `spec/adapters/graph.toml` in the worktree matches what was reviewed before.

## Findings

None.

## Earlier findings
- f1: fixed
