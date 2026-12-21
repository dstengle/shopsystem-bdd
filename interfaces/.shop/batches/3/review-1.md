---
id: review/missingmass.io/shopsystem/interfaces/batch-3/review-1
kind: review
batch: batch-3
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/576
head: 7a8e6cf6dd1ee1ee50908da2c22bf6a9be0d81f0
range: 79627cd4f404e6a0e8361193792411ab5e2e8ac3..7a8e6cf6dd1ee1ee50908da2c22bf6a9be0d81f0
result: clean
---

# batch-3 review 1

## Verdict

The batch builds both items: each of channels r9 to r14 fails the check and names the kind and the place, and i8's four planted cases are each described and tested. There is nothing to fix before the merge; one observation. No test run is among the brief's runs, so the tests were read, not seen to pass.

## Findings

### f1 Minor observation: an epic's name that is no longer a link is not found any more
- item: i8
- where: interfaces/channels/web.toml:29
Before this change the element `epic` was looked for with the role `link`, so a started epic whose name was still drawn but was no longer a link failed the check. It is now looked for with the role `text`, and the elements `link` and `pages.open` cover only `batch-\d+` and `i\d+`, so nothing holds the epic's link.

Reproduction, from reading the patterns against `shopfloor/plugin/scripts/spec_page_upcoming.py` (`drawn`): replace `<a href="/epic-1">epic-1</a>` with `epic-1` in the filled page. The heading is then `epic-1 A person keeps notes` as one run of text, which the pattern does not match whole, so the fault is still found there. Replace it with `<span>epic-1</span>`, or give the epic no title, and the text `epic-1` stands alone: the check passes.

The comment above the element says so openly, and the channel form has one role for each element, so an epic's link and the sentence `No started epic holds an item.` cannot both be looked for by role today. It does not hold the merge. A later fix would let an element be given more than one role and name, any of which finds it.
