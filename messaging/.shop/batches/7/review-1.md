---
id: review/missingmass.io/shopsystem/messaging/batch-7/review-1
kind: review
batch: batch-7
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/466
head: d21bcecc4b81da88662c2c1065caea9d7fea4ecb
range: 29d6acc454dbad2bfa1598476f5fa2cd4501cf38..d21bcecc4b81da88662c2c1065caea9d7fea4ecb
result: clean
---

# batch-7 review 1

## Verdict

The batch builds all six lines of i6 (r16 to r21). The store keeps one folder for each conversation in `filed.txt`, so filing a conversation again moves it. Filing with no folder name is refused, and the refusal names the folder. Listing the inbox gives the conversations in no folder, and listing a folder gives that folder's conversations, each with its subject, last message, status and progress. No test was removed or weakened. The `refuses` step was made general and still checks that nothing beyond the Givens is kept. The features check and the bindings check passed. Every Python file stays under 300 lines, and the change is under the size limit. Nothing needs fixing now; there are two observations.

## Findings

### f1 Minor observation: a folder named "Inbox" cannot be told apart from the inbox
- item: i6
- where: messaging/scripts/mail_client_folders.py:17
`FolderItem` shows `INBOX` ("Inbox") for the folder `None`, and shows a folder's own name for every other folder. The store accepts any non-empty name, "Inbox" included. Reproduction: open a conversation, press ctrl+f, type `Inbox` and press Enter. The folders pane then shows two "Inbox" rows. The first lists the conversations in no folder and the second lists the one just filed. The subtitle reads "Inbox" for both. No line names this case. Hardening would be to refuse a folder named "Inbox", or to show the inbox under a label no folder can take.

### f2 Minor observation: the decisions check fails at the base and at Head
- item: -
- where: -
`shop spec decisions --check` reports `failed` at Head and at the base: "spec/decisions/index.md is not what `shop spec decisions` writes: run it". The batch did not touch `spec/decisions/index.md`, so this failure is not the batch's. It also means the decisions index went unchecked for this batch.
