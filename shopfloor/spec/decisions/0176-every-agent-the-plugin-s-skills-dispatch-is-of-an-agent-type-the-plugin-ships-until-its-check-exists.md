---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-agent-the-plugin-s-skills-dispatch-is-of-an-agent-type-the-plugin-ships-until-its-check-exists
kind: design-decision
summary: "A skill, an agent definition or a brief the plugin writes dispatches each agent by a subagent type of plugin/agents/, never general-purpose and never unnamed; judged until b1098 delivers tests/scripts/test_agent_types.py and writes its successor at the check tier the person chose."
date: 2026-12-05
status: accepted
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-agent-the-plugin-s-skills-dispatch-is-of-an-agent-type-the-plugin-ships-checked]
source: [quote-1, quote-178]
---

# 0176. Every agent the plugin's skills dispatch is of an agent type the plugin ships, until its check exists

## Context

The person chose this rule as a check-tier decision on 2026-12-05 ("Using specific subagents rather than general purpose.", an answer to the session's question; quote-1 and quote-178 asked before). 0174 named tests/scripts/test_agent_types.py as its enforcer before the file existed, which test_decision_checks' live-tier test refuses: it failed main and stopped batch-230's review. Until b1098 lands the rule is judged, as decision 0123 did for a check not yet built.

## Decision

Each agent dispatched by a skill (plugin/skills/*/SKILL.md and the briefs beside them), an agent definition (plugin/agents/*.md) or a brief a shop command writes (batch_driver.py's) names a subagent_type shopfloor:<name> whose plugin/agents/<name>.md exists: the batch's driver, an item's shaper and a finding's fixer get types of their own (b1098). No such text names general-purpose, and none dispatches an agent without naming its type; the fallback for a host without the plugin's agents is dropped. A research or one-off agent a session starts outside a skill's steps is not covered. b1098 delivers tests/scripts/test_agent_types.py and, in its batch, writes this decision's successor at the check tier naming that test.

## Alternatives

Keeping 0174 at the check tier: main fails until b1098 is built. Building b1098 first: it is medium and not in the launch set.
