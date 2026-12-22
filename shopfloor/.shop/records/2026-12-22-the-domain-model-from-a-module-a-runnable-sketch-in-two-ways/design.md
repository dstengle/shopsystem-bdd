---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-22-the-domain-model-from-a-module-a-runnable-sketch-in-two-ways
kind: design
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-22
---

# The domain model from a module: a runnable sketch in two ways

A runnable sketch for i1889, the second after the item's page. The person chose where it starts on 2026-12-22 (quote-479): from a module. Nothing is settled yet.

## The flow, whatever the channel

A person opens a module to answer "what is this part of the shop about, and what are its rules?"

1. They see what the module is for, its things and what can be done there.
2. They choose a thing and see what it means, how its status moves, how it relates to other things, what can be done with it, and every rule that speaks of it.
3. In a rule each word that names a thing leads to that thing, so they go from rule to meaning and back.
4. From an operation they see what it takes, gives back and refuses, and the rules it keeps.

## The two ways

- **A. Map.** The module opens as a drawing of its 15 main things and how they relate; the rest are a list below. It shows the shape of a module at once. It costs a choice of what is "main", and on a phone it is wider than the screen.
- **B. List.** The module opens as its things, each with what it means, the most connected first, with a search. It is quick for finding a thing by name and the same on a phone. It costs the picture of how things fit.

In both, a thing opens beside the module, as decision 0236 has it.

## What is real and what stands in

All of it is the shop's model on 2026-12-22: 10 modules, 667 things, their relations, 30 services and 1,982 rules. A thing's rules are found by its name in their sentences, so a common word such as "text" gathers rules that only mention it; an operation's rules are those its adapter contract lists. The main things are those with the most relations and rules, and the drawing's places were worked out beforehand. Rules derived from the model are not shown apart.

## Files

`sketch.html` opens in a browser with nothing else needed. `App.tsx` and `gather.py` are what it was built from.
