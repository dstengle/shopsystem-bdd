---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-435/review-1
kind: review
batch: batch-435
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/453
head: f38db54fefea8c50302b59eb5cf3cf19f716180e
range: af8718386d153c9cc55bf0f98bbb549662c67d09..f38db54fefea8c50302b59eb5cf3cf19f716180e
result: clean
---

# batch-435 review 1

## Verdict

The batch does what i1645 asks. Both skills, the item-shaper agent, `workflows/shape.js` and "Working with the session" now describe refinement and shaping as decision 0213 does. Each of the four checked files names `work refine` and `work send-back`. I checked that `shop work send-back` accepts a `shaped` item as well as a `refined` one (`plugin/scripts/backlog_moves.py:22`), so the shaper can send an item back after `shop work ready` refuses, as the agent now says. `shop work shape` takes `--note` as optional (`plugin/scripts/backlog_cli.py:33`), so the shaper's bare `shop work shape b<n>` works. Every run passed at `Head:` and at the base, and the change is well under the size limit. Nothing needs fixing before the merge.

## Findings

### f1 Minor observation: the shaper's reply cannot say that `work shape` refused the item
- item: i1645
- where: plugin/workflows/shape.js:22
The agent definition now says to run `shop work shape b<n>` first and, when it refuses an item that is not `refined`, "say so and stop" (`plugin/agents/item-shaper.md:16`). The reply schema's `state` still allows only `ready` or `shaped`. A shaper stopped at that refusal must therefore report `shaped` for an item that is still an idea. `sentBack` is false, so the wave's result shows the item as shaped and not ready, which is wrong. The fallback for an empty reply (line 41) also returns `state: 'shaped'` whatever the item's real status is. Reproduction: run the workflow with an item still at `idea`. The shaper's `work shape` is refused, and the reply it can give says `shaped`. Hardening: add a state such as `refused` or `not shaped` to the enum, or make the fallback say the state is unknown.

### f2 Minor drop: brainstorming's end loses why no plan is written
- item: i1645
- where: plugin/skills/brainstorming/SKILL.md:41
The edit removed the clause "the readiness bar is the check, a batch's tasks the plan" from "The end". The item does not ask for this, and the clause gave the reason no design document or plan is written. It is rationale only and changes no behaviour.

### f3 Minor drop: an overlong line in "Working with the session"
- item: i1645
- where: plugin/docs/working-with-claude.md:44
The rewrapped paragraph leaves one source line much longer than the file's other wrapped lines ("what it's about to shape and shapes it, with no document for you to approve. Type \"just go ahead\" at any point and it stops asking, tells you the calls it"). It renders the same; only the source is uneven.
