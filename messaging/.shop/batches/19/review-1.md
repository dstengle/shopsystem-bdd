---
id: review/missingmass.io/shopsystem/messaging/batch-19/review-1
kind: review
batch: batch-19
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/509
head: 88f69c680cae11c47dcfbcbb8815759e90d89f3d
range: 49577d90544100aa8e38a9e5e89cd151701b4c93..88f69c680cae11c47dcfbcbb8815759e90d89f3d
result: clean
---

# batch-19 review 1

## Verdict

The batch builds all four lines of i17. shop-agent#r1 is built: the shop agent keeps an agent run under the run's folder in the shop's repository. That run holds `handoff.json` and `message.txt`, the agent program runs with the repository as its working folder, and the answer is returned and kept after the last message. runs#r21 and runs#r22 are built in `runs.start` and `runs.answer`. mail-client#r26 is built by ctrl+s, which keeps the new conversation in the shop's mailbox with the shop as its participant.

Each `.feature` change is generated: g7 is retired into g21 and `features generate --check` passed. Every Python file the change touches is 300 lines or fewer, `runs.py` being the largest at 299. The change is 738 lines against a limit of 1000. The code map lists only shopfloor's files, so it binds none of the new messaging files.

`tests/test_agent.py` was rewritten from the shop's conversation to another participant's. This is not a weakened test. shop-agent#r1 now runs a shop conversation's agent in the shop's repository, which contradicts what the old assertion checked. The behaviour it covered is now tested in `test_shop_agent.py` and `test_answering_shop.py`.

The change does not go against decision 0001. There is one observation.

## Findings

### f1 Minor observation: a failed shop agent leaves its run current, so the next run on the conversation treats it as lost
- item: i17
- where: messaging/scripts/answering.py:26
The risk: `answering.answer` calls `runs.finish(started.run)` only after `runs.start` (and `runs.answer`) return. In a conversation with the shop, `runs.start` itself calls `answer(run, ...)`. When the agent program fails, `agent.AgentError` leaves `start` before `finish` runs. The except branch keeps the failure but leaves the run as the conversation's current one.

What I verified: `runs.current` reads the index that only `finish` clears (`runs.py:77-84`, `205-210`). Once the answering process exits, `status` gives `lost` (`runs.py:115-117`). The next `start` then retires that run's effects and builds the handoff with `lost=previous` (`runs.py:153-162`). `handoff._turns` marks the earlier message `interrupted` (`handoff.py:100-115`). So a refusal by the agent program is reported to the next shop-agent run as an interrupted turn. `test_a_failed_shop_agent_is_kept_as_the_conversation_s_failure` checks progress and the last author, but not `runs.current`.

Reproduction: register the shop's repository and write a message in a conversation with the shop. Set `MESSAGING_AGENT` to a program that exits 4 and run `answering.answer`. `runs.current(root, conversation)` is still the run's folder.

Hardening: call `runs.finish` in a `finally` once the run has started. No line names this case.
