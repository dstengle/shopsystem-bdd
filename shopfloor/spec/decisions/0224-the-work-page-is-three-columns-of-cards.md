---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-work-page-is-three-columns-of-cards
kind: design-decision
summary: "The work page shows prioritized work, work being done and work completed as three columns side by side, each item or batch a card that links its page."
date: 2026-12-18
status: accepted
tier: judgement
by: "the person, 2026-12-18"
---

# 0224. The work page is three columns of cards

## Context

The person asked for a work page in the browser showing prioritized work, work being done and work completed (quote-415), and set its look (quote-416): 'It should use a three column view with cards'.

## Decision

The work page lays out its three parts as three columns side by side, left to right: prioritized work, work being done, work completed. Each item is a card with its id and title, a link to its page; a batch in the middle column is a card holding its status and its items' cards.

## Alternatives

Three stacked sections or tables, one under another (the front page's layout); not chosen, the person asked for columns with cards.
