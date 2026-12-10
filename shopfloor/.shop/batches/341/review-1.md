---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-341/review-1
kind: review
batch: batch-341
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/362
head: f538d4b06810685742ffc530d1fae1ab741056ba
range: c9852e9feaa090b53be72571b02131a767178c43..f538d4b06810685742ffc530d1fae1ab741056ba
result: clean
---

# batch-341 review 1

## Verdict

The batch builds all three items. i1419's prompt and venv PATH, i1418's reviews#r30 refusal (it names the failure and each scenario that succeeded alone) and i1416's chained node runs (langgraph r23, adapter decision 0011) each do what their line or chore asks. The tests cover each of them, and every run in `## Runs` passed at Head and at the base. There is nothing to fix now. There are two hardening observations.

## Findings

### f1 Minor observation: the implementer's prompt says python3 is the venv's even when the context holds no venv
- item: i1419
- where: plugin/scripts/langgraph_prompts.py:27
`PROMPT_TOOLS` always ends with:

```
python3 is the context's virtual environment's interpreter, first on your PATH.
```

`agent_env` (plugin/scripts/langgraph_nodes.py:50) only puts a venv first on PATH when `.venv/bin` or `venv/bin` exists under `CONTEXT`. Otherwise it leaves PATH as it is. In a context with no virtual environment, the prompt then tells the agent something false. The agent may then go looking for a venv that does not exist. To reproduce, run `prompt_of("implementers.build", ...)` with `CONTEXT` set to a folder that has no `.venv` or `venv`: the text still says it. A fix is to state the sentence only when `agent_env` found a venv, or to word it conditionally.

### f2 Minor observation: a run alone that names no failed test loses the "succeeded alone" part of r30
- item: i1418
- where: plugin/scripts/batch_rerun.py:255
`breaking_alone` returns `([], "")` when the run alone names no failed test, for example when that run hits a usage error or a collection crash. `_tested` (plugin/scripts/batch_review.py:281) then falls back to naming every id the whole run kept as `scenario:`. The result has no failure and no `alone:` names. So the refusal names scenarios that were never shown to fail alone, with no failure. No client produces this today, because the run alone reruns ids that the same command just collected. The unit test `test_a_run_alone_that_fails_names_each_broken_alone_its_failure_and_each_that_succeeded_alone` asserts the `([], "")` return but does not cover the review's refusal text in this case. A fix is to refuse such a run as broken, naming the run alone's output, rather than as a `breaking scenario`.
