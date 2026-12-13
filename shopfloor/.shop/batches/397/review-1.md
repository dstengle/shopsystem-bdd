---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-397/review-1
kind: review
batch: batch-397
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/418
head: 019622cb6752d68b0ddb2aa643bdfaf5c246ef31
range: 635151bdb5c98f6b436b1e8a7f266b83edecdde8..019622cb6752d68b0ddb2aa643bdfaf5c246ef31
result: clean
---

# batch-397 review 1

## Verdict

The batch builds i1571. All five points of its notes are in the code, and the new test file covers them:

- a word is found in its other forms;
- what the phrase names or titles stands first;
- results stand under a heading for each kind with its count, the rest folded after 20;
- a retired requirement is marked and stands after the live ones;
- a name too long for a file is the name of nothing.

The changed expectations in `tests/pages_testing.py` are exactly the ones the item's answer allows. Pages r32 to r35 still hold, the files stay under the size limit, and every run passed. There is nothing to fix before the merge, only two observations.

## Findings

### f1 Minor observation: a superseded design-decision stands unmarked among those in force
- item: i1571
- where: shopfloor/plugin/scripts/spec_page_search.py:60
The risk I checked was that other history is shown as current. `retired` is true only for the word `retired`, as a status or as a requirement's progress. A design-decision that is no longer in force has the status `superseded` or `rejected`: 83 and 2 of the files in `spec/decisions/`, against 115 `accepted`. A search therefore lists these among the decisions in force, in name order and with no mark. The item's notes ask for the mark on a retired requirement only, so this is not a wrong answer. It is the same confusion the item was written to remove, in another kind. A fix would show the decision's own status beside it and sort it after the accepted ones.

### f2 Minor observation: the spelling rule joins a few unrelated words of three or four letters
- item: i1571
- where: shopfloor/plugin/scripts/spec_page_search_words.py:30
From reading `bases` and `made`: `news` gives the base `new`, so a search for `news` finds every text that holds `new`. In the same way `evening` gives `even`, and `being` gives `bee`. The docstring says the rule goes by spelling alone and that "one that would be another word is not made", but only the doubled-consonant case (`noted` of `not`) is guarded. The effect is a few extra results and nothing missed. The item asks for a small rule in the code, so it can stand. If it proves noisy, require a base of four letters for the `-s` and `-ing` endings, or list the exceptions.
