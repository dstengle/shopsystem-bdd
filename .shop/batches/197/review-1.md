---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-197/review-1
kind: review
batch: batch-197
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/218
head: c9a380c630d47679d3f5c30da41c96b61aaa4535
range: f28550db34ec10f8eb4cc52024e9b3f7a1a769ab..c9a380c630d47679d3f5c30da41c96b61aaa4535
result: fix-now
---

# batch-197 review 1

## Verdict

The batch writes r56 and r57 and retires r55 correctly, and their scenarios run. The unchanged 0.47.0 step does not meet either line in full: two findings to fix, both on b964. The runs pass, the size is under the limit, and the change goes against no judgement decision. The `.feature` change matches the generator.

## Findings

### f1 Important fix now: r56 is false for an index file that names spec/model without a trailing slash or only in its frontmatter
- item: b964
- where: scripts/upgrades/migrate_upgrade_modules_folder.py:22
r56 says that when the index file mentions the old modules folder, the upgrades service shall change it. `mention` (spec/vocabulary/specification.md:157) is "holds the path, a relative link to or the id of a thing", with no exception for the frontmatter.

The step writes the index file only where `OWN` matches, and `OWN` requires the slash:

```python
OWN = re.compile(r"(?<![\w-])(?<![\w-]/)%s" % re.escape(OLD))     # OLD = "spec/model/"
```

The step's own `MENTION` (line 21) counts the bare path as a mention. So an index file whose prose says "The model is in `spec/model`." is reported "for a session to reword" and left unchanged, where r56 says it is changed. `index()` (line 31) also skips the frontmatter, so a mention held only there is unchanged too. I read this from the two expressions; I ran nothing.

This matters because the item exists to make the 0.47.0 contract true before the tag, and the new unconditional "shall change" is not. The scenario holds only the slashed prose form, so it cannot show it. The edge is noted on idea b965 (`.shop/backlog/b965.md`), but the line is delivered here as built.

Fix: have the index rewrite also match the bare path, keeping the other-path exclusion, with a case in tests/scripts/test_migrate_upgrade_modules_folder.py. For the frontmatter, rewrite it as well, or have the item's line or definition say the prose is what counts, under a new id if the line's text changes.

### f2 Important fix now: r56 and r57 are false for a relative link to the old modules folder
- item: b964
- where: scripts/upgrades/migrate_upgrade_modules_folder.py:21
`rely on` is defined by this batch as "mentions an old modules folder and is none of those that are never edited in place", and `mention` includes a relative link to the thing. r57 says every tracked file that relies on an old modules folder is returned.

`MENTION` matches only the literal text `spec/model`. A file under `spec/` links to the folder without that text: `../model/` in spec/vocabulary/cart.md or spec/universal.md, `model/` in spec/index.md. Such a file is not returned, and an index file with only that link is not changed (r56). I checked the risk against `mentions()` and `index()`: nothing resolves a link. A link from outside `spec/`, such as `../spec/model/cart.md`, is matched.

After the move the link is broken and the person is told nothing of it. Idea b965 names relative links as future work, but the new definition already covers them.

Fix: resolve relative links in `mentions()` (and in the index rewrite) with a unit case for each. Otherwise define `rely on`, and what r56's index file mentions, by the path `spec/model` alone, so the lines say what the step does.

### f3 Minor observation: the never-edited list is wider than the new definition
- item: b964
- where: scripts/upgrades/migrate_upgrade_modules_folder.py:20
`rely on` leaves out a file of the shop directory, a design-decision, a capability, a feature or `CHANGELOG.md`. The step leaves out everything whose path starts with a `KEPT` entry. A feature is `features/<capability>.feature`, so `features/README.md` or a Python file under `features/` that mentions `spec/model/` relies on the folder by the definition and is not returned. `CHANGELOG.md.old` is also left out, since `startswith` matches it. Read from line 71 and the vocabulary; not run. Fix when hardened: match the kinds themselves, or word the definition by path.

### f4 Minor observation: the scenario no longer holds a file that does not mention the folder
- item: b964
- where: tests/scenarios/upgrades_handlers_modules_folder.py:16
g55's t3 was the model file, which mentions nothing, and the Then checked that it was not returned. t3 is now CHANGELOG.md, which mentions the folder and is left out by its path. That is the negative case b964 asks for, so it is not a weakening against the item. But a step that returned every tracked file outside `KEPT`, with or without a mention, would now pass the scenario. The unit test still covers it (`docs/b.md` in `test_the_other_files_that_mention_it_are_named_unchanged`).

### f5 Minor observation: the step and its unit test still cite the retired r55
- item: b964
- where: scripts/upgrades/migrate_upgrade_modules_folder.py:1
Both docstrings say "b931, upgrades r55" (also tests/scripts/test_migrate_upgrade_modules_folder.py:1). r55 is now retired, and r56 and r57 are the lines. The code-map row and the scenario handlers were updated; these two were not. Fix: cite r56 and r57 if a fix for the findings above edits these files.
