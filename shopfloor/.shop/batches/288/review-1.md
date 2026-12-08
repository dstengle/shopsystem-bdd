---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-288/review-1
kind: review
batch: batch-288
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/310
head: 78d01d128b423ac132eb3c0be0a796c7dfb59d9a
range: 927f70bf0961c49e81c59bc83c7ce37305ef9e12..78d01d128b423ac132eb3c0be0a796c7dfb59d9a
result: fix-now
---

# batch-288 review 1

## Verdict

The batch builds the three lines of i1255, and its checks pass. One finding needs a fix: the gherkin target reads `features generate` by its exit code, so it reports `done` when the generator refused, and reports `refused` when the generator crashed.

## Findings

### f1 Important fix now: the gherkin target reports done when features generate refused
- item: i1255
- where: plugin/scripts/spec_graph_render.py:199
`gherkin` decides whether generation worked by the child's exit code:

```python
if done.returncode:
    raise shop_refused.Refused((done.stderr or done.stdout).strip().removeprefix("features: "))
...
return Response("done", written)
```

Under decision 0156, `features` is wrapped by `adapter_cli_respond.run`, and that exits 0 on every response, a refusal included. Its `exit_of` (plugin/scripts/adapter_cli_respond.py:174-177) returns 1 only for `broken`. I checked `cmd_generate` (plugin/scripts/features:96-114): it refuses a requirement that does not parse (`GenerateError`/`StepError` -> `Refused`), and it returns 2 for an uncodified or guarantees capability, which the adapter turns into `refused`. In every one of those cases the child exits 0. `spec compile --target gherkin` then gives `outcome: done` with no features written, and the generator's refusal is lost. The opposite also happens: a crash in the generator (exit 1, a traceback on stderr) comes back as `refused`, with the traceback as the reason, where it should be `broken`.

r15 says the specification service generates the feature of every capability. A `done` that generated nothing is a wrong answer for that line. The r15 scenario does not catch it, because the fixture always generates.

Fix: read the child's outcome, not its exit. Either run it with `--json` and take the envelope's `outcome`, `errors` and `content`, or read the `outcome:` line with `outcome_read`. Pass on a `refused` with its reason and names, and treat a `broken` as broken. Calling `features_generate` in-process would also do. Add a scenario or script test where the generator refuses (for example a capability line that does not parse) and check that `spec compile --target gherkin` does not say `done`.

### f2 Minor observation: --Mermaid-format is silently ignored with --target gherkin
- item: i1255
- where: plugin/scripts/spec_graph_render.py:216
Reproduction: `shop spec compile --target gherkin --Mermaid-format` writes the features and says nothing about the flag. No line covers this combination, so it is hardening only. Refusing the flag outside the graph target, or naming it in a notice, would tell the person that it had no effect.
