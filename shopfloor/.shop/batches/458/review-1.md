---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-458/review-1
kind: review
batch: batch-458
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/495
head: d3347eaec8d753cc0a1dedb932142ecc6531b403
range: b378af6ea46c5a5b4183d784f7d78123e21bfd83..d3347eaec8d753cc0a1dedb932142ecc6531b403
result: clean
---

# batch-458 review 1

## Verdict

The batch builds all three items. i1679's product commands and readers find the product file at the shop folder's top level when the shop file lists the context. i1701 parses a noun reached through a relation its kind inherits, and `spec check` fails a model relation row declared twice under `v_t10`. i1702 gives an "always … every" invariant a scenario, `work ready` refuses a group no step words naming the requirement, `always-never` and `v_s3`, and `work batch review` refuses a merged specification with a scenarioless group. Every run passed, as it did at the base. Nothing needs fixing before the merge. The observations below are edges of the new invariant reading and of the submit check, a guard and a catalogue example loosened with a stated reason, and the size.

## Findings

### f1 Important observation: an invariant line before a shall line in one group drops the shall line's trigger
- item: i1702
- where: shopfloor/plugin/scripts/spec_steps4.py:283
Before this change, features_generate4 removed every non-shall line before `spec_steps4.read`, so a group's shall line was always `n == 0`. Now an invariant that `spec_steps4_invariant.mine` accepts stays in `forms`. In a group whose first line is such an invariant and whose second is a shall line, the shall line is `n == 1`, so the `n == 0` branches skip its `while`/`where` Givens and its `when`/`if` trigger. The result is a scenario with no When, holding the invariant's world and the shall line's Thens. No capability holds such a group today: `features generate --check` passed with only the new scenarios added. Hardening: read the invariant lines after the shall lines (or key the `n == 0` tests on the first shall line), or refuse a mixed group in `invariant.read`.

### f2 Minor observation: a "never … every" line gets no scenario although scenarios#r58 names `always-never`
- item: i1702
- where: shopfloor/plugin/scripts/spec_steps4_invariant.py:19
`mine` accepts only `form.modality == "always"`. scenarios#r58 says a requirement that uses `always-never` and `every` gets a scenario of its group, and the construct covers "never" too. A "never" line with `every` is left out, and `work ready` refuses it under items#r173 naming `v_s3`, so no merge is left failing. Still, the line and the code differ on "never". Either reword the line to "always", or say in `mine`'s docstring why "never" is out.

### f3 Minor observation: the submit check reads only codified-2 capabilities, while v_s3 reads every codified one
- item: i1702
- where: shopfloor/plugin/scripts/batch_scenarioless.py:24
`scenarioless` skips any capability that is not codified-2 (`spec_read.MARKER4`). model.lp's `v_s3` takes the groups of every capability `model_spec.read_codified` reads. A codified-1 capability left with a scenarioless group would pass `work batch review` and then fail `spec check`, which reviews#r35 exists to prevent. This shop has only codified-2 capabilities, so nothing breaks today.

### f4 Minor observation: the catalogue no longer runs an example of the vocabulary's own v_t10
- item: i1701
- where: shopfloor/plugin/scripts/model_rules.py:33
The LEXICON entry for `v_t10`, with its `## Relations` failing and passing examples, is removed. model.lp's new `v_t10` label, whose example is `row_twice`, now stands for the code in grammar/rules.md and in test_model_rules' `wrong(rules())`. `spec_relations.py` still emits `v_t10` for a vocabulary table (rules.md still lists it under "Implemented in"). That path keeps its own test, tests/scripts/test_spec_relations.py:89, but the catalogue no longer shows or checks an example of it. Two meanings now share one code. Consider a fail example of each, or a code of its own for the model's row.

### f5 Minor observation: FUNS_PER_KIND raised from 43 to 44
- item: i1701
- where: shopfloor/tests/scripts/test_grammar4_guards.py:70
The grammar-size guard is loosened. The docstring gives the reason (`spec_rgl_np.inherited` adds 753 funs, 43.13 a kind), as earlier raises did. The new funs are one per (subkind, inherited row) pair, so a model with deep kind hierarchies grows them by its depth times its rows. That is within the guard's purpose, but it should be watched.

### f6 Minor observation: the change is over the size limit
- item: -
- where: -
52 files, +1085 −84 (1169 changed lines) against a limit of 1000. Most of it comes from i1702 (batch_scenarioless, spec_steps4_invariant, the scenario handlers, the readiness_world and conftest fixture changes) and i1701 (two new scenario handler files, the domain model check, the rule catalogue's move).
