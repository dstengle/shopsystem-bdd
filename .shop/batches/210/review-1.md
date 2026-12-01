---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-210/review-1
kind: review
batch: batch-210
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/231
head: 99ff7f232cb8cf85633acfb7ed6b70f30c965d65
range: e759cb16989958de904f81cad358212e81ae6b14..99ff7f232cb8cf85633acfb7ed6b70f30c965d65
result: clean
---

# batch-210 review 1

## Verdict

The batch builds both chores and I found nothing to fix before the merge. I ran nothing; this is from reading the change and the runs in the brief. `left` picks the same adapter specs the 0.48.0 step's `folders` picks (tracked `adapters/<name>/spec/index.md` with `kind: adapter`), limited to those with a tracked file in the old modules folder. That is the condition under which that step moves and names. The no-longer-named files are those the item chose. No test is removed or weakened, no `.feature` file is changed, the size is within the limit, and every run passed at `Head:` and at the base. Three observations.

## Findings

### f1 Minor observation: docs/upgrading.md still says the 0.47.0 step names every other tracked file
- item: b1000
- where: docs/upgrading.md:678
The bullet of "From 0.46 to 0.47" says every other tracked file that mentions the old folder is named, and lists as left out only `.shop/`, `CHANGELOG.md`, `spec/decisions/`, `spec/capabilities/` and `features/`. The step now also leaves out `adapters/<name>/adr/` and `adapters/<name>/provider/`, and an adapter spec with an old modules folder, which the 0.48.0 step names. The "From 0.47 to 0.48" section says that nothing under an adapter spec's `provider/` or `adr/` is named, but the earlier section is not changed. The page is not among b1000's `Files:`, so the task could not edit it. Fix in a later item: add these two to the list of what is left out.

### f2 Minor observation: adr/ and provider/ are left out where adapters/<name>/ is no adapter spec
- item: b1000
- where: scripts/upgrades/migrate_upgrade_modules_folder.py:28
`ADAPTER_KEPT` matches any path under `adapters/<name>/adr/` or `adapters/<name>/provider/`, whether or not that folder is an adapter spec. upgrades#r57 says the upgrade returns every tracked file that relies on an old modules folder. Read case: a repository with ordinary code at `adapters/db/provider/load.py` that reads `spec/model/`, and no `adapters/db/spec/index.md`. The 0.47.0 step does not name it, and the 0.48.0 step does not look there because it is no adapter spec, so a file that breaks after the move is not returned. The item's notes choose "never named" with no condition, and `test_a_context_that_is_no_adapter_spec_is_named_but_its_adr_and_provider` asserts it for a `kind: bounded-context` folder, so this is built as asked. Fix in a later item: apply `ADAPTER_KEPT` only under a folder whose index file says `kind: adapter`.

### f3 Minor observation: the traced fixture's lambdas still have unused parameters
- item: b992
- where: tests/scripts/test_product_outside.py:64
The title says the fixture has no unused parameter. `root` and `ctx` are renamed, as the notes say, but the `job` of the `serving` lambda (line 64) and the `j` of the `holders` lambda (line 67) are unused too. The check does not name them; I take it that this is because both names are used elsewhere in the file. `product_trace` passes both by position (product_trace.py:124 and 169), so they could be `_job` and `_j`. The notes and the check are met, so nothing fails.
