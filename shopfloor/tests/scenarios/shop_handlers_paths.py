"""Handlers of features/shop.feature's paths of a context folder's shop directory (shop r33, i1658), beside
shop_handlers_layout.py, each a `work_queue_world.local` tried before its, taking only a step of a scenario whose When
locates a context folder and that has a shop directory (`ours`). The Givens are kept: the shop directory, the settings
file and the scratch folder it holds, the plugin version file and the context folder of this repository. At the When
the context folder is made in the scenario's repository holding an index file, its shop directory holding the
settings file, the scratch folder and the plugin version file, and `work context paths --context-folder <folder>
--json` is run from the repository. The Thens read its envelope: this backlog, the settings file, the plugin version
file and the scratch folder returned, each the context folder's own (plumbing/layout's)."""
import json
import sys

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
KINDS = ("shop directory", "settings file", "scratch folder", "plugin version file", "context folder")
ENTRIES = {"backlog": "backlog", "settings file": "delivery", "plugin version file": "plugin-version",
           "scratch folder": "scratch"}


def ours(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or not found.feature.filename.endswith("shop.feature"):
        return False
    return (any(s.type == "when" and s.name.startswith("the person locates ") for s in found.steps)
            and any("shop directory" in s.name for s in found.steps))


def world(step):
    return step.context.setdefault("paths", {})


def given_instance(step):
    """`a shop directory s1`, `a settings file s2`, `a scratch folder s3`, `a plugin version file p1`, `a context
    folder c1`."""
    if not ours(step) or step.kind not in KINDS:
        return False
    world(step)[step.kind] = step.names[0]


def given_does(step):
    """`the shop directory s1 holds the settings file s2` (and the scratch folder s3), `this repository has the shop
    directory s1` (the context folder c1, the plugin version file p1): each made at the When."""
    if not ours(step) or step.term not in ("has", "holds"):
        return False


def runs(step):
    if not ours(step) or step.term != "`work context paths`":
        return False
    name = world(step)["context folder"]
    found = layout.located(step.repo / name)
    found.index.parent.mkdir(parents=True)
    found.index.write_text("---\nid: bounded-context/ex.com/prod/%s\n---\n# %s\n" % (name, name))
    found.scratch.mkdir(parents=True)
    found.delivery.write_text("[batch]\n")
    found.plugin_version.write_text("1.0.0\n")
    W.init(step.repo)
    step.context["located"] = found
    step.context["result"] = step.run("work", "context", "paths", "--context-folder", name, "--json")


def returned(step):
    """`returns this backlog`, `returns the settings file s2`, `returns the plugin version file p1`, `returns the
    scratch folder s3`: each the context folder's own."""
    if not ours(step) or "result" not in step.context:
        return False
    done = step.context["result"]
    assert done.stdout.strip().startswith("{"), done.stdout + done.stderr
    found, at = json.loads(done.stdout), step.context["located"]
    assert found["outcome"] == "returned", found
    kind = next(k for k in ENTRIES if k in step.text)
    want = {"backlog": at.backlog, "delivery": at.delivery, "plugin-version": at.plugin_version,
            "scratch": at.scratch}[ENTRIES[kind]]
    assert found["content"].get(ENTRIES[kind]) == str(want.resolve()), found


W.local("GivenK")(given_instance)
W.local("GivenDoes")(given_does)
W.local("WhenRuns")(runs)
W.local("ThenPrints")(returned)
