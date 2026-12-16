---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-453/review-1
kind: review
batch: batch-453
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/484
head: 2e3cc3713d387fa4d68b29085ea7c5214530eb65
range: a69c6d4e5a5928852c92964651d35f54405ad435..2e3cc3713d387fa4d68b29085ea7c5214530eb65
result: clean
---

# batch-453 review 1

## Verdict

The batch builds all eight of i1680's lines. `shop spec show work` reads the domain model and the vocabulary. It draws a node for each work object and an arrow for each relation that is not derived, and it leaves the derived ones out. It draws a state diagram for each lifecycle with its transitions, and a table of each noun. `--write` keeps the page and `--check` fails naming it, writing nothing; I checked that a handler's exit of 1 under `--check` is read by `adapter_cli_respond._read` as `failed`. The `.feature` file is generated, every check passed and passed at the base, and no test is removed or weakened. Nothing needs fixing now: the findings are four observations.

## Findings

### f1 Minor observation: the change is over the size limit, most of it the generated page
- item: i1680
- where: plugin/docs/work-structure.md:1
`## Size` gives 20 files, +1485 -6, against a limit of 1000 changed lines. Most of it is i1680's generated page, `plugin/docs/work-structure.md` (726 lines), and its grammar corpus (132 lines). The code and tests are well under the limit.

### f2 Minor observation: which objects are work objects is a hard-coded list, not read from the model
- item: i1680
- where: plugin/scripts/spec_work_structure.py:126
`WORK` names the seventeen work objects in the code. The vocabulary's entry of `work object` lists the same seventeen in prose (`spec/vocabulary/specification.md`). Nothing ties the two together. If an object is added to the vocabulary's list but not to `WORK`, or the other way round, the page and `test_the_page_does_not_differ_from_the_work_structure` both stay green, because that test only compares the page with `structure()`, and `structure()` reads `WORK`. A context whose model names its work objects differently gets an empty flowchart. To harden it, derive the list from the vocabulary entry or the model, or add a test that compares `WORK` with the vocabulary's entry.

### f3 Minor observation: many term-table rows have an empty meaning
- item: i1680
- where: plugin/docs/work-structure.md:498
r7 asks only that each noun be in the table, and the change does that. But the value entries labelled `(noun)` have no gloss. Examples are `0.23.1` (`spec/vocabulary/specification.md:118`, `→ value repository.release 0.23.1.`), `action`, `Consequences` and `fix now`. These become rows like `| 0.23.1 |  |`. The item's title promises "each term's meaning", and the page's opening says it gives "what each term means". Leaving out noun entries that map to a value, or giving the value's attribute as their meaning, would make the page read as it claims.

### f4 Minor observation: a relation's verb annotation shows up in the arrow label
- item: i1680
- where: plugin/docs/work-structure.md:393
The model declares two `supersedes` relations on design-decision (`spec/modules/specification.md:81`: `supersedes → design-decision` and `supersedes (supersede) → design-decision`). The flowchart draws them as two arrows, one labelled `"supersedes (supersede)"`. Drawing both is right under r2, but the parenthesised verb is model notation, not a phrase a reader of the docs needs. To fix it, strip the annotation from `rel.phrase` when drawing the label.
