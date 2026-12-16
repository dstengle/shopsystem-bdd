---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-455/review-1
kind: review
batch: batch-455
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/486
head: 80e123205467082184a303e01d8cced845ff1e8d
range: 20724f29d2d91589fdcb28363a7f04d2a67f6d64..80e123205467082184a303e01d8cced845ff1e8d
result: clean
---

# batch-455 review 1

## Verdict

The batch builds i1682's four lines: `spec check` now gives `w_unnamed_object`, `w_location_definition`, `w_unseen_id_form` and `w_unrevised_term`, each naming what the line says to name, as warnings that let the request complete. Each warning has a catalogue entry, a model.lp label, an end-to-end scenario and unit tests. The new files have code-map rows and stay under 300 lines. No tests were removed or weakened, and every run passed. I found nothing to fix now, only observations.

## Findings

### f1 Minor observation: no command writes `revises:`, so r229 only fires on a design-decision edited by hand
- item: i1682
- where: shopfloor/plugin/scripts/spec_term_drift.py:139
`_unrevised` reads the `revises:` field from each design-decision's frontmatter. `shop work decision`'s parser in `plugin/scripts/decision_write.py` (lines 70-96) has no `--revises` option. CLAUDE.md says a design-decision is written only by that command, never by hand. So in this repository no design-decision can get the field the proper way, and `w_unrevised_term` cannot fire. Only the scenario's and the unit test's hand-written fixtures reach it. No line of the batch asks for the option, so this is not the batch's to fix here. It should become an item: `shop work decision --revises <term>`.

### f2 Minor observation: `predates` blames only the first line of the first entry spelled like the term
- item: i1682
- where: shopfloor/plugin/scripts/spec_term_drift.py:93
`_line` returns the first line of the vocabulary file that starts with `- **<term>**`, and `_written` runs `git blame` on that one line. An entry that runs over several lines and has only its continuation lines rewritten after the design-decision is still reported as predating it. When one file holds two entries of the same term (as a noun and a verb), both are judged by the first one's line. To reproduce: wrap an entry over two lines, commit a design-decision that revises it, then change only the second line and commit. `w_unrevised_term` still names the term. A fix would blame the entry's whole line range.

### f3 Minor observation: any matching text counts as an id, an example in a definition included, and an unseen form makes `spec check` read all of `.shop/`
- item: i1682
- where: shopfloor/plugin/scripts/spec_term_drift.py:74
`followed` treats a form as followed once any file or folder name, or any text of any `.md`/`.toml`/`.feature`/`.json`/`.jsonl`/`.txt` file under the spec or the shop folder, matches `<prefix>\d+`. A definition that gives an example (as the new `follow` entry does with `i1682`) satisfies its own form, so a stale form with an example in its gloss is never reported. A form no id follows makes every `spec check` read every text file of `.shop/` (records, batches, requests), minus the worktrees. The first pass walks the whole tree on every run, whatever is pending. The line does not define what counts as an id, so this is not wrong against r228. It is a loose reading and a cost on a large shop.

### f4 Minor observation: no run of `spec check` on this repository shows what the new warnings print here
- item: -
- where: -
`## Runs` has the size, lint, features and decisions checks, but no `shop spec check` on the shopfloor context itself. So nothing shows how many `w_unnamed_object`, `w_location_definition` or `w_unseen_id_form` rows the real spec now prints, or how long the added tree walk and blames take. The item expected many existing entries to fail, which is why these are warnings. That count was not checked.
