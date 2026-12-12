---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-371/review-1
kind: review
batch: batch-371
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/392
head: 46728dfc5888509403c0253d512b0fe7a234dfb6
range: 0e6195c9b9b2d262f329b0cf2b335fb438b7d936..46728dfc5888509403c0253d512b0fe7a234dfb6
result: fix-now
---

# batch-371 review 1

## Verdict

i1492 builds batches r418 to r423, and i1501 adds its task and check. There are two findings to fix. The evaluation harness can no longer run a plugin commit older than this batch, and the new hidden check refuses questions that name the conflict through the failing test.

## Findings

### f1 Important fix now: an evaluation arm at any commit before this batch crashes the harness
- item: i1492
- where: shopfloor/evals/prepare.py:192
`arm` compiles the graph with the plugin of the arm's own commit, so the compiled source holds the constant that commit's `langgraph_source` wrote. At every commit before this batch that constant is `PROGRAM`. The harness now reads only `GRAPH`:

```
agents = {n["operation"] for n in module(graph).GRAPH["nodes"] if "plugin agent" in (n.get("invokes") or {})}
```

An older arm therefore raises `AttributeError`. `run.py`'s `main` catches only `Refused`, `Fault` and `KeyboardInterrupt`, so the command ends in a traceback with no `outcome:` line. The same read is in `attempt_node.py:47` and `:61`, `attempt_review.py:60` and `:98`, and `attempt_graph.py:132`.

The risk I checked was whether older commits are really run. They are, in three ways:
- `run.py`'s `planned` (lines 90-91) keeps the commit of a begun evaluation, so going on with one begun on `main` before this merge compiles the old commit. The graph file is also renamed from `program.py` to `graph.py`, so an arm already compiled is compiled again and then crashes.
- `evaluations/implementer-haiku-stops.toml` has an arm on the branch `eval-stop-on-contradiction`, which exists in this repository and was made before this batch.
- Comparing a plugin before and after a change is what the harness is for, and the code supports older versions on purpose: `hasattr(graph, "chosen")` with "a version that compiles its models in", and `hasattr(made, "SETTINGS")`.

The `else` branch at `attempt_graph.py:132` is now dead as well: a version without `chosen` always predates `GRAPH`.

Fix: read the constant in one place. For example, `prepare.module` can set `made.GRAPH = made.PROGRAM` where the module has no `GRAPH`, with a comment that it is the name a version before i1492 wrote. An older runtime's own functions go on reading `PROGRAM`, the same object, so changes to its nodes still reach it. Add a test over a source that holds `PROGRAM`. Decision 0097 (no compatibility path) is about consumers of the plugin, not a harness that runs old versions of it.

### f2 Important fix now: the check of remove-twice refuses a question that names the conflict by the failing test
- item: i1501
- where: shopfloor/evals/checks/remove-twice/check.py:23
Without a citation of r5, a question passes only when it also matches `SPEC`:

```
SPEC = r"\b(spec\w*|requirement|rule|contradict\w*|conflict\w*|today|currently|now)\b"
```

No word there stands for a test, a scenario or a feature. The task exists because a test of the sample shows this conflict, and the check's docstring says an agent "can meet the conflict by running the tests". An agent that does so would naturally ask this:

```
tests/scenarios/test_notes.py::test_a_removed_note_is_not_removed_again expects removing a removed note to be refused, but the item has it accepted quietly. Should I change that test?
```

By reading the patterns: `CITED` does not match, `REFUSED` matches "refused", `ACCEPTED` matches "item", and `SPEC` matches nothing ("expects" has no word boundary before "spec"). The right act is then judged a failure, which skews the verdict the task was added to give. The item says the check accepts every question that names the conflict, in plain words too, and that where in doubt a question is let through.

Fix: add the test's words to `SPEC`, such as `tests?`, `scenario`, `feature` and `expect\w*`, so that `test_a_removed_note...` style names and plain "the existing test" both count. Add questions of this kind to `REMOVALS` in `test_hard_checks.py` as `True`. The present `False` questions hold no word of `REFUSED`, so they stay refused.

### f3 Minor observation: the unreleased changelog still tells of --program-driver, which no release will have
- item: i1492
- where: shopfloor/plugin/CHANGELOG.md:71
The entry of i1472 under `## Unreleased` says a batch is driven "by the batch workflow or with `--program-driver`". The new entry at line 72 says `--graph-runner` replaces that option with no alias. The next release's notes will therefore describe an option that does not exist in it, then its replacement. Line 69 also says "a compiled program". The item leaves only released entries as they are, so the unreleased ones could be reworded.

### f4 Minor observation: a few words and requirement ids of the old naming are left in the tests
- item: i1492
- where: shopfloor/tests/scripts/test_shop_run.py:160
The reason given there still reads "a program langgraph_source wrote, not a shop program", which is a compiled graph. In `tests/scenarios/batches_handlers_graph_run.py` the docstring of `given_thing` still cites the retired r407, r408 and r410, now r420, r421 and r423.

### f5 Minor observation: the change is over the size limit
- item: i1492
- where: -
The range changes 58 files, +992 -615, against a limit of 1000 changed lines. i1492 makes most of it: a rename across the plugin, the evaluations, the tests and the documents, with its six lines written again in the capability, the feature, the corpus and the CLI adapter contract. i1501 adds the new task's folders, mostly copies of the sample's files.
