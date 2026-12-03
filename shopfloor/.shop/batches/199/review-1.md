---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-199/review-1
kind: review
batch: batch-199
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/220
head: 1c0fa3e54be7c1ef995f286f94495cd52d351a41
range: 6fa15a7cb915d8560967cf920dfdf2768714c23d..1c0fa3e54be7c1ef995f286f94495cd52d351a41
result: clean
---

# batch-199 review 1

## Verdict

The batch builds checking#r177, r178 and r179. `model_frontmatter.problems` is called in `Model.read`, and `shop spec check` fails on any file problem and names the file's path. The three exclusions (a record, a file with no frontmatter, an adapter spec's index) match the reworded terms. The design-decision `tier:` exception matches the term of the frontmatter form. The `kind:` that `migrate_ledger` now writes is what r177 needs of a file this plugin writes. I found no violation of a judgement decision or of the size limit. The feature file is as `features generate --check` expects. No finding needs a fix before the merge. `## Runs` gives no pytest run, so I read the tests and did not see them pass.

## Findings

### f1 Minor observation: the kind form's entry test supplies the records place the entry no longer names
- item: b930
- where: tests/scripts/test_model_forms.py:137
The old entry said "a record kind in `.shop/records/`". The new one says only that "a record and a file with no frontmatter" are in the form. The test now replaces "a record " with the record kinds followed by "in `.shop/records/`", so that place comes from the test and not from the entry. As a result `test_the_entry_names_the_place_of_each_form_once` asserts a `.shop/records/` that the entry does not contain. The record rows of `test_the_table_names_the_kinds_the_kind_forms_entry_names` only compare the table with the test's own `RECORD_KINDS`. The kinds are still compared with that literal, so no check of the kinds themselves is lost. Fix: put the four record forms in `NOT_IN_THE_ENTRY`, drop `.shop/records/` from the expected places, and compare the record table with `RECORD_KINDS` in a test of its own.

### f2 Minor observation: the relocation scenario no longer runs on its given block
- item: b930
- where: tests/scenarios/migration_tools_handlers.py:110
`of_its_form` adds `kind: bounded-context` and `language: codified-1` to the `spec/index.md` that upgrades g2's given block holds, only when the command is `migrate run`. `exits_ok` then asserts that `spec check` has no file problem. On the block as written (id and title only), the relocated index has no `kind:` and no `language:`. By `model_frontmatter.wrong`, `spec check` would report both after `migrate run`. No line asks that the relocated repository pass the check, and b930's notes allow giving the worlds their kind, so this is not a wrong answer against a line. The handler still hides that a repository relocated by `migrate run` fails the check until `migrate upgrade` is run. `docs/upgrading.md` speaks only of the ledger's decisions there. Fix: say so in `docs/upgrading.md`, or give the block those fields through an item.

### f3 Minor observation: an id with no slash passes the id type check
- item: b930
- where: scripts/model_frontmatter.py:50
The term of the id type form says the type is "the part before its first `/`". `str(ident).partition("/")[0]` returns the whole id when there is no slash, so `id: item` in `.shop/backlog/b1.md`, or `id: module` in a model file, is accepted as having the type. I read this from the code. `check_id` in `model_facts.py` holds the full id of the capabilities and decisions it reads, but `model_frontmatter` is what checks the id's type of the other forms. No command writes such an id. Fix: require the slash, and add `gadget` without a slash and the bare type to `test_no_id_and_an_id_of_another_type_are_each_named`.

### f4 Minor observation: the new Python file is not in the import contract's list
- item: b930
- where: .importlinter:145
The contract `plumbing-alone` lists the files of `scripts/` that `plumbing` may not import. I compared the list with `scripts/model_*.py`, and `model_frontmatter` is the only one of those files it lacks. An import of it from `plumbing` would not be caught. The list already lacks some others, such as `spec_footprint` and `spec_apply_check`, so no rule makes it complete. Fix: add `model_frontmatter` after `model_forms`.

### f5 Minor observation: every refusal points to an upgrade that does not write missing fields
- item: b930
- where: scripts/model_frontmatter.py:25
`UPGRADE` ("shop migrate upgrade brings a repository of an older release to its form") is appended to every problem, including a missing `title:`, `summary:` or `status:`. I read `migrate_upgrade_kinds.py`: it writes only `kind:`. `docs/upgrading.md` itself says to add a named field by hand. In a repository already at the current release, the hint sends the person to a command that changes nothing. Fix: append the hint only to the kind and id type problems.
