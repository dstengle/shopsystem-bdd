---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-14-the-shop-browser-s-experience-whatever-the-channel-things-names-and-five-flows-a-first-draft
kind: design
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-14
---

# The shop browser's experience, whatever the channel: things, names and five flows, a first draft

The first half of brainstorming a front-end (i1596), tried on the shop browser (i1595): what holds in any channel. A
draft by the session for the product owner to correct; nobody has agreed it. It names no screen.

## The things, and what to call them

| What the person recognises | What the system calls it | Why the name matters |
|---|---|---|
| The product: what it is and who it is for | product, actor | |
| A job someone wants done | job | |
| Something it does | capability | "capability" was unexplained to the newcomer in the reviews |
| A rule it keeps | requirement | |
| The proof that it keeps it | scenario, test | one thing to the person, two in the system |
| A goal being worked towards | epic | jargon |
| A piece of work | item | jargon |
| A delivery: what changed together | batch | jargon |
| The reason: what you said, what was decided | quote, design-decision | |
| A question waiting for you | an item in `needs-input` | on no page of its own today |

They relate in one line: a **product** serves **jobs** through **what it does**, each a set of **rules** with their
**proof**; **work** towards a **goal** changes the rules in **deliveries**, each for a **reason**.

## The flows

1. **Where do we stand?** Know what is waiting for me, what changed since I last looked and what is being built; decide
   what to give my attention to.
2. **What does it do for a job?** Choose a job; know the rules that serve it and which are not built; decide what is
   missing.
3. **Why is this here?** Find a rule; know whether it has been replaced, then what brought it and who asked; decide
   whether it still holds.
4. **Can I trust it?** Know what proves a rule and whether the proof passed, and when; decide whether to rely on it.
5. **Answer what waits for me.** Know the question, what it holds up and what was recommended; decide. The shop browser
   only shows things today, so this would be its first act that changes something.

## The first flow walked through as speech

> — Where do we stand?
> — Two questions are waiting for you. One delivery went out yesterday: the search. Nothing is being built. Do you want
> the questions?
> — What's the first?

It changed the draft twice. Speech can say one thing at a time, so the flow has to say **what matters most**: what waits
for the person, then what changed, then what is under way. The pages list these with equal weight and leave out the
first. And "since I last looked" needs the channel to remember the last visit, which fits the decision that progress is
the channel's.

It was one flow, walked by the session that wrote it. The others were not walked.
