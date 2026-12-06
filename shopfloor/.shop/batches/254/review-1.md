---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-254/review-1
kind: review
batch: batch-254
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/276
head: 7d4f2a319d03d72999366608966754c75b0acd0f
range: bc01a7c18fd6fc6c18c3f71fcbf121c936e38167..7d4f2a319d03d72999366608966754c75b0acd0f
result: fix-now
---

# batch-254 review 1

## Verdict

The batch builds b204, b167 and b29's line r110, and b93's participle reaches the parser. Two findings must be fixed before merge. First, b93's move of `participle` left an unused import, so `tools check` now fails where it passed at the base. Second, b29's rank key puts every peer or product item ahead of the state's own items, fully rated ones too. No line asks for that, and the item's notes say a rated item ranks by its score.

## Findings

### f1 Important fix now: `tools check` fails at Head on an import b93 left unused
- item: b93
- where: plugin/scripts/spec_refusal4.py:8
`## Runs` shows `python3 plugin/scripts/tools check` as `failed (base: passed)`. The output that shows why:
```
== ruff ==
plugin/scripts/spec_refusal4.py:8:8: F401 [*] `re` imported but unused
```
b93 moved `participle` from spec_refusal4 into spec_frames, and that function was the module's only use of `re`. A search of the tree's spec_refusal4.py finds no `re.` left. Fix: remove `import re` from spec_refusal4.py.

### f2 Important fix now: a fully rated peer or product item ranks ahead of every own item, whatever its score
- item: b29
- where: plugin/scripts/backlog_view.py:42
The new rank key is:
```
return (item.provenance == "own", found is None, -(found or 0), backlog_items.number(item.name))
```
Its first element puts every peer or product item ahead of all own items in a state, rated or not.
- r111 asks this only of an item with no value, no urgency or no size.
- The item's notes (b29.md) say that "once rated its urgency defaults to high and it ranks by score".
- With this key, a peer item scored 1 ranks ahead of an own item scored 6. No line asks for that ordering.

The module docstring at lines 7-9 and the CHANGELOG line say the same over-wide rule. Fix: lead the key with whether the item is peer or product and not fully rated, e.g. `(not (item.provenance != "own" and found is None), found is None, -(found or 0), number)`. Then reword the docstring and the CHANGELOG line to match.

### f3 Minor observation: `participle` now takes the simple past of a three-form entry
- item: b93
- where: plugin/scripts/spec_frames.py:73
The new `participle` returns `term.forms[1]` whenever there is more than one form. For an entry like `write ... Forms: writes, wrote, written` (tracking's vocabulary), that gives `wrote`, not `written`. The removed spec_refusal4 copy tested `len(term.forms) == 2` and so built `writed`. Neither is right, so spec_refusal4's `passive` misses `is written` both before and after. spec_rgl already used `forms[1]`, so this is not a regression. Reproduction: `participle(Term(term="write", category="event", forms=("writes", "wrote", "written")))` returns `wrote`.

### f4 Minor observation: the prefix rule doubles where English does not
- item: b93
- where: plugin/scripts/spec_frames.py:63
The prefix rule in `STRESSED` doubles the final consonant whenever the rest of the word is one consonant-vowel-consonant syllable. So `past("reset")` gives `resetted` and `past("rerun")` gives `rerunned`. Both are irregular verbs, which an entry gives as `Forms:` anyway. No line names them.
