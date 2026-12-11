# 0013. An agent's node runs with every hook disabled, its directives given once in its prompt

Status: accepted. Scope: this adapter only. Amends adapter decision 0003.

## Context

Adapter decision 0003 runs an agent's node with `claude -p --setting-sources "" --plugin-dir <plugin>`. With the
plugin loaded, its hooks run too: SessionStart's seven, UserPromptSubmit and MessageDisplay, so every program agent's
first prompt carries the session-start text, the live directives (about 500 tokens) and the item names table (about
3.6k), which no usual subagent of the batch workflow has, as no SessionStart hook reaches a subagent. That is about
$0.15 a run and a cold 15k first prompt, so i1451's cost comparison of the two was not like for like (i1457).

## Decision

`langgraph_nodes.run_agent` passes `--settings` with `{"disableAllHooks": true}`, as the one word
`--settings={"disableAllHooks": true}` (`NO_HOOKS`, r25), keeping `--setting-sources ""`, `--plugin-dir` and only its
node's `--permission-mode` and `--allowedTools`: it grants nothing, and the plugin's agents still load. The live
directives stay given once in the node's prompt as its template's rules give them (`langgraph_prompts.PROMPT_RULES`,
adapter decisions 0004 and 0009), a review's prompt none, as a usual subagent's. The Claude CLI's contract says so as
print#r5, run against the installed claude by its contract.feature.

## Alternatives

- `--bare`: skips the hooks too, but reads no OAuth credentials, so a node run with a subscription's login fails.
- Leaving the hooks on: each node run pays for text its prompt already holds, or that no usual subagent is given.
