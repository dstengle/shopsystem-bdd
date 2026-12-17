---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-457/review-1
kind: review
batch: batch-457
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/492
head: 69e062d6b50ce981233395d98c09f10bfa4e63ed
range: bf02cb19a60cf5dd370b4b90bf5455be17053e02..69e062d6b50ce981233395d98c09f10bfa4e63ed
result: clean
---

# batch-457 review 1

## Verdict

The batch builds all five requirement lines of i1700 and i1699. Every run passed at `Head:`, no test is removed or weakened, and the new scenario handler has its row in the code map. One finding: a test gap, recorded as an observation.

What I checked, line by line:

- **drafting#r149, r150:** `--drop-adapter` (`backlog_adapter.drop`) takes the operation out of the item's cli adapter block, whether it is in the tables or the withheld list. The block goes once it is empty. An operation the item does not hold changes nothing, which fits `outcomes: done`.
- **items#r171, r172:** the readiness bar refuses such an item and names the operation (`backlog_adapter_ops.unheld`, called from `readiness_bar._laid` through `reasons`). It compares against the domain model before the lay plus the operations the item's model lines declare.
- **checking#r230:** it replaces r226, which is retired by its id: the item's `retired: [r226]`, the capability's `retired:` list and the corpus line `Retires: r226`. The g226 scenario is gone and the new one is generated; `features generate --check` passed.
- **g191 test rewrite:** the old check was a text match on `M.table("o1")`. The new one parses the TOML and checks the command, the positional `note` and the example `o1`, plus a single `[operations."notes.archive"]` entry. That is the whole of what the table holds, so it is not weaker. The rewrite was needed because r171 would otherwise refuse g191's item on the codified spec, where no model holds `notes.archive`.

## Findings

### f1 Minor observation: no test reads an imported pack's nouns through `spec check`
- item: i1699
- where: shopfloor/plugin/scripts/spec_term_drift.py:162
r230 has three ways for an object to count as named: a noun entry, a proper noun entry, or a noun of an imported pack. Only the first two are tested the way `spec check` actually runs:
- The r230 scenario covers only the warning case (`this bounded context imports no pack`).
- `test_an_object_a_proper_noun_or_a_pack_noun_names_is_not_unnamed` tests the proper noun case through `problems()`.
- For the pack case, that test calls `_unnamed` directly with a ready-made set `{"shelf", "note", "tag"}`.

So the wiring in `problems()` (`lambda: spec_packs.kinds(root)`) and the matching of a pack's kind term against an object's name run in no test. If `kinds` returned a word in another form, such as with an article, the objects the item names (`file`, `repository`, `text`) would still be warned of, and no test would fail.

What I verified: `spec_packs.kinds` returns `t.term` of each imported pack's `kind` terms, and `_unnamed` compares those to the bare object names.

A cheap hardening: in the fixture, import a pack whose kind names the shelf, then assert that `problems()` does not name it.
