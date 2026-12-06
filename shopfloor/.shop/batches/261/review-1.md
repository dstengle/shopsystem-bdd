---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-261/review-1
kind: review
batch: batch-261
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/283
head: 00d60e75f8c1dd7de671a212aef86bb74128d176
range: 2b5ca018040130e1af73034147d1975f1a3b3eee..00d60e75f8c1dd7de671a212aef86bb74128d176
result: clean
---

# batch-261 review 1

## Verdict

The batch builds all four items: b1176 (items r118, r119), b1177 (items r120, r121, batches r235), and the chores b1178 and b1179. r22 is retired correctly, with a new id and `retired:`, and its scenario is gone through `features generate`. The new world file has its code-map row, and every run passed. No finding holds the merge; there are two hardening observations.

## Findings

### f1 Minor observation: an id in a code block fenced with more than three spaces of indent still gets its title
- item: b1176
- where: plugin/scripts/conversation_display.py:28
`FENCE` only matches a fence line with 0 to 3 spaces before it. A code block nested in a second-level list item is indented 4 or more spaces, so it is not found and its ids get titles. A code span that runs over two lines is missed the same way, because `SPAN` works one line at a time. Both fit the vocabulary entries as they are written, which say three-backtick fences and backticks "on one line", so neither breaks r118 or r119 today. Reproduction: run `shop work display --message` on a message holding "- a\n    - b\n      ```\n      shop work show b1\n      ```". `b1` comes back with its title.

### f2 Minor observation: a missing HTTPS repository behind a credential prompt passes the `shared store unreachable` check
- item: b1177
- where: plugin/scripts/batch_publishing.py:470
`DENIED` contains `username` and `password`. With prompts turned off, `git ls-remote` on an HTTPS URL that needs credentials says "could not read Username ... terminal prompts disabled". It says this whether or not the repository exists, so a mistyped private GitHub URL is taken as a store that answers, and the batch opens. The docstring says a store that denies access passes, so this follows the stated design. It is still a way an unreachable store can get past r235. What I checked: the only test of this path is the scenario that uses a sleeping upload-pack, and no test covers the DENIED list.
