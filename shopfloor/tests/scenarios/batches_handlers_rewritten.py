"""The features a workspace's own generator writes again at a finish and at a submit (batches r530-r533, b893), each
handler taking only a step of one of those scenarios (`mine`), first in its key's chain, over batches_world's batch.

Once the batch is made, each of its task branches is given a commit of a stand-in generator (`scripts/features` and
`scripts/features_generate.py`), which the base does not hold: it notes the workspace it ran on and writes each feature
the workspace holds as it is there, or, where it `rewrites` one, with the line `MARK` at its end. The Whens
(batches_handlers_parked's and batches_handlers_more's) run `work batch done` and `work batch review`; the Thens read
the commits each made. A scenario where nothing is rewritten also asserts that the generator was run on the workspace."""
import sys
from pathlib import Path

from plumbing import layout, plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
GROUPS = {"r530", "r531", "r532", "r533"}
MARK = "# written again by the workspace's feature generator"
GENERATOR = '''#!/usr/bin/env python3
"""A stand-in of `features`: `generate` writes each named capability's feature as the workspace holds it, `MARK` last."""
import argparse
import os

parser = argparse.ArgumentParser(prog="features")
parser.add_argument("--dir", default="features")
sub = parser.add_subparsers(dest="command", required=True)
gen = sub.add_parser("generate")
gen.add_argument("--root", default=".")
gen.add_argument("names", nargs="*", metavar="CAPABILITY")
args = parser.parse_args()
with open(%(runs)r, "a") as f:
    f.write(os.path.realpath(args.root) + "\\n")
for name in args.names:
    with open(os.path.join(args.root, "features", name + ".feature")) as f:
        text = f.read().replace(%(mark)r + "\\n", "")
    with open(os.path.join(args.dir, name + ".feature"), "w") as f:
        f.write(text + (%(mark)r + "\\n" if %(rewrites)r else ""))
'''


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain and given only the steps of these scenarios."""
    def mark(fn):
        four(template, term, "batches")(lambda step: fn(step) if mine(step) else False)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def world(step):
    return step.context.setdefault("rewritten", {"rewrites": False, "before": {}})


def _feature(step):
    """The feature the items' lines are in, as a path of the repository."""
    lay = layout.located(step.repo)
    return lay.relative(lay.feature("work-queue"))


def _runs(step):
    path = T.outside(step) / "generator-runs"
    return [Path(line).name for line in path.read_text().splitlines()] if path.is_file() else []


@first("GivenK", "feature generator")
@first("GivenK", "feature")
def introduced(step):
    """A feature generator, or a feature: `features/work-queue.feature`."""


@first("GivenDoes", "has")
def has(step):
    """`the workspace w1 has the feature generator f1`: the stand-in; `the batch b1 has the kept change k1`: the change
    that keeps an in-batch item of its own applied, which touches the feature."""
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) == ("worktree", "feature generator"):
        world(step)["generator"] = n2
        return None
    if (k1, k2) == ("batch", "commit"):
        item = "i%d" % (50 + int(n2[1:]))
        B.write_item(step, item, title="an item of %s" % n2, status="in-batch")
        T.given(step, "commit", n2)["item"] = item
        return None
    return None if (k1, k2) == ("batch", "worktree") else False


@first("GivenDoes", "touch")
def touches(step):
    """`the kept change k1 touches the feature f2`: asserted of the batch once it is made (`generator`)."""
    if [k for k, _ in parts(step)] != ["commit", "feature"]:
        return False
    world(step).setdefault("touching", []).append(parts(step)[0][1])


@first("GivenDoes", "holds")
def holds(step):
    """`the workspace w1 holds the feature f2`: the item's capability's feature, which its apply writes."""
    if [k for k, _ in parts(step)] != ["worktree", "feature"]:
        return False


@first("GivenDoes", "rewrite")
@first("GivenDoesNot", "rewrite")
def rewrites(step):
    """`the feature generator f1 rewrites the feature f2`, or `rewrites no feature`."""
    world(step)["rewrites"] = " rewrites no " not in step.text


