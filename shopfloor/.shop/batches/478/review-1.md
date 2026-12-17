---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-478/review-1
kind: review
batch: batch-478
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/521
head: 710549fa0cd6f92fbea0af9d6a648dec6c7d75bb
range: 4eed98ee0ffe2e599061e195f0a3729caaeb117f..710549fa0cd6f92fbea0af9d6a648dec6c7d75bb
result: fix-now
---

# batch-478 review 1

## Verdict

The batch builds every line of i1694: mark and pursue take a mode that defaults to `delegated`, `spec mode job|slice` changes the mode while a run goes on, and a delegated slice run designs its entry use case before it opens the transaction, refusing the run and naming the slice when the design fails. One finding must be fixed: `tools check` now fails at Head (vulture) and passed at the base.

## Findings

### f1 Important fix now: tools check fails at Head: vulture flags an unused variable in a handler the batch changed
- item: i1694
- where: -
`## Runs` gives `python3 plugin/scripts/tools check --base 4eed98ee0` as `Outcome: failed (base: passed)`. Its only failing part is vulture:

```
tests/scenarios/product_handlers_run.py:80: unused variable 'says' (100% confidence)
```

The unused variable is the `says` parameter of the stand-in `Checks.report(self, root, ident, item, says)` in `tests/scenarios/product_handlers_run.py`. The line itself is older than the batch. Vulture checks only the files the range changes, and the batch edited this file (the `Designers` stand-in, the new groups and the mode Givens), so it now fails the check. The batch session must not merge a branch whose check fails. Fix: use or record `says` in the stand-in, for example `self.calls.append(("report", ident, item, says))` with the Thens that read `calls` adjusted, or rename it `_says`. Then run `tools check --base` again until it passes.

### f2 Minor observation: product_design dispatches a hard-coded slice-designer binding when the graph adapter contract binds none
- item: i1694
- where: shopfloor/plugin/scripts/product_design.py:11
`context_ports.dispatched` now takes a `default` binding. `product_design.DEFAULT` repeats the `[nodes."designers.design slice"]` entry of `spec/adapters/graph.toml`: the same agent, permission mode and allowed tools. Before this batch, an operation with no binding failed with "no plugin agent is bound to it in the graph adapter contract". The designers operation now runs an agent anyway, from a copy in the code. The docstring gives the reason: a product's shop need hold no graph adapter contract. Still, the two copies can drift, and a shop that leaves the binding out on purpose still gets an agent run. No line asks for that. Consider reading the default from the plugin's own graph.toml rather than restating it.

### f3 Minor observation: the change is over the size limit
- item: i1694
- where: -
`## Size` gives 34 files, +840 -238 (1078 changed lines) against a limit of 1000. Item i1694 makes up the whole change. Most of it is the eleven new product scenarios and their corpus, the cli.toml operations moved and extended, the code-map rows rewritten and the three scenario handlers.
