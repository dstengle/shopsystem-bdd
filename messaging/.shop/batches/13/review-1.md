---
id: review/missingmass.io/shopsystem/messaging/batch-13/review-1
kind: review
batch: batch-13
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/493
head: 74df468823f0272ed31c36360eac180a83ce52b0
range: 1d9f73e8df7a5172a987168ca923e3ee60f4b774..74df468823f0272ed31c36360eac180a83ce52b0
result: clean
---

# batch-13 review 1

## Verdict

The batch builds all five lines of i12. `notices subscribe` keeps a subscription in the participant's mailbox and prints it (r1). `notices announce` keeps a notice only for each participant whose mailbox holds a subscription to the milestone, and prints it (r2, r3). It records the key on the notice (r4). It keeps no notice for a mailbox that already holds one with that key (r5). Each scenario's world sets up the state its line names, and the r3 and r5 tests would fail if the guard they cover were missing. The new Python files are well under 300 lines. The `.feature` file was made by `features generate`: the `--check` run passed. No tests were removed or weakened. The change is under the size limit. Nothing has to be fixed now; there are three observations.

## Findings

### f1 Minor observation: the model says the notices operations return nothing, but the lines say they return the subscription and the notice
- item: i12
- where: messaging/spec/modules/conversations.md:177
The new `service notices` block declares both operations as `outcomes: done`, with nothing returned:

```
service notices
  operation announce(milestone, key)  outcomes: done
  operation subscribe(participant, milestone)  outcomes: done
```

But r1 says the service "shall ... return the subscription", and r2 and r4 say it "shall ... return the notice". In the same file, an operation that returns something says so, as `questions.ask` does with `outcomes: done → the question`. The CLI prints the subscription and the notices anyway, so nothing observable is wrong today. But the model and the lines disagree, and any tool that derives outputs from the model would see these operations as returning nothing. The fix is `outcomes: done → the subscription` on `subscribe` and `outcomes: done → the notice` on `announce`.

### f2 Minor observation: the model's `milestone.type` values are not built or checked by anything
- item: i12
- where: messaging/spec/modules/conversations.md:181
The model gives `milestone` a `type` attribute limited to `slice-closed | batch-merged | pull-request-ready | transaction-answered | transaction-delivered`, and the vocabulary adds each value. No line of i12 names a type. The store accepts any one-word milestone name, so `notices announce --milestone anything` is accepted and kept (`_named` in `notice_store.py`). So the model promises a closed set that the code does not enforce. Either a later line should constrain the type, or the attribute should come out of the model until one does.

### f3 Minor observation: a participant name with a newline can add a forged field to a subscription or notice file
- item: -
- where: messaging/scripts/notice_store.py:53
`_keep` writes each field as `<name> <value>\n`. The participant name is only checked by `mailboxes.mailbox`, which is outside this change: I read it to check this risk. It refuses an empty name, a name with leading or trailing whitespace, a slash, `.` and `..`, but not a newline inside the name. Reproduction: `notices subscribe --participant $'a\nmilestone x' --milestone m`. This writes a second `milestone x` line, which `_fields` reads as the milestone, so the subscription follows `x` instead of `m`. It also creates a mailbox folder whose name contains a newline. No client sends such a name today. Hardening would be to refuse any name that does not match `^\S+$`, as `_named` already does for milestones and keys.
