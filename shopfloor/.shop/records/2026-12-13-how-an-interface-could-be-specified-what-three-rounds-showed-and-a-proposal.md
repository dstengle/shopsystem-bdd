---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-13-how-an-interface-could-be-specified-what-three-rounds-showed-and-a-proposal
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-13
---

# How an interface could be specified: what three rounds showed and a proposal

The system had no way to specify an interface (quote-294). This says what three rounds of building the shop's pages
(epic-16, batches 390 to 400) showed of it, and proposes what to add. Nothing of it is built; it is for the person to
decide (i1553).

## What was said, and where it went

Of what was asked of the pages, some could be a requirement line and some could not:

| Kind of statement | Example | Where it went |
|---|---|---|
| What a page holds and links | the page of a requirement links the review of its batch | 51 requirement lines, each with a scenario |
| Place, order, grouping | what is left to do stands before the rest on the page; jobs head their requirements | chores i1565, i1571, i1581, i1579, each with a test and no requirement |
| How it holds up when drawn | no id is split over two lines; nothing is cut off at 420 wide | a note under the word Look, checked by the session's eye |
| What a person can do | a newcomer says what the product is in one step | the personas' tasks, kept in a brief and in no artifact |

The first kind needs nothing new. The second was met in nearly every slice. One line about order could be written
(an epic's items, i1575), and it reads badly. The fourth found what mattered most, and nothing of the system holds it.

## Proposal

1. **A person's task is an artifact of the product.** A job already says who wants what and why. A task under it says
   what that person must be able to do with the interface, and in how many steps: "A newcomer finds the test of a
   requirement from the front page in three steps". A review by persona is its check, as a scenario is a line's, and its
   result is kept with its date. The rounds then need no brief written by hand.
2. **An item has a Look part**, beside its requirements: short statements of place and drawing, each naming its check, a
   test, a browser check or the eye. A batch does not merge while one is unchecked. It replaces the chores above.
3. **A few checks run in a browser on every page**, written once: nothing wider than the window at 420, no id split,
   every link opens, no error in the console.
4. **The language gets no words for layout.** "Above", "first" and "folded" would need a model of a page's regions, for
   statements that change with every slice. The Look part holds them more cheaply.

In this order by worth: 2 and 3 are small and would have caught what the session's eye caught; 1 is the larger change and
the one that makes the personas' findings lasting.

## Questions for the person

- Is a task of the product's, as a job is, or of one interface's?
- Should a batch wait for its Look part, or only report it?
