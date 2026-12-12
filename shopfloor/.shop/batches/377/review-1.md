---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-377/review-1
kind: review
batch: batch-377
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/398
head: f8bd5f31c00240e59662c9b46a702b792f393627
range: 08dd4256ff5e43e654fad42d6350728f07f55304..f8bd5f31c00240e59662c9b46a702b792f393627
result: clean
---

# batch-377 review 1

## Verdict

The batch builds both lines of i1502: an audit with no step vocabulary is refused, naming the context and the reason (r54), and with one it behaves as before (r55, the former r2). No test was removed or weakened, every run passed, and the change is within the size limit. Nothing to fix before the merge; three minor observations.

## Findings

### f1 Minor observation: commands.md says the vocabulary is looked for beside the handlers, which `--tests` does not change
- item: i1502
- where: shopfloor/plugin/docs/reference/commands.md:2123
The page says the audit is refused where there is "no `vocab.py` beside the handlers", and says just below that `--tests <dir>` gives where the handlers are. The risk I checked was an audit with `--tests` naming another folder. `cmd_vocab` calls `registry(root)` without `args.tests`, and `vocabulary` in `plugin/scripts/features_registry.py` looks only in the scenario tests folder of the context's layout, then in that of the context the plugin's home is part of. So, from an installed plugin, `shop features vocab --check --tests other/dir` with `other/dir/vocab.py` present is refused as having no step vocabulary, against what the page says. The page also leaves out the fallback to the plugin's own context. The code fits the vocabulary's definition of a step vocabulary, and the lookup ignored `--tests` before this change too, so only the text is off. Fix: say "no `vocab.py` in the context's scenario tests folder, nor in that of the context the plugin is developed in".

### f2 Minor observation: the import contract's list of modules leaves out features_registry
- item: i1502
- where: shopfloor/.importlinter:119
The contract `plumbing-alone` ("The shared plumbing imports no other module of scripts/") works from a written list of forbidden modules. That list names `features_bindings`, `features_generate`, `features_generate4`, `features_gherkin`, `features_report`, `features_vocab4` and `features_vocab4_request`, but not the new `features_registry`. An import of it from `plumbing` would therefore pass the check. `features_test` was already missing, so the list was incomplete before this batch, and nothing in `plumbing` is shown to import either. Fix: add both names.

### f3 Minor observation: the batch driver imports another specification module directly, against the wording of decision 0152
- item: i1502
- where: shopfloor/plugin/scripts/batch_driver.py:28
Decision 0152 (execution-reaches-the-specification-in-process-through-spec-apply-with-no-adapter-seam) says the batches service's modules reach the specification through `spec_apply` and `spec_apply_check`, and import no other module of the specification for it. `.shop/modules.toml` puts `batch_*.py` in execution and `features_*.py` in specification, so `import features_registry` is one more direct import across that boundary. I checked whether this batch starts the practice, and it does not: `batch_driver.py` already imports `spec_modules`, `batch_generator.py` and `batch_reached.py` import `features_generate`, and several others import `spec_*` modules. The decision's context is the laying of a batch, so whether it covers a read like this one is open. It is recorded so that the decision or the practice can be brought into line; it does not hold this merge.
