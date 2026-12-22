---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-connected-thing-opens-beside-the-page-it-is-connected-to
kind: design-decision
summary: "On the page of any artifact, a connected thing opens in a panel beside it, from the bottom on a phone, with the same header and its own connections; its own page is one step further."
date: 2026-12-22
status: accepted
tier: judgement
verified_by: [judgement]
source: [quote-472, quote-471]
by: "the person, 2026-12-22"
---

# 0236. A connected thing opens beside the page it is connected to

## Context

The pages move to MUI with one header for every kind of artifact. The person tried a runnable sketch of the flow from an item to everything it is connected to, in two ways, on the shop's real data.

## Decision

Every artifact's page has, in this order: one header of the same form (its kind and name, its status, for an item who raised it, its title, and all its fields when opened), where it came from as the chain from the person's words to it, what it is connected to by kind, and its text. Choosing a connected thing opens it in a panel beside the page, which stays as it was; on a screen too narrow for both the panel comes from the bottom. The panel shows the thing with the same header and its own connections, one thing at a time, replaced by the next one chosen. It is closed to come back, or opened as its own page. The address of the page keeps what the panel shows, so the browser's back button and a copied link work.

## Alternatives

Going through: a connected thing becomes the page and the path taken is kept at the top. Good for following a trail, but the first item is lost from view; the person picked the panel.
