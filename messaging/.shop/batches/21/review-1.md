---
id: review/missingmass.io/shopsystem/messaging/batch-21/review-1
kind: review
batch: batch-21
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/512
head: 6e0d52273ebf0e25c5fc4fc557399fef3d79834d
range: 2700010031b011f92e26b7465e6673347b452e1f..6e0d52273ebf0e25c5fc4fc557399fef3d79834d
result: clean
---

# batch-21 review 1

## Verdict

The batch builds i19 as its chore asks, and I have no findings. The shop agent's adapter now runs Claude Code with `--permission-mode bypassPermissions` and no allow-list. `TOOLS` and `dontAsk` are gone from `scripts/shop_agent.py`, and `MESSAGING_AGENT` still replaces the whole command line. The commits touch only the chore's two files.

The test change was checked for weakening and does not weaken anything. The test that asserted the allow-list and the missing Edit and Write was replaced, and its new assertions are stricter: the command line must equal exactly `agent.AGENT` plus `--permission-mode bypassPermissions`, with no `--allowedTools` and no `TOOLS` attribute.

Other checks:
- **Leftover references:** none. A grep of the context's Python, Markdown and `.feature` files finds `TOOLS`, `dontAsk` or `allowedTools` only in i18's and i19's backlog files and batch-20's review.
- **Size:** `shop_agent.py` is 107 lines, under the 300-line limit. The change is 2 files and 26 lines, under the limit of 1000.
- **Runs:** all three pass, as they did at the base.
- **Judgement decision:** the decision on the messaging backbone is not touched.

## Findings

None.
