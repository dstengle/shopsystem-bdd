"""A submit whose merged specification violates a rule (reviews r36, i1704): "the workspace w1 has the specification
s1" and "the specification s1 violates the rule r1" are a commit on the first item's branch that adds the module
`ledger` (`MODULE`), whose aggregate `ledger` holds `entry`, an element no model declares, so the batch's workspace,
every branch merged, holds a specification spec check fails as v_aggregate_undeclared (`RULE`). The Thens:
`work batch review` refused, naming the rule."""
import sys

import spec_modules

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
NAME = "ledger"
RULE = "v_aggregate_undeclared"
MODULE = ("---\nid: module/ex.com/prod/ctx/%s\nkind: module\nimports: []\n---\n\n# Ledger\n\n## Purpose\n\nThe ledger "
          "of entries.\n\n```model\nobject ledger\n  attributes: name (text)\n\naggregate ledger\n  holds: ledger; "
          "entry\n```\n" % NAME)


def _world(step):
    return step.context.get("violations")


@four("GivenK", "specification", *BOTH)
@four("GivenK", "rule", *BOTH)
def introduced(step):
    """The specification and the rule: what the Givens of them say, built once the batch is made."""


@four("GivenDoes", "has", *BOTH)
def has_specification(step):
    """The workspace has the specification: the batch's workspace, every branch merged."""
    (k1, _), (k2, spec) = parts(step)
    if (k1, k2) != ("worktree", "specification"):
        return False
    step.context["violations"] = {"specification": spec}


@four("GivenDoes", "violate", *BOTH)
def violates(step):
    """The specification violates the rule: the module `ledger`, its aggregate holding an undeclared element."""
    (k1, _), (k2, rule) = parts(step)
    if _world(step) is None or (k1, k2) != ("specification", "rule"):
        return False
    _world(step)["rule"] = rule


def add_module(step, name):
    """The module committed on the first in-batch item's branch of the batch `name`, citing the item."""
    if _world(step) is None:
        return
    item = next(i for i, f in step.context["given"]["item"].items() if f["batch"] == name)
    branch = "%s-%s" % (T.batch_name(step, name), B.ident(item))
    top = T.outside(step) / ("tree-%s-ledger" % branch)
    T.git(step, "worktree", "add", "-q", str(top), branch)
    tree = top / W.prefix(step.repo)
    path = spec_modules.path(tree, NAME)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(MODULE)
    T.git(step, "add", "-A", cwd=tree)
    T.git(step, "commit", "-q", "-m", "add the ledger\n\nItem: %s" % B.ident(item), cwd=tree)
    T.git(step, "worktree", "remove", "--force", str(top))


T.AFTER_BATCH.append(add_module)


@four("ThenDoes", "name", *BOTH)
def names(step):
    """The refusal names the rule the merged specification violates."""
    k, name = parts(step)[1]
    if _world(step) is None or (k, name) != ("rule", _world(step).get("rule")):
        return False
    done = step.context["result"]
    assert done.returncode == 1 and RULE in done.stderr, (step.text, done.stdout, done.stderr)
