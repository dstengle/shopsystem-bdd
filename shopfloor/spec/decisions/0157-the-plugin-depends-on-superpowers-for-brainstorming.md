---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-plugin-depends-on-superpowers-for-brainstorming
kind: design-decision
summary: "The plugin declares superpowers@claude-plugins-official as a dependency, its marketplace allows that marketplace, and the install steps add it; until the plugin has brainstorming skills of its own."
date: 2026-11-30
status: superseded
tier: judgement
verified_by: [judgement]
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/superpowers-composed-not-required]
source: [quote-136, quote-137]
by: "person"
---

# 0157. The plugin depends on superpowers for brainstorming

## Context

Decision 0077 had a skill compose with superpowers and never require it, so a user with only this plugin had no brainstorming. The person asked for a dependency for now, and for product and bounded context brainstorming skills as a backlog item. Tried in throwaway profiles on Claude Code 2.1.327: with the claude-plugins-official marketplace added, an install and an update bring superpowers in; without it, both complete and the plugin then fails to load.

## Decision

.claude-plugin/plugin.json declares dependencies: ["superpowers@claude-plugins-official"], with no version range, and .claude-plugin/marketplace.json allows claude-plugins-official in allowCrossMarketplaceDependenciesOn. The install and upgrade steps add that marketplace first and say what an unmet dependency looks like. A skill may rely on superpowers:brainstorming; shaping-items still decides how a brainstorming ends. To be revisited when the plugin's own brainstorming skills are delivered.

## Alternatives

Composing without requiring (0077): no brainstorming for a user with this plugin alone. Listing superpowers in this plugin's own marketplace: no marketplace to add, but a second copy for a user who has it already.
