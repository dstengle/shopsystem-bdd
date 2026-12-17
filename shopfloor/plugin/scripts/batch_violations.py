"""`work batch review`'s check of the merged specification against every rule (reviews r36, i1704): the workspace's
specification, every branch of the batch merged, solved with model.lp as `spec check` solves it, and the submit refused
while it violates any rule, naming each rule and what violates it, before the tests run, so a merged batch never leaves
the context's spec check failing (a group with no scenario, v_s3, is batch_scenarioless's, checked first without a
solve)."""
import spec_apply_check
from plumbing.shop_files import Refused

SHOWN = 3       # the findings named of one rule, the rest counted


def violations(tree):
    """{rule: [its findings as text]} of the specification in the context folder `tree`, by the rules' codes."""
    found, _, _ = spec_apply_check.past(tree)
    by = {}
    for code, args in sorted(found):
        if code.startswith("v"):
            by.setdefault(code, []).append(", ".join(args))
    return by


def check(tree, command, batch):
    """Refused, naming each rule the merged specification in `tree` violates and its findings, when it violates one."""
    by = violations(tree)
    if not by:
        return
    said = "; ".join("%s: %s%s" % (code, " | ".join(rows[:SHOWN]),
                                   " and %d more" % (len(rows) - SHOWN) if len(rows) > SHOWN else "")
                     for code, rows in by.items())
    raise Refused("%s: %s: the merged specification violates %s: %s; run `shop spec check` in the batch's workspace and "
                  "correct it on the task's branch" % (command, batch, ", ".join(by), said),
                  reason=next(iter(by)), names=["rule:%s" % code for code in by])
