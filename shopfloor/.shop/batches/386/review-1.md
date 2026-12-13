---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-386/review-1
kind: review
batch: batch-386
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/407
head: 32a79b227846bfa28198c666bd9a46d8eea372e6
range: ebc14ded03dccd5570710a235155d193e8ca052c..32a79b227846bfa28198c666bd9a46d8eea372e6
result: fix-now
---

# batch-386 review 1

## Verdict

The batch builds r61 to r65. r66 is built, but it also reports an L1 for two invariants whose While clauses can never hold together. There is one finding to fix and one observation.

## Findings

### f1 Important fix now: two invariants whose While clauses exclude each other are reported as an L1
- item: b542
- where: shopfloor/plugin/grammar/check.lp:516
`iopen(I,J)` asks only whether the joint state `iv(I,K,J,L)` breaks one of the two invariants. It never asks whether that state can exist. When the two While clauses contradict each other on one thing, the state is impossible, but it is still built and a break is still found in it. `contra(I,J)` then follows, and `spec logic` reports an error on two invariants that both hold without difficulty.

I traced this by reading; I did not run it. The pair uses the words of the codified-2 fixture:

```
While the `x` stage is `open`, a session always follows the stage.
While the `x` stage is `done`, a session never follows the stage.
```

- `_base` in `spec_solve_invariant.py` writes a coded thing as `c("x")` for both invariants. The one thing therefore gets `kval(W,c("x"),status,open,pos)` and `kval(W,c("x"),status,done,pos)`.
- The rule `_does` writes for the first line makes every session there follow `c("x")`.
- That breaks the second line, so `ibad` holds of the only joint state and `iopen` fails.
- Neither line breaks itself alone, so `ivoid` does not stop it, and `contra` is shown.

The same happens with no code at all, where one While clause says "no" and the other says "a":

```
While no session follows a stage, a session always has a worktree.
While a session follows a stage, the session never has a worktree.
```

Here `kna` and a positive `krel` of the same relation are both in the joint state. The session of the second line is given a worktree by the first line's "always", and the second line is broken.

Why it matters: r66 returns `L1` only while an invariant contradicts another. The message says "no state in which both apply meets both", but here there is no state in which both apply. Pairs like these, one rule for each value of a status or one for "has" and one for "has no", are an ordinary way to write invariants. Each would be an error that the author can clear only by removing a correct line. The existing test of `done` always against `open` never passes only because its two stages are separate things, so it does not cover this.

Fix: leave a joint state out when what the two While clauses say by themselves is inconsistent. That means one value both `pos` and `neg` of a thing, or one relation both `pos` and `neg` of the same things. Report `contra` only when at least one consistent joint state exists and each consistent one breaks an invariant. Judge consistency on the While clauses' own literals, before what an "always" adds, so that a real contradiction the "always" brings about is still found. Add both pairs above to `test_two_invariants_contradict_only_where_both_apply_and_no_state_meets_both`, expecting no finding.

### f2 Minor observation: a relation the untriggered side says is also read at the state before the trigger
- item: b542
- where: shopfloor/plugin/grammar/check.lp:481
The risk I checked was a pair put out by a state neither line describes. `krel(st(A,B,N),...)` takes every `rw` row at each state of the pair, while `kval` keeps state 0 and state 1 apart. In a pair of a triggered line and an untriggered one, the untriggered line is read at state 1 only. Its relations are still joined at state 0 with the values the triggered line's While clause gives.

Take a triggered line that applies to a `done` stage and sets it `open`, an untriggered line about a stage a session follows, and the invariant "While a stage is `done`, a session never follows the stage". State 0 then holds both `done` and the following, so `brk(st(A,B,0),I)` puts the pair out. Yet the untriggered line speaks only of the state after the set, where the stage is `open` and nothing is broken, so a clash there would be hidden.

I read this in the rules and did not run it. No line of the batch names this case, since r63 to r65 are about two lines on one trigger. A fix would take a late side's `crel` and `rnone` rows at state 1 only.
