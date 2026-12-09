---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-09-downsides-of-durations-in-grammar-4-with-a-checked-timing-logic
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-09
---

# Downsides of durations in grammar 4 with a checked timing logic

# Downsides of durations in grammar 4, with a checked timing logic

Asked by the person on 2026-12-09, in the brainstorm of i1299 (report dstengle/shopfloor#6), after two clingo-dl
spikes showed a declared timing check is fast at realistic sizes, and after the person ruled that a timing
contradiction is an L1 that stops lines going in (quote-244). This weighs what the language, the checks, the
scenarios and the way specs are written lose or risk by taking durations in. Default values are left out (not yet
discussed).

## Evidence gathered for this analysis

- The spikes (throwaway, scratchpad): clingo-dl 1.5.1 with clingo 5.8.2. Unconditioned process graphs with loops and
  part-of: 200 processes x 40 steps in 1.3 s. Conditioned bounds: cost is the number of value combinations a
  process's conditions read; 320 combinations 0.4 s, 2,560-3,200 combinations 13-60 s solved case by case.
- An unsat-core run: each bound guarded by an assumption naming its line; on a batches.run-shaped graph the core
  named exactly the whole bound and the lower bounds on every alternative route (r12, r13, r14, r15, r20), leaving
  out the bound on a loop the cheapest run need not take. So a timing L1 can name its lines.
- clingo-dl ships prebuilt wheels for Linux x86-64, macOS x86-64 and arm64 and Windows (1.5.1); Linux arm64 lags at
  1.5.0.post1.
- grammar/language.md limit #16's last paragraph: `done`, `done-since`, `moment-compare` and `within` already parse
  but have no translation in `spec logic` and no scenario from `features generate`; a line using them does not
  conform. Time is already half in the language.

## The downsides

### 1. A timing L1 is about many lines, not a pair

Every L1 today names two lines on one trigger. A timing contradiction is a whole bound against the lower bounds of
every step on the cheapest run, on each alternative route, in one combination of conditions, possibly through a
part's contract. quote-244 asks that it "force the person/agent specifying to understand and adjust": a finding
that says only "unsatisfiable" does not. The unsat-core run shows the lines can be named; what is still missing is
the route and the condition case, and a minimal core costs one solve per line in it. Finding text and its cost are
real work, not a by-product.

### 2. A blocking check with a false positive has no way out

Since a timing L1 stops lines, any imprecision becomes a stall. Imprecision has known sources:
- a summary of a part taken as its worst case over its own states, when the caller's lines and the part's share an
  attribute the summary dropped (joint states matter);
- conditions held fixed for the whole run (the spikes' scope), when a step changes an attribute midway: this one
  misses contradictions rather than inventing them, but a later fix that models it would start blocking lines that
  passed before;
- a part-of or graph edge that is wrong in the model.
Pairwise L1s are rarely wrong because they are local. A global check that is wrong blocks an item whose own lines are
fine, and the shaper or batch parks with a question nobody can answer. Either it is exact on what it claims or it
needs a deliberate, recorded override, which weakens quote-244.

### 3. A contradiction can surface far from the line that caused it

With assume-guarantee, a unit's insides are checked against its contract and callers against the contract. Then:
- tightening a port's contract can contradict an adapter's insides, but the adapter is a nested context with its own
  spec (0123): the core cannot see it, so the break shows up in another repository, later. A contract change
  becomes something to propose to the adapters (a request), not a local edit.
- adding a slow step to a shared unit can contradict a bound declared by a caller in another capability, owned by
  another item. The item that adds the line is blocked for a line it does not own. Who adjusts is not obvious.

### 4. Numbers in lines are often tunables, and lines are never edited

Report #6's numbers include an upstream timeout of 10 seconds and a 60-second wait. Many such numbers are
configuration a deployment changes. A requirement is never edited in place: each retuning is a new id, a retired id
and a batch. The honest form is often "a configurable timeout whose default is 10 seconds", which needs default
values and a named duration, and a named duration the logic cannot check unless the line also gives its bounds. If
writers put every tunable in a line, specs churn; if they do not, the check sees less.

### 5. Readings multiply, and "within" is already taken

"within the last 7 days" (moment-compare) exists. "answers within 10 seconds" is a different meaning on the same
word; a span can also attach to the trigger, the condition or the response. Each new construct adds readings that
grammar 4 must keep to one; existing lines in the plugin's users' specs could gain a second reading on upgrade and be
refused. Each construct also needs a fixed interval meaning that writers will misread: "waits 60 seconds" (at least,
or exactly?), "within 10 seconds" (at most; inclusive?), "fresh for 15 minutes" (both bounds). The line reads right
to the person and checks as something slightly different.

### 6. Time changes what the language's "when" means

A response today happens at the next step (R9); limit #16 defers "eventually". A duration brings elapsed time into
an untimed model: an unstated response duration must mean something (0 to unbounded is the only sound default), and
"answers within 10 seconds" is a bounded liveness promise in a language that cannot say unbounded liveness. Mixed
timed and untimed lines on one trigger will look comparable and are not.

### 7. Consistency is not achievability

The check proves that the stated bounds do not contradict each other. It cannot know that the network, a provider
(0187) or the machine can meet them. A provider's timing is an assumption, evidence only when run (0120). A green
check on timing reads as more than it is.

### 8. The check is only as good as the structure it sees

Timing beyond a pair needs a graph of steps and part-of: which step runs which unit. Most capabilities have no such
graph; their durations are checked pairwise only. Getting the full check means modelling processes that today live
in Implementation sections, and keeping part-of right as they change. A missing edge silently drops a contradiction.

### 9. Scenarios need a clock in every adapter

A duration reaches the scenario only if a binding can set the clock. Every adapter and the code behind it must take
time as a dependency (no real sleeps, no wall clock), so durations impose an architecture on users like the reporter.
Boundaries need a meaning (at exactly 10 s, before or after?) and generated cases at each side, multiplied by
condition cases. An upper bound as a guarantee ("answers within 10 s") is a performance claim no scenario proves; the
scenario can only check behaviour at the limit with a faked clock.

### 10. Cost lands in readiness

Directive-11 asks for less time outside agent work. The timing check adds a second solver run with a theory
propagator, a summary cache and its invalidation, and a cap with a refusal for a process with too many condition
combinations. Each is small at realistic sizes, but readiness gets a new failure class (a cache invalidated wrongly
lets a contradiction through, or blocks a fixed one) and a new dependency to install, probe and keep in step with
clingo.

### 11. Scope and timing of the release

The person wanted i1299 in a release to show users are answered (quote-243). With quote-244, a duration form cannot
ship without its check, so the duration forms become an epic: grammar forms, part-of, the timing check, the
explanation, scenario clocks. The report's answer is slower, or ships default values first.

### 12. Half-done time widens

Four time constructs already parse without logic or scenarios. Adding durations with full checking while those stay
untranslated leaves the language with two tiers of time, and a writer cannot tell which time words are checked.

## What would keep each in bounds

| Downside | Mitigation |
|---|---|
| 1 many lines | Name the core's lines, the route and the condition case; cap core minimisation by time |
| 2 false positives | Claim only what is exact: per-case summaries when attributes are shared, no summary that drops a shared one |
| 3 far-away breaks | A contract change is a request to its adapters; the blocked item names the owning line and its item |
| 4 tunables | Default values with named durations first; a line gives bounds only when they are the requirement |
| 5 readings | Run every user-corpus and own line through the new grammar before release; one meaning per construct, written in constructs.md |
| 6 "when" | Unstated duration means 0 to unbounded, said in language.md |
| 7 achievability | The finding wording says "the bounds contradict", never "the timing holds" |
| 8 structure | Timing beyond a pair only where part-of and the graph exist; say so in the check's output |
| 9 clock | A clock port in the adapter contract; boundaries inclusive at the stated limit, one case each side |
| 10 readiness | Run the timing program only when a line has a duration; cache summaries by their unit's lines |
| 11 release | Default values ship first; durations as an epic |
| 12 two tiers | Translate done, done-since, moment-compare and within in the same epic |

## The ones that matter most

2 (false positives in a blocking check), 3 (contradictions far from their cause), 4 (tunables in never-edited lines)
and 9 (a clock in every adapter) change how people write and build, not just how the checker runs. 1 is real work but
shown feasible. 10 and the dependency are small.
