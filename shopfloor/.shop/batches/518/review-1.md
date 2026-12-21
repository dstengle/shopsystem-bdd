---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-518/review-1
kind: review
batch: batch-518
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/562
head: 19b260cf59f19b71668013c7c3f96af54e103625
range: 0466a6a77339a41f419ac285ba3232feae43242d..19b260cf59f19b71668013c7c3f96af54e103625
result: clean
---

# batch-518 review 1

## Verdict

The batch builds the three requirement lines of i1769: `spec check`, `work ready` and `work batch start` each refuse a codified-2 capability with a group heading, naming it and `shop migrate upgrade`. The five group rules and the three retired drafting lines are gone, and the tests removed are those of what was retired. No run fails, and I found nothing the change goes against in the judgement decisions. There is nothing to fix before the merge; five observations follow.

## Findings

### f1 Minor observation: the change is over the size limit
- item: i1769
- where: -
The brief's Size section gives 195 files, +1128 -1442, against a limit of 1000 changed lines. The batch has one item, so i1769 makes all of it. Most of it is test fixtures and scenario handlers rewritten from groups to requirements with their own title, and the regenerated `rules.md` and `constructs.md`.

### f2 Minor observation: `work accept` titles a requirement `g3` when the outcome named a group id
- item: i1769
- where: shopfloor/plugin/scripts/request_accept.py:60
The risk checked was what now happens to a `--group g<n>` given to `shop work outcome`. Before the change `_write_lines` matched `g[1-9]\d*` and passed it as `in_group`, so an id the item did not hold was refused ("has no group g3"). Now any group text is passed on as the title. `intake_moves._refusals` does not check the form of the group either.

By reading, `shop work outcome q1 1 accepted --into work-queue --group g3` followed by `shop work accept q1` writes a requirement, and so a scenario, titled `g3`, with no refusal. The shipped skill `plugin/skills/taking-in-a-request/SKILL.md`, step 3, still tells a session to give `--group g<n>` for a group of the capability.

Fix: refuse a group id in `work outcome --group` as `work line --in` is refused, and take `--group g<n>` out of the skill.

### f3 Minor observation: an item whose own block holds a group can still be readied
- item: i1769
- where: shopfloor/plugin/scripts/backlog_moves.py:186
The refusal reads only the capabilities at `root`, not the item's own `## Requirements`. The bar then lays the item on a copy and solves it through `readiness_bar._violations`, which does not call `spec_grouped`.

An item with a `#### [g1] <title>` block for a capability new to the context has no form to mix with, so `mixed` says nothing and, by reading, the item passes. Once a batch lays it, the capability is in groups and `spec check` is refused in the batch's worktree.

The reach is small: no item in this repository's backlog holds a group heading, `work line` writes none now, and the upgrade step rewrites items. What remains is an item the upgrade reports as "left in groups", or one written by hand. Hardening: run the same check on the copy after the lay.

### f4 Minor observation: the documented way to recodify a capability left by the 1.0.0 upgrade no longer works
- item: i1769
- where: shopfloor/plugin/scripts/spec_grouped.py:23
`docs/troubleshooting.md` (about line 357) tells the person to recodify such a capability and draft each line with `shop work line <item> --retires notes#r<n>@0.29 "<line>"`. With drafting r148 retired, `backlog_retires.check` refuses that id.

A scaffold group `### [g<n>] r<n>@0.29` with no requirement stays in the file. `found` matches the heading alone, so once the capability is codified-2 every check refuses it, although items r177 and batches r523 speak of a group that has a requirement. The refusal's text does give the way out by hand.

The item leaves docs to i1762, so this is recorded for that item: the troubleshooting paragraph needs replacing with the by-hand rewrite.

### f5 Minor observation: a code-map row still describes the retired r233 world
- item: i1769
- where: shopfloor/tests/scenarios/checking_handlers_ungrouped.py:1
The batch took r233 and its mixed-form world out of this module and updated its docstring. The module's row in `docs/reference/code-map.md` (line 582) still says "r232, r233" and "or its first in a group beside them". The row of `drafting_handlers_titled.py` (line 730) likewise still names r157's world, whose line is retired.

CLAUDE.md makes the code map the reference for placing and reviewing Python files, so both rows should say what the modules now do.
