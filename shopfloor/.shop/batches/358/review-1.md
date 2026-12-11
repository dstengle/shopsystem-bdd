---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-358/review-1
kind: review
batch: batch-358
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/379
head: b1bbb697079765d977022cf7a645b1e775cc8b86
range: 7aee085a0df5b172c503edb2a78dc6ef9b082bbb..b1bbb697079765d977022cf7a645b1e775cc8b86
result: fix-now
---

# batch-358 review 1

## Verdict

The batch builds i1452 (the adapter's r24: `--append-system-prompt` gets each CLAUDE.md up to the repository root, outermost first, and keeps `--setting-sources ""` and only the node's grants). It also builds i1453's graph-runner r24 and r25 for the bindings `spec/adapters/graph.toml` declares. One finding to fix: a malformed `role` in the graph adapter contract crashes the form check instead of being refused. No test was removed or weakened. All runs passed at Head and at the base, and the size is under the limit.

## Findings

### f1 Important fix now: a `role` that is not text crashes the contract's form check instead of refusing its line
- item: i1453
- where: shopfloor/plugin/scripts/langgraph_target.py:88
`granting` tests `role in agent_models.DEFAULTS` without first checking that `role` is text. `form` exists to refuse any binding out of the graph adapter contract form as `<path>:<line>`. A binding such as:
```
[nodes."implementers.build"]
agent = "batch-implementer"
role = ["fixer"]
```
(or `role = {}`) makes `role in DEFAULTS` raise `TypeError: unhashable type`. So `contract()`, and with it `shop spec compile --target langgraph` and the contract's check, crashes where a refusal belongs. The neighbouring checks guard their types (`text(mode)`, `isinstance(tools, list)`). Fix: write the clause as `role is None or text(role) and role in agent_models.DEFAULTS`, and add a case to `test_a_node_binding_names_the_agent_role_its_agent_model_is_of` asserting that a list `role` is refused naming its line.

### f2 Minor observation: a binding whose role is `runner` runs on haiku, not the opus r25 names
- item: i1453
- where: shopfloor/plugin/scripts/langgraph_target.py:88
graph-runner r25 says a node whose binding has an agent role that no settings file holds runs on an agent model whose variant is `opus`. `granting` accepts any key of `agent_models.DEFAULTS`, and `DEFAULTS["runner"]` is `"haiku"`, so `role = "runner"` with no `[agents]` entry gives `--model haiku`. No binding in `spec/adapters/graph.toml` names `runner` today, so no client reaches this. Either refuse `runner` as a binding's role, or reword the line to "the agent role's default".

### f3 Minor observation: code-map rows not brought up to date for the model the runtime keeps and the role test
- item: i1453
- where: shopfloor/docs/reference/code-map.md:154
The `langgraph_runtime.py` row still says nothing of a plugin agent node running with `--model` on its node's model and its node run keeping `model`. The `langgraph_nodes.py` row does not mention `run_agent`'s `model`. The `test_langgraph_target.py` row does not mention the new agent-role test. All three files changed in 620046135. Bringing the rows up to date would keep the map honest for the next reader.
