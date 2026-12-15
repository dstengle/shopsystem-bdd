---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-424/review-1
kind: review
batch: batch-424
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/444
head: 64cf6213816db11e9f5bd10b25de047aee613428
range: 6de13d32bce0abb92efa9c7de32649f3248d2321..64cf6213816db11e9f5bd10b25de047aee613428
result: fix-now
---

# batch-424 review 1

## Verdict

i1634 builds drafting#r144. `_entry` now reads `<word> →` as the entry with no arrow, so that entry is retired by its word alone even when an arrowed entry with the same word exists. The new scenario exercises this. i1582 builds the range and list reading, the inner numbers of a range, and the links, links back and Why it is here titles. One thing must be fixed first. Because a mention list is declared a kind of text, the readings of r79 and r76 tie "the text" to the wrong thing. The r79 handler then opens a different artifact than its generated scenario names. That is a test that asserts something other than its scenario says.

## Findings

### f1 Important fix now: r79's reading opens the quote, not the text holding the list, and its handler tests something else
- item: i1582
- where: grammar/corpus/spec/pages.md:1415
The change declares `object mention list kind of text` (spec/modules/specification.md). That makes "the text" in r79's "opens an artifact name that identifies the text" refer to the latest text-kind referent, which is the quote. The reading shows this: `identify#2(subject: x6, object: x4)`, where x4 is the quote. So the generated scenario says "the artifact name a2 identifies the quote q1". Read that way, the line only promises that opening a quote's page links the quote. That is close to empty, and it is not the line's intent.

tests/scenarios/pages_handlers_lists.py admits this in its docstring ("The scenario of r79 says the artifact name opened identifies the quote; the line says it identifies the text … and that text, `i1`, is what is opened"). It opens `i1` instead. That is a test rewritten to assert something other than its scenario, so the scenario and the line no longer check one another.

r76 has the same problem. "does not identify the text" and "a link back for the text" read as `identify#2(subject: x4, object: x2)` and `for(x7, x2)`, where x2 is the mention list, not the text that holds it. The handler checks for a link back to `i1`.

Fix: reword r79 and r76 so the holder is not a "text" the mention list can also be. For example, name the holder as "an item" (as r77 and r78 do), or give the second mention a distinct term. Then regenerate the readings and features, and make the handler open what the scenario names.

### f2 Minor observation: no run of the new scenarios is in Runs
- item: -
- where: -
`## Runs` lists `tools size`, `tools check`, `features generate --check`, `features bindings --unbound` and `spec decisions --check`. It lists no pytest run. That leaves two things unchecked by any run given here: that drafting's r144 scenario and pages' r76 to r79 scenarios pass, and that `spec_pages.candidates` with the zero-width inner-range spans breaks no other page's mentions. I read `identified` (spec_pages.py:291): a zero-width span at the end of the first number has `start >= at`, so it is kept. I could not confirm the suites pass.
