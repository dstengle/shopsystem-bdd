---
id: review/missingmass.io/shopsystem/messaging/batch-24/review-1
kind: review
batch: batch-24
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/518
head: d8f5259a30a5df2eee80659cb6dfa2e840e62199
range: f4bed48f814e6e2336c2332fecf26c48b96ab060..d8f5259a30a5df2eee80659cb6dfa2e840e62199
result: clean
---

# batch-24 review 1

## Verdict

The batch builds i13's chore. The shop agent port's adapter now runs `python3 <repository>/plugin/scripts/shop work converse --message … --handoff … --json` in the shop's repository. Its answer is the `conversation answer` of the response when the outcome is `done`, and is kept as `answer.txt`. Any other outcome or exit raises an AgentError naming the command. `PERMISSION_MODE` and the Claude Code command line are gone, and `MESSAGING_AGENT` still replaces the whole command line with the brief on stdin. I checked shopfloor's `shop_converse.py` (lines 61-78): it takes `--message` and `--handoff` as text and answers `Response("done", {"conversation answer": …})` or `failed` with errors, which matches what the adapter parses. The one removed test asserted the Claude Code permission mode, which the item says goes; tests of the new command line, the answer and the failure replace it. Both files stay under 300 lines, and the runs passed. There are two hardening observations.

## Findings

### f1 Minor observation: a message that looks like an option is refused by `work converse`'s argument parser
- item: i13
- where: messaging/scripts/shop_agent.py:60
`command` passes the message and the handoff as separate argv words: `["--message", message, "--handoff", handoff_text(handoff)]`. shopfloor's `work converse` parses them with argparse (`shopfloor/plugin/scripts/shop_converse.py:65-66`). Argparse rejects a value that starts with `-` and has no space as a missing argument. So a person's message such as `-v` or `--help` makes the shop's parser fail rather than be answered. The adapter then raises an AgentError rather than answering. No line names such a message. Hardening: pass `"--message=" + message` and `"--handoff=" + handoff_text(handoff)` so that any text is taken as the value.

### f2 Minor observation: the graph run inherits the port's stdin
- item: i13
- where: messaging/scripts/shop_agent.py:104
On the graph path, `subprocess.run(line, input=None, capture_output=True, …)` leaves stdin inherited from the messaging process, where before it was always fed the brief. If `work converse`, or the headless agent it starts, reads stdin, it would block on the daemon's stdin rather than see end of file. I did not find such a read in `shop_converse.py`. Hardening: pass `stdin=subprocess.DEVNULL` when `MESSAGING_AGENT` is not set.
