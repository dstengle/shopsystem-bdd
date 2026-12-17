"""A submit whose merged specification has a group with no scenario (reviews r35, i1702): "the workspace w1 holds the
capability c1", "the capability c1 has the requirement group r1" and "the requirement group r1 violates `v_s3`" are a
commit on the first item's branch that adds the capability `ledger` (`CAPABILITY`), a service capability of one group
whose one line is a line of "always" no step words, and no feature, so the batch's workspace, every branch merged,
holds a group spec check fails as v_s3. The Thens: `work batch review` refused, naming the group `ledger#g1` and
`v_s3`."""
import sys

from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
NAME = "ledger"
GROUP = "%s#g1" % NAME
CAPABILITY = ("---\nid: capability/ex.com/prod/ctx/%s\nkind: capability\ntitle: Ledger\nnarrator: the person\n"
              "group: service\nlanguage: codified-2\nretired: []\n---\n\n# Ledger\n\n## Behaviour\n\n"
              "### [g1] An initiative fulfils a request\n- [r1] An initiative always fulfils a request.\n" % NAME)


def _world(step):
    return step.context.get("scenarioless")


@four("GivenDoes", "holds", *BOTH)
def holds_capability(step):
    """The workspace holds the capability: a commit of the first item's branch adds it."""
    (k1, _), (k2, capability) = parts(step)
    if (k1, k2) != ("worktree", "capability"):
        return False
    step.context["scenarioless"] = {"capability": capability}


@four("GivenDoes", "has", *BOTH)
def has_group(step):
    """The capability has the requirement group: its one group, `ledger#g1`."""
    (k1, _), (k2, group) = parts(step)
    if (k1, k2) != ("capability", "requirement group") or _world(step) is None:
        return False
    _world(step)["group"] = group


@four("GivenDoes", "violate", *BOTH)
def violates(step):
    """The requirement group violates `v_s3`: its line one no step words, and no feature of the capability."""
    if _world(step) is None or parts(step)[0][0] != "requirement group" or step.nps != ["`v_s3`"]:
        return False


def add_capability(step, name):
    """The capability committed on the first in-batch item's branch of the batch `name`, citing the item."""
    if _world(step) is None:
        return
    item = next(i for i, f in step.context["given"]["item"].items() if f["batch"] == name)
    branch = "%s-%s" % (T.batch_name(step, name), B.ident(item))
    top = T.outside(step) / ("tree-%s-ledger" % branch)
    T.git(step, "worktree", "add", "-q", str(top), branch)
    tree = top / W.prefix(step.repo)
    path = layout.located(tree).capability(NAME)
    path.write_text(CAPABILITY)
    T.git(step, "add", "-A", cwd=tree)
    T.git(step, "commit", "-q", "-m", "add the ledger\n\nItem: %s" % B.ident(item), cwd=tree)
    T.git(step, "worktree", "remove", "--force", str(top))


T.AFTER_BATCH.append(add_capability)


@four("ThenDoes", "name", *BOTH)
def names(step):
    """The refusal names the group `ledger#g1` and `v_s3`."""
    k, name = parts(step)[1]
    if _world(step) is None or (k, name) not in (("requirement group", _world(step).get("group")), ("`v_s3`", None)):
        return False
    done = step.context["result"]
    said = GROUP if name else "v_s3"
    assert done.returncode == 1 and said in done.stderr, (step.text, said, done.stdout, done.stderr)
