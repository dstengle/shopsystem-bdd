---
id: review/missingmass.io/shopsystem/messaging/batch-23/review-1
kind: review
batch: batch-23
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/514
head: cbf9240fb166147e2a81d048ec3826696a37ee18
range: be911d1f048f569767caefc9b37b6cad2420328e..cbf9240fb166147e2a81d048ec3826696a37ee18
result: clean
---

# batch-23 review 1

## Verdict

The batch builds both of i21's lines. A message written in the message field keeps its line breaks in the conversation store and in the conversation pane. The Enter and Alt+Enter keys and the `--no-send-on-enter` mode are the presentation the item's shaping assigns to `run_test` tests, and those tests are present. No test is removed or weakened. Every Python file the change touches stays under 300 lines. The runs pass as they did at the base. There are two observations and nothing to fix now.

## Findings

### f1 Minor observation: with sending on Enter turned off, a plain terminal may give no key that sends
- item: i21
- where: messaging/scripts/mail_client_panes.py:79
`LinesField` binds Enter to a new line and Ctrl+Enter to send. The item's notes point out that Shift+Enter reaches the program only in a terminal that reports it, such as one using the kitty keyboard protocol, so Alt+Enter is bound as well. Ctrl+Enter has the same limitation: most terminals send it as the same byte as Enter, so under `--no-send-on-enter` it inserts a new line and nothing sends the message. `test_with_sending_on_enter_off_enter_starts_a_new_line_and_ctrl_enter_sends` drives Textual's pilot, which delivers `ctrl+enter` directly, so the test cannot show this. Reproduction: run `mail_client --no-send-on-enter` in a terminal without the kitty keyboard protocol, write a message and press Ctrl+Enter; a new line starts. Hardening: also bind a send key that every terminal delivers (for example Alt+Enter or Ctrl+S in this mode), and name it in the footer.

### f2 Minor observation: line breaks at the end of a message are not kept
- item: i21
- where: -
r27 says "keep every line break in the message". `conversation_store.add` (messaging/scripts/conversation_store.py:72, which the change does not touch) writes `text.rstrip("\n") + "\n"`, and `messages` strips the end again. A message ending in one or more line breaks typed with Alt+Enter is therefore kept and returned without them. Breaks inside a message are kept, which is what the scenarios check. I checked this to see whether the store drops breaks the line covers: it drops only the trailing ones. Reproduction: write `a`, Alt+Enter, Alt+Enter, Enter; the conversation keeps `a`. If the line is meant to cover trailing breaks, keep the text as written in `add` and `messages`, or trim the trailing breaks in the field before sending; otherwise narrow the line in a later item.
