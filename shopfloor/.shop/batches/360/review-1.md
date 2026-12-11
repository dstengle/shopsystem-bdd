---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-360/review-1
kind: review
batch: batch-360
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/381
head: 5eca3142ceb1d6422ff0f45dc6b726714b2d2337
range: 21d27ae536d452600b0449ff5be43a7cf295de68..5eca3142ceb1d6422ff0f45dc6b726714b2d2337
result: fix-now
---

# batch-360 review 1

## Verdict

The batch builds i1457 and i1456 as their lines and chore describe them. There is one finding to fix on i1458: graph-runner#r27 covers more than the code builds. The batch is within the size limit, and every run in `## Runs` passed, as it did at the base.

## Findings

### f1 Important fix now: r27 requires every read-only tool a node grants to appear in its prompt, but only grep, sed -n and head are ever named
- item: i1458
- where: plugin/scripts/langgraph_prompts.py:28
graph-runner#r27 covers any agent tool "whose effect is `read-only`". The vocabulary entry this item adds defines effect by what the tool does: "Whether an agent tool only reads files, read-only, or writes ...". It also lists Read and Grep as agent tools. By that definition Read, Glob and Grep are read-only agent tools.

The code only treats the three shell lookups as read-only:
```
READ_ONLY = {"Bash(grep:*)": "grep", "Bash(sed -n:*)": "sed -n", "Bash(head:*)": "head"}
```
Nodes that grant other read-only tools therefore get a prompt that leaves them out:
- The `reviews.review` node in `spec/adapters/graph.toml` grants `["Read", "Glob", "Grep"]`. Its prompt is the brief's path alone (`prompt_of` returns `brief`), so it names none of them. That breaks r27 for the reviewer node.
- An agent operation with no template uses the runtime's fallback prompt in `langgraph_nodes.prompt`. That prompt appends only `prompt_lookups`, so a granted Read or Grep is not named there either.

The scenario for g27 (`tests/scenarios/graph_runner_programs.py`, `granted`) only binds `Bash(sed -n:*)`, so it never exercises the cases where the line and the code disagree. Fix one or the other:
- **Narrow the line:** retire r27 and write a new id that covers only a shell lookup (for example, an agent tool whose effect is `read-only` and that is a shell tool). Update the vocabulary and model to match.
- **Change the code:** make every prompt name each read-only tool its node grants, the reviewer's included. Add a scenario case that grants Read.

### f2 Minor observation: `Bash(sed -n:*)` also allows sed to write files, which decision 0199 rules out
- item: i1458
- where: spec/adapters/graph.toml:915
Decision 0199 grants grep, sed -n and head as "read-only ... never one that writes". The prefix rule `Bash(sed -n:*)` also matches commands that write:
- `sed -n -i 's/a/b/p' <file>` edits a file in place.
- `sed -n 'w /path' <file>` writes to a file.

The implementer nodes can already write through Edit and Write, so this adds little real risk today. But the grant does not match what the decision says.

Reproduction: under these grants, the prefix rule allows `sed -n -i 's/x/y/' /abs/file`.

### f3 Minor observation: the tool rules mention lookups "below" even when no lookup is granted
- item: i1458
- where: plugin/scripts/langgraph_prompts.py:26
`PROMPT_TOOLS` now always says "or the read-only lookups your grants name below" and "never ... another shell command your grants do not name". When the node grants no lookup, `prompt_lookups` returns `""`, so the prompt refers to a list it does not contain. `test_langgraph_cost.py` checks that a prompt without grants has no "Read-only lookups" text, but it does not check this leftover clause. Fix: only add the clause when `prompt_lookups(grants)` returns text.

### f4 Minor observation: the chore check now starts with `cd`, which the compiled graph's implementer prompt forbids
- item: i1456
- where: plugin/scripts/backlog_chore.py:172
r391 and r393 only ask that the chore check holds the task's workspace. The code meets that by prefixing `cd <worktree> && `. This conflicts with two things:
- The item's title says the commands run "without changing folder".
- The compiled graph's implementer prompt (`PROMPT_TOOLS`) forbids cd, and its grants include no `cd`.

So a compiled graph's builder still cannot run the chore check exactly as given. That was also partly true before this batch, because chore checks already contain `&&` and `|`. The acceptance tests use `--root` instead, which avoids the problem. Recorded so the shape can be weighed against i1451's pair 2.
