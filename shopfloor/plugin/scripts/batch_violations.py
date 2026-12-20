"""The check of a workspace's specification against every rule, solved with model.lp as `spec check` solves it:
`work batch done`'s of the task's workspace (batches r518, i1706, i1709), so a violation the task brings is caught at its
finish (but a requirement with no scenario that another item of the batch holds, r519), and `work batch review`'s of the
batch's, every branch merged (reviews r37, i1704, i1706), before the tests run, so a merged batch
never leaves the context's spec check failing. Each refuses while the specification holds a violation, naming each
rule and the violation detail of each violation, its reason too (a group or requirement with no scenario, v_s3, is
batch_scenarioless's, checked first at review without a solve)."""
import backlog_items
import backlog_section
import batch_scenarioless
import spec_apply_check
from plumbing.shop_files import Refused

SHOWN = 3       # the violation details named of one rule, the rest counted
VIOLATING = "specification violating a rule"     # a task's finish refused for its workspace's violations (r518)


def violations(tree):
    """{rule: [the detail of each of its violations]} of the specification in the context folder `tree`, by the
    rules' codes."""
    found, _, _ = spec_apply_check.past(tree)
    by = {}
    for code, args in sorted(found):
        if code.startswith("v"):
            by.setdefault(code, []).append(", ".join(args))
    return by


def said(by):
    """Each rule's code with the details of its violations, `SHOWN` of them and the rest counted."""
    return "; ".join("%s: %s%s" % (code, " | ".join(rows[:SHOWN]),
                                   " and %d more" % (len(rows) - SHOWN) if len(rows) > SHOWN else "")
                     for code, rows in by.items())


def check(tree, command, batch):
    """Refused, naming each rule the merged specification in `tree` violates and its violation details, when it
    violates one."""
    by = violations(tree)
    if by:
        raise Refused("%s: %s: the merged specification violates %s: %s; run `shop spec check` in the batch's "
                      "workspace and correct it on the task's branch" % (command, batch, ", ".join(by), said(by)),
                      reason=said(by), names=["rule:%s" % code for code in by])


def held(item):
    """The ids v_s3 may name of what the item holds: `<capability>#r<n>` of each of its requirements, which no group of
    the capability may have (i1761), and `<capability>#g<n>` of each of its requirement groups."""
    return {"%s#%s" % (b.capability, i) for b in backlog_section.read(item, "the item %s" % item.name)
            for g in b.groups for i in (g.id, *(r for r, _ in g.requirements))}


def others(root, batch, item):
    """The requirements, and their groups, the other items of the batch hold and `item` does not (r519, r520)."""
    theirs = [held(backlog_items.find(root, t.item)) for t in batch.tasks if t.item != item.name]
    return set().union(*theirs) - held(item)


def finish(tree, branch, prefix, others=()):
    """Refused with the `specification violating a rule` reason, naming each rule the specification of the task's
    workspace `tree` violates and its violation details, when it violates one (r518), so the driver repairs the
    task (r504). A requirement of `others`, other items of the batch, with no scenario is no violation here: a
    merge of that item's branch brought it, and the batch's rebuild writes its scenario (r519, i1758)."""
    by = violations(tree)
    own = [row for row in by.pop(batch_scenarioless.RULE, ()) if row.rsplit("/", 1)[-1] not in others]
    if own:
        by[batch_scenarioless.RULE] = own
    if by:
        raise Refused("%s: %s: the specification of its workspace violates %s: %s; run `shop spec check` in %s and "
                      "correct it on %s" % (prefix, VIOLATING, ", ".join(by), said(by), tree, branch),
                      reason=VIOLATING, names=["rule:%s" % code for code in by])
