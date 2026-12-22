---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-544/review-1
kind: review
batch: batch-544
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/595
head: eb4aae4b2c7bc44d045878381a69da182ac8a932
range: 5ccb72d1e8e8951ad3bb24051f4040419831d6e2..eb4aae4b2c7bc44d045878381a69da182ac8a932
result: clean
---

# batch-544 review 1

## Verdict

The batch builds r42, r43, r44 and r45, and nothing needs fixing before the merge. Three minor observations follow. The runs in the brief all passed, but they do not include the scenarios of `decisions.feature`, so those were judged by reading.

## Findings

### f1 Minor observation: the list has room for only about ten more decisions
- item: i1860
- where: shopfloor/plugin/scripts/decision_read.py:64
The item measures the old list at 33,400 characters for 105 decisions. Dropping the 57 characters before each short name removes about 6,000, which leaves about 27,400 of the 30,000 allowed (worked out from the item's figures, not run). At about 260 characters an entry, the list reaches the limit after some ten more judgement decisions. The code does not bound the list. The r44 scenario runs on shopfloor's own decisions, so it will fail in whichever batch or session adds the decision that crosses the limit, with nothing in that change at fault. The item asks for "room for the list to grow". A later item could bound each summary's length or shorten the list further.

### f2 Minor observation: under --json the list is probably still over the answer limit
- item: i1860
- where: shopfloor/plugin/scripts/decision_read.py:65
The JSON form adds about 32 more characters an entry than the plain form (the keys `short_name` and `summary`, with quotes and braces). For 105 decisions that comes to about 30,800 characters, over the 30,000 limit. This is an estimate from the item's figures, not a run. The r44 scenario runs only the plain form, which is also the form the agents' definitions and the brief name, so no agent is told to use the longer one today.

### f3 Minor observation: two code-map texts lag behind the change
- item: i1860
- where: shopfloor/docs/reference/code-map.md:162
The row of `scripts/decision_read.py` still opens with the synopsis `shop spec read decision <id>...`, where the module's docstring now says `<short name>...`. The row of `tests/scripts/test_decision_read.py`, at line 1048 and not touched by the change, still says decisions are read "by id and by number" and does not mention the new short name test. Fix: update both rows when the map is next edited.
