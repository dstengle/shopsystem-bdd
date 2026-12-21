---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-521/review-1
kind: review
batch: batch-521
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/564
head: 8daed6e682c1c2582766ae0fbae0cb6ff9d80963
range: 01569bcc54af333dccad64634ee42552872f7462..8daed6e682c1c2582766ae0fbae0cb6ff9d80963
result: clean
---

# batch-521 review 1

## Verdict

The batch builds all 17 requirement lines of i1778, with nothing to fix before the merge. The trace, the pages and the apply read a requirement's own `serves:` and `graph:` lines. The refusal reason is renamed alike in the model and the code. The retired ids are in each capability's `retired:`, and the scenarios are rebound to the new ids with no assertion lost. Three minor observations follow. The brief's runs hold no run of the test suite, so whether the scenarios pass was read from the code and not from a result.

## Findings

### f1 Minor observation: the change is over the size limit
- item: i1778
- where: -
The range changes 39 files, +882 -921, against a limit of 1000 changed lines. i1778 is the batch's only item, so it makes all of it. Much of it is the retired and new lines written out again in the capability files, the generated features, the grammar corpus and `spec/adapters/cli.toml`; the hand-written code change is mostly in `plugin/scripts/spec_page_capability.py` and `plugin/scripts/product_trace.py`. Nothing to fix in this batch.

### f2 Minor observation: the concepts page still says a group serves a job beside the sentences reworded
- item: i1778
- where: shopfloor/plugin/docs/concepts.md:45
The section "Product, job and trace" now opens with "A requirement says which jobs it serves", but the rest of the section still speaks of groups. Line 45 says "a group's `serves:` line in its capability file", lines 49 and 50 say "a group's job" and "the group's `serves:` line", line 57 says "each group's job in its capability", and line 82 says "warns of a job no group serves". A reader meets both models in one section. `plugin/docs/reference/capability-file.md` line 126 has the same "a job no group serves", in a file the change does not touch. No requirement line covers this text. Fix: reword these sentences to name the requirement, here or with the rest of the move off requirement groups.

### f3 Minor observation: a docstring still cites the retired applying r73
- item: i1778
- where: -
The risk checked was a retired id still cited in code after the lines moved. A search of the plugin, spec and tests for the retired ids of applying, pages and product found one left in the plugin's code: `plugin/scripts/backlog_graph.py` line 1, a file the change does not touch.

```
"""A requirement group joined to an operation's graph on an item (drafting r138, applying r73, i1260): `work line
```

`applying#r73` is retired by this batch with `applying#r82`, so the citation leads to a retired line. The batch updated the same kind of citation in `adapter_uses.py`, `product_coordination.py`, `product_trace.py` and `spec_preview.py`. Fix: cite `applying r82`.
