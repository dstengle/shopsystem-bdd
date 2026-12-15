---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-15-the-shop-browser-s-screens-for-seeing-where-the-work-stands-in-direction-d
kind: design
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-15
---

# The shop browser's screens for seeing where the work stands, in direction D

# The shop browser's screens for the job "see where the work stands", drawn in direction D

## What they are for

The product owner opens the shop browser first to see the batch being built and what is in it, then the work coming up
for new batches, grouped by epic and by feature, with each feature's progress (quote-310 to quote-314, quote-326). The
first version only shows things: the person does nothing there yet (acting from the browser is i1614).

The job and its three features are declared in the product (decision 0210):

| Feature | Its queries | Screen |
|---|---|---|
| see-the-current-batch | batches.monitor, backlog.show | Work (top card), Batch |
| see-upcoming-work-by-epic-and-feature | epics.show roadmap, epics.show, backlog.list | Work (Up next) |
| see-a-feature-s-progress | product.show feature | Feature |

## Direction D

The application layout of the workbench (a left menu: Work, Product, Requirements, Goals, Decisions; search at the top
right), and the floor's way of showing work done: a segmented bar, one segment per item, green for delivered, blue for in
a batch, grey for not started; dark green cards for what was just delivered.

## The screens

- **Work** (`mockups/work.html`, `work-1280.png`, `work-400.png`): the current batch with each item's title, a sentence
  on what it gives the person, its state (built, being built, waiting its turn) and the feature it is for; the three
  batches just delivered beside it; then Up next: each started epic with its features as cards, each with its progress
  and the items left, and the items of an epic in no feature counted in one dashed box.
- **Batch** (`mockups/batch.html`, `batch-1280.png`, `batch-400.png`): the batch's stages (started, building, reviewed,
  merged) with the one it is in, its items with what each is for and how long it has taken, and what happens next in plain
  words, with whether anything needs the person.
- **Feature** (`mockups/feature.html`, `feature-1280.png`, `feature-400.png`): delivered of all, large, with its bar;
  the job it serves with the job statement and the queries it is made of; its items grouped as delivered, in a batch and
  not started.

## Rules the drawing settled

- An item counts as delivered once its batch is merged; an item built in an open batch is "built", counted as in a
  batch, never as delivered (decision 0209: progress is delivered of all).
- Every count says what it counts: "4 of 6 delivered, 1 in a batch", never a bare "done".
- An item is shown by its short title and a sentence of what it gives the person, never by its id alone.

## What the screens need that the shop lacks

- A feature's items and progress: i1617.
- Upcoming work grouped by epic and feature: i1618.
- An item's short plain title and its one sentence for the person: the titles of the backlog run to 250 characters
  (i1595's note); the sentences in the mock-ups are written by hand.
- How long an item has been built and the batch's cost so far, which the batch's page shows: no query returns them
  while the batch is open.

The data in the mock-ups is invented but consistent across the three screens (batch 416 does not exist).
