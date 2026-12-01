---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-plugin-has-a-brainstorming-skill-of-its-own-based-on-superpowers
kind: design-decision
summary: "The plugin ships its own brainstorming skill, adapted from superpowers' MIT-licensed one with its notice kept, and declares no dependency on superpowers."
date: 2026-11-30
status: accepted
tier: judgement
verified_by: [judgement]
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-plugin-depends-on-superpowers-for-brainstorming]
source: [quote-139]
by: "person"
---

# 0158. The plugin has a brainstorming skill of its own, based on superpowers'

## Context

Decision 0157 declared superpowers as a dependency. Tried on Claude Code 2.1.327, a user without the claude-plugins-official marketplace then has a plugin that fails to load. Superpowers is MIT licensed, so the person chose a skill of our own based on it.

## Decision

The plugin has a brainstorming skill adapted from superpowers' brainstorming (7.0.2, MIT, Copyright (c) 2025 Jesse Vincent), in this system's terms, ending in what shaping-items takes: no design document, plan or approval gate of superpowers'. The copyright and permission notice goes with the plugin, beside its own Apache 2.0 licence. .claude-plugin/plugin.json has no dependencies. A skill may name a superpowers skill it composes with and never requires it, as 0077 had it.

## Alternatives

The dependency (0157): a missing marketplace stops the whole plugin loading. Neither: no brainstorming for a user with this plugin alone.