def generator(step, name):
    """T.AFTER_BATCH: the stand-in generator committed on each task branch, and each branch's head then."""
    if not mine(step):
        return
    batch, found = T.batch_name(step, name), world(step)
    text = GENERATOR % {"runs": str(T.outside(step) / "generator-runs"), "mark": MARK, "rewrites": found["rewrites"]}
    for branch in T.git(step, "branch", "--list", "%s-*" % batch, "--format=%(refname:short)").split():
        tree = T.outside(step) / ("generator-%s" % branch)
        T.git(step, "worktree", "add", "-q", str(tree), branch)
        code = layout.located(tree).code[0]
        code.mkdir(exist_ok=True)
        (code / "features_generate.py").write_text('"""A stand-in of the feature generator."""\n')
        (code / plugin_home.script("features").name).write_text(text)
        T.git(step, "add", "-A", cwd=tree)
        T.git(step, "commit", "-q", "-m", "a feature generator\n\nItem: %s" % branch.rsplit("-", 1)[1], cwd=tree)
        T.git(step, "worktree", "remove", "--force", str(tree))
        found["before"][branch] = T.git(step, "rev-parse", branch).strip()
    for commit in found.get("touching", ()):
        branch = "%s-%s" % (batch, B.ident(step.context["given"]["commit"][commit]["item"]))
        touched = T.git(step, "log", "--format=", "--name-only", "%s..%s" % (batch, branch)).splitlines()
        assert _feature(step) in touched, (commit, branch, touched)


T.AFTER_BATCH.append(generator)


def _done(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)


def _text(step, commit):
    return T.git(step, "show", "%s:%s" % (commit, _feature(step)))


def _writing(step, since, branch):
    """The commits of the branch's first-parent line after `since` that write the feature as the generator does, each
    touching features alone."""
    out = []
    for sha in T.git(step, "rev-list", "--first-parent", "%s..%s" % (since, branch)).split():
        if MARK in _text(step, sha) and MARK not in _text(step, sha + "^"):
            touched = T.git(step, "diff", "--name-only", sha + "^", sha).split()
            assert _feature(step) in touched and all(p.endswith(".feature") for p in touched), (step.text, touched)
            out.append(sha)
    return out


def keeps(step):
    """`the batches service keeps the kept change k1` (a finish): one commit after the task's own on its branch; `keeps
    one kept change of the batch b1 that touches the feature f2` (a submit): one on the batch's branch."""
    _done(step)
    if " one " in step.text:
        batch = T.batch_name(step, "b1")
        wrote = _writing(step, T.plan_field(step, "b1", "forked_from"), batch)
        assert len(wrote) == 1 and MARK in _text(step, batch), (step.text, wrote, _text(step, batch)[-300:])
        return
    (branch, before), = world(step)["before"].items()
    wrote = _writing(step, before, branch)
    assert len(wrote) == 1 and T.git(step, "rev-parse", branch).split() == wrote, (step.text, wrote)
    world(step)["kept"] = (branch, wrote[0])


for _verb in sys.modules["vocab"].vocab4.requested.KEEPS:     # each tried in turn: none left to a looser handler
    first("ThenDoes", _verb)(keeps)


@first("ThenDoes", "has")
def then_has(step):
    """`the batch b1 has the kept change k1`: on its task's branch, citing the task's item."""
    if [k for k, _ in parts(step)] != ["batch", "commit"]:
        return False
    branch, kept = world(step)["kept"]
    cited = T.git(step, "show", "-s", "--format=%(trailers:key=Item,valueonly)", kept).split()
    assert branch.startswith(T.batch_name(step, "b1") + "-") and cited == [branch.rsplit("-", 1)[1]], (step.text, cited)


@first("ThenDoes", "touch")
def then_touches(step):
    """`the kept change k1 touches the feature f2`: the feature as the workspace's generator writes it."""
    assert _text(step, world(step)["kept"][1]).endswith(MARK + "\n"), step.text


@first("ThenDoesNot", "change")
def changes_not(step):
    """`the batches service does not change the feature f2`: the generator run on the workspace, and the feature there as
    the task's branch held it: no commit after the task's own at a finish."""
    if parts(step)[-1][0] != "feature":
        return False
    _done(step)
    (branch, before), = world(step)["before"].items()
    batch, runs = T.batch_name(step, "b1"), _runs(step)
    if T.plan_field(step, "b1", "status") == "in-review":
        assert batch in runs, (step.text, "the merged generator was not run", runs)
        assert _text(step, batch) == _text(step, before), step.text
    else:
        assert "%s-t1" % batch in runs, (step.text, "the workspace's generator was not run", runs)
        assert T.git(step, "rev-parse", branch).strip() == before, step.text
