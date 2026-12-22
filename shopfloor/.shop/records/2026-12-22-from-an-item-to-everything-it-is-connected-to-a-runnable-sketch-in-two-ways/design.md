---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-22-from-an-item-to-everything-it-is-connected-to-a-runnable-sketch-in-two-ways
kind: design
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-22
---

# From an item to everything it is connected to: a runnable sketch in two ways

A runnable sketch, the first tried under i1675 and the first case for i1882. The person chose the flow on 2026-12-22 (quote-471): from an item to everything it is connected to. Nothing is settled yet: the two ways are for the person to try and change.

## The flow, whatever the channel

A person comes to an item to answer "why does this exist, and what became of it?"

1. They see what it is: its name, status and who raised it.
2. They see where it came from: the chain from their own words to this item, each step named.
3. They see what it is connected to, by kind: their words, the decisions it follows, its epic, the batch that built it, what it waits for and what waits for it.
4. They look at one of those things, which has the same header and its own connections, and go on or come back.

## The two ways

- **A. Look beside.** A connected thing opens in a panel beside the item (from the bottom on a phone). Good for checking several things without losing the item. It costs width, and the panel shows one thing at a time.
- **B. Go through.** A connected thing opens as the page itself, and the path taken is kept at the top. Good for following a trail. It costs keeping the first item in mind.

## What is real and what stands in

The items, words, decisions, epics, batches and findings are the shop's own on 2026-12-22. The origins of 21 items were set by hand, since items hold none until i1878, and the words and decisions linked to an item were read from its notes, as i1863 will do. Many items hold their title and status alone.

## What building it needs

i1859 (one expandable header for every artifact page), i1846 (the pages moved to MUI) and i1878 with i1880 (the origin and who raised an item).

## Files

`sketch.html` opens in a browser with nothing else needed. `App.tsx` and `data.json` are what it was built from, with the front end's own theme and packages.
