---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-10-epic-2-s-batches-292-321-what-they-cost-what-was-forward-progress-and-the-simulation-spike-that-would-short-circuit-them
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-10
---

# Epic-2's batches 292-321: what they cost, what was forward progress, and the simulation spike that would short-circuit them

The person asked (2026-12-10) whether the batches and fixes of epic-2 are teaching anything, how much simulation and spikes could short-circuit them, and how many recent batches were forward progress. This is the answer, from each batch's plan and measurement record.

## Epic-2's batches, 292 to 321

| Phase | Batches | Cost | What it was |
|---|---|---|---|
| The compile target built | 292–297 | $20.83 | new capability: graphs compiled with the graph and langgraph targets |
| The baseline | 298 | $2.48 | the usual workflow on i1261 and i1252, beside i1265 run 1 |
| Run 1's defects | 299–302 | $18.83 | run 1 stopped at its first agent node (i1283–i1291) |
| Adapter spec groundwork and the graphs lines rewritten in model terms | 304–311 | $41.51 | notes example adapter spec (b865, i1302), the graph runner port (i1295) and its follow-ups, after quote-237/238 |
| Workflow fixes | 312, 313 | $4.72 | i1330, i1328 (with i1275) |
| Run 2's defects | 314–319, 321 | $31.78 so far (321 still building) | run 2 stopped at its first refusal (i1332–i1344); 315 also carried b1185 |

27 merged batches, about $120, and two abandoned (303, 320). No run of the LangGraph adapter has yet reached a review.

## Forward progress this session (batches 313–321)

Three moved the product forward: b1185 (changelog entries that never conflict, the person's design in quote-247), i1344 (two whose clauses in a line) and i1333 (`work batch status --json` in the read object form). i1328, i1341 and i1343 are small useful shop fixes. The rest repaired seams in the run path built in the batches just before.

## What is learned and what is not

- Learned and acted on: the changelog conflict (b1185), decision 0191 (the vocabulary defines terms, never business rules), decision 0192 (the word program retired).
- Repeated and not acted on: lines whose scenarios pass before they are built, returned at a batch's opening and reshaped: i1275 three times, then i1336, i1332 and i1344. Each costs an opening and a reshape. Shapers check this on a scratch lay only when told to. Filed as i1359.
- The defect pattern: almost every run-2 defect was an integration seam (the arguments a node is given, read shapes, a verb's roles, forwarding, a count kept by only one command). Each went through shape, open, build and review on its own, at $2–7 and 15–30 minutes. A seam defect is cheap to find by running and expensive to find this way. Run 2 met 13 at $2.44, most by reading the generated code past the point where it stopped.
- Smaller losses: the batch workflow's stall check stopped batch-314 twice while it was making progress (i1345); batch-320 was abandoned because i1342's r312 was not reworded before its batch opened.

## The short-circuit

A simulation spike (i1358): the compiled batches.run graph run against a fixture repository with scripted agent replies and the shop's own commands. It walks every path in one sitting (build, a finish refused three times, a submit conflict, fix-now findings over two review rounds, park, abandon) at no agent cost, fixes freely on a throwaway branch, and turns what it meets into one wave of items. Run 3 with real agents then mostly confirms. i1265 now depends on it.
