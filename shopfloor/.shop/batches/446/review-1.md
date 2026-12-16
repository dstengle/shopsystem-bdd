---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-446/review-1
kind: review
batch: batch-446
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/479
head: c2e440188ab0a101742ad015f75979ddc81dd889
range: f7d58b8e7b3b72eb1ffbef3899fd441d6ec424d6..c2e440188ab0a101742ad015f75979ddc81dd889
result: fix-now
---

# batch-446 review 1

## Verdict

The batch builds all three items. i1666 adds the r221 scenario on g218's world. i1667 makes v10c pass an about of an old-system initiative, for a record and for an observation. i1665 lets `--recodify` take a capability with no language, sends a `@0.29` id into the scaffold group that restates it (filled in place when laid), and changes v_p0's hint. The runs pass at Head, `features generate --check` included. The size is under the limit. One finding to fix: what `work line --retires <cap>#r<n>@0.29` prints is wrong.

## Findings

### f1 Minor fix now: `work line --retires <cap>#r<n>@0.29` prints a retirement that did not happen
- item: i1665
- where: plugin/scripts/backlog_lines.py:139
The new branch of `retire` puts the line into the scaffold group and retires nothing. Its docstring and the changelog entry both say so, and the test asserts that no `retired:` is written. But the CLI caller, `cmd_line` in `plugin/scripts/backlog_cli.py`, is not in the change. It still prints the following and then runs `_enforcing(args)` on the `@0.29` id:

```
print(backlog_lines.added(item, ident, args.text, args.retires))
```

`added` writes a second line when `retires` is given, `<label>: <cap>#r<n> retires <cap>#r<n>@0.29`. So the person is told that the new line retires the 0.29 id. That is false: drafting#r148 keeps the requirement in the group that restates the id, and the 0.29 id is no live requirement, so nothing goes under `retired:`. The output therefore says something no line asks for and that contradicts r148's state.

I read `backlog_cli.py` lines 226-233 to check this. The r148 scenario's Then (`readiness_handlers_thens_restating.py`) checks only that `<cap>#r<n>` is in stdout, so it does not catch the extra line.

Fix: have `retire` tell its caller that the id was restated, not retired, for example by returning a flag or `None` for the retired id. Then `cmd_line` should print `added(item, ident, args.text)` without the `retires` line and skip `_enforcing`. Add a check in the scenario or in `test_backlog_restating.py` that the output has no ` retires ` line.

### f2 Minor observation: `--group` and `--in-group` are ignored silently on a restated 0.29 id
- item: i1665
- where: plugin/scripts/backlog_lines.py:131
When `restated` is found, the branch passes `in_group=group.id` to `add_line_to`. The caller's `group` and `in_group` are dropped without a refusal. Reproduction: `shop work line i1 --retires work-queue#r1@0.29 --in-group g9 "<line>"` on a recodified capability with a scaffold group that restates r1. The line goes into the scaffold group and g9 is not mentioned. No line names this case.

### f3 Minor observation: renumbering may give an item's group the id of a scaffold group with no requirement
- item: i1665
- where: plugin/scripts/backlog_renumber.py:46
`used` now leaves out every empty group of the capability (`backlog_restating.filling`). `_fresh` picks `max(seen) + 1`, and `seen` does not hold such a group's id unless the item has that id itself. Suppose the empty scaffold group has the highest group id and an ordinary group of the item collides below it. The group can then be renumbered onto the scaffold group's id. When laid, `fill` would write the group's lines into the scaffold group, and the group's own title would be lost.

I read `_fresh` and `next_ids` to check this. `next_ids` counts empty groups, so an item drafted after the upgrade gets ids above the scaffold, and today's flow does not reach this case. Keeping the scaffold group's id in `seen` while leaving it out of `used` would close it.
