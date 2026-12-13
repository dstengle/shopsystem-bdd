---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-404/review-1
kind: review
batch: batch-404
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/425
head: 02b73c134514b91ae1e0b7921982c1b44c81aa99
range: 23052017db64afce05bd05449b17bc7b9c4301bd..02b73c134514b91ae1e0b7921982c1b44c81aa99
result: clean
---

# batch-404 review 1

## Verdict

The batch builds i1590: U21 and U22 stand in the universal conditions with the texts of the item, and `pages#r35` and `pages#r40`, with their groups, are retired and gone from `pages`. The corpus readings moved unchanged. The pages' code already gives both parts on every page it makes, and the tests' assertions are kept, with only the ids they name changed. Nothing to fix; one observation.

## Findings

### f1 Minor observation: the prose of the universal conditions does not cover U21 and U22
- item: i1590
- where: spec/universal.md:29
The Purpose section of `spec/universal.md` says that "where a U is observable in a test (U17, U20) the scenario conftest checks it after every scenario that makes its trigger true", and the Reading section explains each of U17 to U20. U21 and U22 are observable in a test too, but neither section mentions them.

I checked whether moving the lines left them untested, and it did not. `tests/scenarios/pages_handlers.py`, `pages_handlers_front.py` and `pages_handlers_search.py` assert the link for the front page on the pages they read. The first two also assert the search box, and the Then steps of `pages_handlers_search.py` assert what it holds. `tests/scripts/test_spec_page_search.py` has a test of each over the pages served. So only the prose is behind: a reader of it would not learn where U21 and U22 are checked.

Possible fix, in a later change: one line for each in the Reading section, saying that a page is any the pages service returns, a search's and a refusal's among them, and that the handlers of the pages scenarios check it.
