---
id: review/missingmass.io/shopsystem/messaging/batch-24/review-2
kind: review
batch: batch-24
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/518
head: d8f5259a30a5df2eee80659cb6dfa2e840e62199
range: d8f5259a30a5df2eee80659cb6dfa2e840e62199..d8f5259a30a5df2eee80659cb6dfa2e840e62199
result: fix-now
---

# batch-24 review 2

## Verdict

Tried on 2026-12-22 with today's main merged in: 132 tests pass, and six of seven real messages were answered well through the shop's conversation graph. A message that starts with a dash is refused, so the change is not merged as it is.

## Findings

### f3 Important fix now: a message that starts with a dash is taken for an option and is not answered
- item: i13
- where: messaging/scripts/shop_agent.py
`command` gives the message and the handoff as words of their own after `--message` and `--handoff`. The shop's parser reads a message such as `--help` or `-v` as an option: `work converse` answers `argument --message: expected one argument`, outcome refused, and the person sees a failure. Seen by running `work converse --message --help`.

Fix: give each joined to its option, `"--message=" + message` and `"--handoff=" + handoff_text(handoff)`, and hold it with a test of the command line built for a message and a handoff that start with a dash. In the same command, give the run no standard input (`stdin=subprocess.DEVNULL`) where `MESSAGING_AGENT` is not set, as review 1's f2 advised.
