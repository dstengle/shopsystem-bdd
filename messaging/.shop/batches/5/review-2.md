---
id: review/missingmass.io/shopsystem/messaging/batch-5/review-2
kind: review
batch: batch-5
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/461
head: 648b0ea791becd0a651353b3ff61d7d04d79acf7
range: c8b6156b73641a2d36b194873a62c56a831747bb..648b0ea791becd0a651353b3ff61d7d04d79acf7
result: clean
---

# batch-5 review 2

## Verdict

The fix names a failure that happened while no mail client ran, both when the client starts and when its conversation is opened. f1 is fixed. There is one observation about the test.

## Findings

### f6 Minor observation: the test for opening a conversation passes without the code added to show
- item: i4
- where: messaging/tests/test_failure_kept.py:39
`test_a_failure_kept_while_quit_is_named_when_its_conversation_is_opened` uses the same fixture as the test for when the client starts. That fixture has only one failed conversation, so `on_mount` puts the failure on the status line before `ctrl+l` and `enter` are pressed. The assertion after opening the conversation would still pass if the new lines in `show` (`mail_client.py:159-162`) were removed, so that path is not really tested. To test it, keep a second failed conversation in the fixture, or one that fails after the client has started without `look` noticing, and assert that opening it puts its own subject on the status line.

## Earlier findings
- f1: fixed
