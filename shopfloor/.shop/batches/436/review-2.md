---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-436/review-2
kind: review
batch: batch-436
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/454
head: 8d48388bb9d11c8648b5a69a573cfa84faf17950
range: 203f93236c9d3ba6e3cc9cd4fb69b38db69e7cb7..8d48388bb9d11c8648b5a69a573cfa84faf17950
result: clean
---

# batch-436 review 2

## Verdict

Both fixes are correct and both earlier findings are closed. There is one new observation, which does not hold the merge.

## Findings

### f4 Minor observation: a kept index whose purpose differs from the --purpose given is left as it is, and the request still completes
- item: i1652
- where: shopfloor/plugin/scripts/shop_project.py:80
`purposed` writes the purpose only when the index's `## Purpose` section is empty, as f1's fix asked. If the section already holds a different purpose, the code returns the text unchanged. `work context keep <id> --project <folder> --purpose "<new>"` still reports `kept`. In that state r30 is not met, because the index does not have the purpose that was given.

To reproduce: keep a context with `--purpose "A"`, then keep it again with the same project folder and `--purpose "B"`. The index still says `A` and the command completes. No client does this today, and the messaging case f1 was raised for is now handled. One option is to refuse and name the purpose the index already holds, with its own line. The other is to replace the text, but only if the person decides that `--purpose` overrides an existing purpose.

## Earlier findings
- f1: fixed
- f2: fixed
