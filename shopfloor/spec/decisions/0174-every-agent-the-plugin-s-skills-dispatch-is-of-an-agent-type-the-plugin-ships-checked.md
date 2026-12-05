---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-agent-the-plugin-s-skills-dispatch-is-of-an-agent-type-the-plugin-ships-checked
kind: design-decision
summary: "A skill, an agent definition or a brief the plugin writes dispatches each agent by a subagent type of plugin/agents/, never general-purpose and never with the type left unnamed; a one-off agent a session starts on its own is outside it."
date: 2026-12-05
status: superseded
tier: check
enforced_by: [tests/scripts/test_agent_types.py]
verified_by: [check]
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-agent-the-plugin-s-skills-dispatch-is-of-an-agent-type-the-plugin-ships]
source: [quote-1, quote-178]
---

# 0174. Every agent the plugin's skills dispatch is of an agent type the plugin ships, checked

## Context

The person asked twice why general-purpose agents are dispatched (quote-1, quote-178) and, asked which part should be a check-tier decision, answered on 2026-12-05: "Using specific subagents rather than general purpose." b34 gave the batch's tasks the batch-implementer type, but building-a-batch still names general-purpose for the driver, and its fix subagents and shaping-items' parallel shapers name no type: their rules travel in each brief instead of a definition that fixes tools, model and rules. Supersedes 0173, whose source named no quote.

## Decision

Each agent dispatched by a skill (plugin/skills/*/SKILL.md and the briefs beside them), an agent definition (plugin/agents/*.md) or a brief a shop command writes (batch_driver.py's) names a subagent_type shopfloor:<name> whose plugin/agents/<name>.md exists: the batch's driver, an item's shaper and a finding's fixer get types of their own (b1098), as the implementer, the reviewers and the trial runner have. No such text names general-purpose, and none dispatches an agent without naming its type; the fallback for a host without the plugin's agents is dropped, since the plugin is installed with them. A research or one-off agent a session starts outside a skill's steps is not covered. tests/scripts/test_agent_types.py enforces it over those files.

## Alternatives

A judgement decision: the person asked for a check, and the drift it prevents (a skill edit reintroducing general-purpose) is what a check catches. general-purpose kept for the driver: its rules then live only in a brief, untested. One generic shopfloor:worker type: no tools or rules fixed per role, and measure batch could not tell roles apart.
