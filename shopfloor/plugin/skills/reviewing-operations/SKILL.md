---
name: reviewing-operations
description: Use when the person asks how the system performs across batches, whether batches are getting cheaper, faster or cleaner, or what the figures say should change. Also when a batch has merged and five or more batches have closed since the last operational review. It runs the operational review of the batches since the last one, reads each trend that moved and each outlier, and turns each that calls for work into a backlog item or a note on an item that already covers it. Not for one batch's cost and causes (analyzing-a-batch).
---

# Reviewing Operations

## Overview

Each batch is measured when it merges (`shop measure batch`). One measurement says little about where the system is going; the operational review follows each figure across the batches since a batch, as a trend, and names each batch whose figure stands apart from its trend as an outlier. This skill runs that review every few batches and closes the loop from figures to work: each trend or outlier that calls for work becomes a backlog item, or a note on an item that already covers it. It names nothing it did not measure.

Scripts (`<scripts>`): `<this skill's base directory>/../../scripts/`, run with `python3`. `<shop>` is the context's shop folder, as `shop work context paths` prints it.

## When

Run it when the person asks, or after `shop work batch merged` once **five** batches or more have closed since the last operational review. The last review is the newest record `<shop>/records/measurements/<date>-operational-review-<first>-to-<last>.md`; with none, review from the first measured batch.

## Process

1. **Find where the review starts.** The newest `<shop>/records/measurements/*-operational-review-*-to-batch-<n>.md` names the last batch it reviewed, `batch-<n>`; the review starts at the batch after it, the first batch since that review. With no review record, it starts at the oldest batch with a measurement under `<shop>/records/measurements/`. Fewer than five measured batches since the last review, unless the person asked: say so and stop.
2. **Run the review.** `python3 <scripts>/shop measure review batches --batch batch-<first>` prints each figure's trend (its value batch by batch and how far it moved from the first batch that gives it to the last) and each outlier, and keeps them as the review's record under `<shop>/records/measurements/`. Commit that record with `git` if it is not committed yet. Carry into the report anything it says it could not read.
3. **Read what moved.** For each trend that moved and each outlier, say what moved, by how much and over which batches, from the review's own figures. A figure the review does not print is not named; read no transcript and guess no cause. Judge for each whether it calls for work: a cost, a time or a count of findings or defects that grew, or an outlier that a change to the workflow could have kept in line. A move with nothing to do is reported, not turned into work.
4. **Look for an item that already covers it.** `python3 <scripts>/shop work backlog` lists the backlog; an open item whose title already takes in the figure's cause covers it.
5. **Turn each that calls for work into the backlog**, in the same turn:
   - covered by an item: `python3 <scripts>/shop work annotate <b> "<the figure, its move and the batches, from the review>"`;
   - not covered: `python3 <scripts>/shop work idea "<what to change, in this context's terms>" --note "<the figure, its move and the batches, from the review>"`.
6. **Report** to the person: the batches reviewed, each trend that moved and each outlier with its figures, each item written or annotated with its id, and each move left with nothing to do and why.

## Red Flags

| Thought | Reality |
|---|---|
| "Cost probably grew because of the new skill" | Name only what the review measured; a cause is the item's to find |
| "I'll remember to look at this trend next time" | What calls for work goes into the backlog now, with `work idea` or `work annotate` |
| "There's already something like this, I'll write another item anyway" | Annotate the item that covers it |
| "Only two batches since the last review, but let's run it" | Five or more, unless the person asked |
| "I'll dig into the batch's transcripts" | One batch's causes are analyzing-a-batch's; this review reads the trends |
