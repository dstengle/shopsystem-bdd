---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-380/review-1
kind: review
batch: batch-380
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/401
head: a625479901b0dfbefa383daed461fda707425195
range: f4e2806da67f23851db3030378acf2f30b939c68..a625479901b0dfbefa383daed461fda707425195
result: fix-now
---

# batch-380 review 1

## Verdict

The batch builds r135 and r136, and r137 and r138 for most states. One finding to fix: a cover that holds only because an attribute's listed values are exhaustive is missed, so the item is made ready where the line says refuse. No check in the runs failed, and the change is under the size limit.

## Findings

### f1 Important fix now: a line covered by an If line that lists all its remaining values is not refused
- item: i1522
- where: shopfloor/plugin/scripts/spec_solve_cover.py:31
r137 and r138 refuse an item when a requirement covers another. The vocabulary entry says that is when the If line's precondition "holds in every state in which the precondition of the overridden requirement holds". The check misses this when the covered line excludes a value and the If line lists all the others.

Risk checked by reading; I ran nothing. The fixture's notes have the lifecycle `draft`, `active`, `retired` and no other value (`tests/scripts/fixtures/domain-model/spec/modules/notes.md:16`). Take these two lines:

```
While a note is not `draft`, when the person archives the note, the notes service shall keep the note.
While the status of a note is one of `active` or `retired`, if the person archives the note, then the notes service shall refuse the request.
```

The If line holds in every state of the first line, so the first line can never apply. In `covering`:

- The first line gives one state, whose only status fact is `cond(status, draft, neg)`.
- The If line gives two states, one needing `active` `pos` and one needing `retired` `pos`.
- `BACKGROUND` derives a `neg` from a `pos`, never a `pos` from the `neg` of every other value, so neither state is met.
- `covering` gives nothing, and `work ready` makes the item `ready` with only the precedence note.

The converse pair (`each-of` in `test_spec_solve_cover.py`) is recognised, so the answer depends on which of two equivalent wordings the author used. "is not `x`" and "is one of `x` or `y`" are both common in this repository's lines, so this is ordinary wording.

The module's docstring says the answer errs towards not saying a cover. That is right for conditions it cannot read, but the listed values are already in `ctx.domain` as `val(K,T,V)` facts.

Fix: before matching, split a state of the covered line that has a `neg` condition on an attribute with a closed list of values into one state for each value left, and require each to be met. Leave out attributes whose values are open (ordered by number, or of a type). Add the pair above to the covering cases, and to the non-covering cases one where the If line lists only some of the remaining values.

### f2 Minor observation: a condition on what a reply returned can be met by another thing, so a cover could be said wrongly
- item: i1522
- where: shopfloor/plugin/scripts/spec_solve_cover.py:65
The docstring says a cover is said only when the covered line's own words entail it, and that what the facts leave out is marked `unsaid`. Risk checked by reading: `State.trigger` emits `unsaid` for a reply only when the trigger has a `param` or `noparam` atom. `spec_lf_facts_request.reply` also drops the `result` atom (`_result`), which ties the returned thing to the reply, and nothing marks that.

So an If line on a reply that "returns a note", with a state on that returned note, gives only a condition on some note. A line on the same reply whose While states the same condition of a different note would meet it, and the item would be refused for a line that can still apply. No live line I read has this shape. Fix: in `State.trigger`, emit the result as a fact on its referent, or emit `unsaid` when a `result` atom is present.

### f3 Minor observation: the command reference and its reasons do not mention the new refusal or the warning
- item: i1522
- where: shopfloor/plugin/docs/reference/commands.md:298
The `shop work ready` section lists what the bar checks: lines parse, `shop spec logic` finds no clash naming them, and scenarios are written. It does not say that the command now refuses a line that could never apply, or that it prints `work ready: warning: precedence ...`. The tutorial, the internals tour and the shaping-items skill were updated. The section sends the reader to Troubleshooting for the meaning of each reason, and the change does not touch that file either. A sentence in each would close it.
