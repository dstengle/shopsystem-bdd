---
id: review/missingmass.io/shopsystem/messaging/batch-14/review-1
kind: review
batch: batch-14
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/494
head: 28ec6717dfef88000e1eb0d2699c2a4aa6555b1a
range: 6119e92aa3cd883a69842e527cc9473a6c5b9e38..28ec6717dfef88000e1eb0d2699c2a4aa6555b1a
result: clean
---

# batch-14 review 1

## Verdict

The batch builds all six lines of i14 (threads#r1 to r6). `scripts/threads.py` lists, searches and reads the threads a participant is in. It finds a participant's threads both from the conversations kept with the participant and from what the participant's mailbox holds, so a conversation held only in the mailbox is found by correspondent (r3). Search changes nothing, so a thread a listing left out is still kept and found (r6). Every check in `## Runs` passed. The change is 607 added and 6 removed lines, under its limit of 1000, and the new Python files are all under 300 lines. The `mailboxes.hold` refactor keeps `deliver`'s behaviour. Transactions keep their conversation in `conversation_store` and deliver it to mailboxes (`transaction_store.py:95`, `:79`), so a transaction's thread is found like any other, as decision 0001 says. The code map (`shopfloor/docs/reference/code-map.md`) covers only shopfloor's files, so this context's new files need no row in it. Nothing needs fixing; there are two observations.

## Findings

### f1 Minor observation: read returns a conversation the participant is not in
- item: i14
- where: messaging/scripts/threads.py:46
`reading` ignores `--participant`. It prints any kept conversation and its messages, whether or not the participant is in it or its mailbox holds it. threads#r5 does not forbid this and no client depends on it today. But list and search keep to the participant's threads, and read does not. Reproduction: keep a conversation with only `participant-elsewhere` in it, then run `threads read --participant participant-p1 --conversation <id>`. It exits 0 and prints the whole thread. A later line could have read refuse a conversation that is not in `threads(root, participant)`.

### f2 Minor observation: the test helper takes a message line that starts with digits for a conversation id
- item: i14
- where: messaging/tests/scenarios/threads_world.py:94
`returned_ids` counts every output line whose first word is all digits as a returned conversation. `threads read` prints message text lines as they are, so a message that starts with a number (`2024 plan ...`) would be counted as an id. No scenario writes such a message today, so no test passes or fails wrongly. Hardening: in `returned_ids`, read only the lines a list or search prints, or match `<id> <subject>` only against ids that are actually kept.
