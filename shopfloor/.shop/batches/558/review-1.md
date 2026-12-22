---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-558/review-1
kind: review
batch: batch-558
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/612
head: bd25eb00e00eda54922236acdc398139d7d3105f
range: 6320361b5657a9a0789c9f3905d1c06cef7c401e..bd25eb00e00eda54922236acdc398139d7d3105f
result: fix-now
---

# batch-558 review 1

## Verdict

The batch builds its items' lines but for one case of i1895: a batch named alone after an ordinary word that ends in an apostrophe form (`it's batch-24`, `today's batch-24`) loses its items. One finding to fix.

## Findings

### f1 Important fix now: any word with an apostrophe before a batch id is taken for a context name, so the batch gets no items
- item: i1895
- where: shopfloor/plugin/scripts/conversation_mentions.py:51
The risk checked was that `owner` reads ordinary English as a context name. I verified it by reading `OWNER`, `context_of` and `display`; I ran nothing.

`OWNER` matches any word followed by `'s ` or `' ` just before the id, and `display` passes that word to `context_of` as the context name. When the shop file does not list the word, `listed(top).get(name)` gives None, `context_of` returns None, and `display` returns the mention as written.

In a session that works in a context folder which holds the batch, each of these therefore shows no items:

```
It's batch-24 that waits.
That's batch-24.
Today's batch-24 is merged.
the person's batch-24
the 'shopfloor' batch-24
```

The vocabulary defines a context name as the name a shop file lists a bounded context by. `it`, `today` and `person` are not context names, so these mentions have none. items#r249 then requires the item ids and the number of items of the batch of the context the session works in. The same loss happens in a repository with no shop file, where no name can be a context name. Before this batch such mentions were labelled, so this is also a regression in common phrasing.

Fix: take the word before an apostrophe as the context name only when the shop file lists it, and otherwise treat the mention as named alone. The slash form (`other/batch-7`) can stay unlabelled for a name that is not listed, since it is written as a context name. Add cases such as `it's batch-7` and `today's batch-7`, in a shop and in a repository with no shop file. The present case `other's batch-7` in `test_a_batch_is_given_the_items_of_the_context_its_mention_speaks_of` asserts the current behaviour and needs to change with it.

### f2 Minor observation: the change is over the size limit
- item: -
- where: -
The range changes 91 files, +2666 -377, against a limit of 2250 changed lines. By the length of their build commits' patches, i1892 (the front end, the parts in JSON and their tests) makes the most of it, then i1895, i1867, i1870 and i1896. The generated features and corpus files add several hundred lines more.

### f3 Minor observation: a commit of i1869 raises the timeouts of page tests its lines do not touch
- item: i1869
- where: shopfloor/tests/scripts/test_spec_pages.py:55
Commit e2a0b3f21d raises the waits of five page test files from 10 s and 20 s to 60 s, under i1869, whose lines are only about `spec mark requirement`. No assertion is changed, so nothing is asserted less. The effect is that a page or command that becomes much slower, up to 60 s, no longer fails these tests.
