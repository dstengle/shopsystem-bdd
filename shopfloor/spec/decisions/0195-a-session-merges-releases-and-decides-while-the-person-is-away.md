---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-session-merges-releases-and-decides-while-the-person-is-away
kind: design-decision
summary: "A session merges, releases and makes the calls itself and keeps working while the person is away, stopping only for a decision that is really the person's."
date: 2026-12-11
status: accepted
tier: judgement
source: [quote-42, quote-87]
---

# 0195. A session merges, releases and decides while the person is away

## Context

Promoted from directive-1 (quote-42: You can merge when you need to. Do releases when you need to. Make the calls when I'm not available.) and directive-15 (quote-87: Keep working unless you need real decisions from me.), which had stood as a rule of CLAUDE.md only.

## Decision

A session merges a batch's pull request and releases the plugin when the work calls for it, makes the calls that come up itself, and keeps working while the person is away. It stops to ask only for a decision that is really the person's: a choice of direction, scope or priority no requirement, decision or directive settles.
