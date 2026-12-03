"""Handlers of features/shop.feature's inspection of the shop (shop r8-r13, b866, b990), beside shop_handlers.py, whose
world, ids and Givens of what the shop holds they share; each a `work_queue_world.local` tried before its, taking only a step of
a scenario whose When inspects the shop (`ours`). The Givens are kept: the bounded contexts the shop holds (none, when
a Given says so) and their ids, whether the context configuration is out of its form (the byte 0xff,
not UTF-8), the plugin version file this repository has (none, when a Given says so) and whether it holds a version. At the When the repository is written so and committed, every part no Given speaks of as a healthy
shop has it (one bounded context of the context id form kept, `.shop/plugin-version` holding `0.47.0`), so the part a
scenario's Givens fault is the only one, and `work inspect --json` is run. The Thens read its envelope: the outcome, and
what its one error names; and the repository, which the inspection leaves as it was."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = sys.modules["shop_handlers_%s" % hashlib.sha256(str(HERE / "shop_handlers.py").encode()).hexdigest()[:12]]
W = sys.modules["shop_work_queue_world"]
VERSION_FILE = ".shop/plugin-version"
VERSION = "0.47.0"
HEALTHY = "bounded-context/%s/healthy" % S.PRODUCT


def ours(step):
    if not S.mine(step):
        return False
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return any(s.type == "when" and s.name.startswith("the person inspects ") for s in found.steps)


def world(step):
    return step.context.setdefault("inspect", {"file": True, "version": True, "none": False, "form": True})


def given_instance(step):
    """`a plugin version file p1`, `a version v1`; a bounded context and an id are shop_handlers'."""
    if not ours(step) or step.kind not in ("plugin version file", "version"):
        return False


def given_does(step):
    """`this shop holds no bounded context`, `this repository has no plugin version file`, `this repository has the
    plugin version file p1`, `the plugin version file p1 holds no version`, `the plugin version file p1 holds the
    version v1`; `the id i1 conforms to the context id form`, which is how an id stands."""
    if not ours(step):
        return False
    if step.term == "holds" and step.subject == "this shop" and not step.names:
        world(step)["none"] = True
    elif step.term == "has" and step.subject == "this repository":
        world(step)["file"] = bool(step.names)
    elif step.term == "holds" and step.subject.startswith("the plugin version file"):
        world(step)["version"] = len(step.names) > 1
    elif step.term != "conform":
        return False


def given_not(step):
    """`the context configuration does not conform to the context configuration form`; an id's is shop_handlers'."""
    if not ours(step) or step.term != "conform" or step.subject != "the context configuration":
        return False
    world(step)["form"] = False


def runs(step):
    if not ours(step) or step.term != "`work inspect`":
        return False
    w, repo = world(step), step.repo
    (repo / "spec").mkdir(parents=True, exist_ok=True)
    (repo / "spec" / "index.md").write_text(S.INDEX)
    (repo / ".shop").mkdir(exist_ok=True)
    held = [S.id_of(S.world(step), name) for name in S.world(step)["held"]]
    if not w["none"]:
        (repo / S.REL).write_text(S.scripts("shop_contexts").render(held or [HEALTHY]))
    if not w["form"]:
        (repo / S.REL).write_bytes(b"\xff")
    if w["file"]:
        (repo / VERSION_FILE).write_text("%s\n" % (VERSION if w["version"] else "banana"))
    step.context["head"] = W.init(repo)
    step.context["result"] = step.run("work", "inspect", "--json")


def unchanged(step):
    assert S.git(step.repo, "rev-parse", "HEAD").strip() == step.context["head"]
    assert S.git(step.repo, "status", "--porcelain") == ""


def envelope(step):
    done = step.context["result"]
    assert done.stdout.strip().startswith("{"), done.stdout + done.stderr
    return json.loads(done.stdout)


def fails(step):
    if not ours(step):
        return False
    assert envelope(step)["outcome"] == "failed", step.context["result"].stdout
    unchanged(step)


def completes(step):
    if not ours(step):
        return False
    assert envelope(step)["outcome"] == "passed", step.context["result"].stdout
    unchanged(step)


def names(step):
    """`names the context configuration`, `the id i1`, `this repository`, `the plugin version file p1`: the one thing
    the inspection's one error names."""
    if not ours(step) or step.term != "name":
        return False
    what = step.nps[0]
    if what == "the context configuration":
        want = "context configuration:%s" % S.REL
    elif what == "this repository":
        want = "repository:%s" % step.repo.resolve()
    elif what.startswith("the plugin version file"):
        want = "plugin version file:%s" % VERSION_FILE
    else:
        want = "id:%s" % S.id_of(S.world(step), step.names[-1])
    assert [e["names"] for e in envelope(step)["errors"]] == [[want]], step.context["result"].stdout


W.local("GivenK")(given_instance)
W.local("GivenDoes")(given_does)
W.local("GivenDoesNot")(given_not)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(fails)
W.local("ThenExitsOk")(completes)
W.local("ThenDoes")(names)
