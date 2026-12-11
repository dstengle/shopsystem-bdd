"""Handlers of features/shop.feature's run of a plugin tool with a context folder (shop r24, i1450), beside
shop_handlers.py and shop_handlers_layout.py: its Givens and its completion each a `work_queue_world.local` tried before
theirs, taking only a step of a scenario whose When runs a plugin tool (`ours`); its When (`WhenRequests shop.run`) and
its `locates` the handlers of keys only this scenario's steps have, so `features vocab --check` reads them. The Givens are kept: the plugin tool (`work`, its `context paths
--json` reporting the folders of the context folder it works from) and the context folder. At the When the context
folder is made in the scenario's repository holding an index file, and the shop program is run from the repository
with `--root <folder>` before the plugin tool's name: `shop --root c1 work context paths --json`. The Thens read the
envelope: the spec folder returned is the context folder's own (`locates the context folder c1`), and the request
completed (`completes this request`: the returned outcome, exit 0)."""
import json
import sys

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
S = sys.modules["vocab"]
TOOL = ("work", "context", "paths", "--json")


def ours(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or not found.feature.filename.endswith("shop.feature"):
        return False
    return any(s.type == "when" and s.name.startswith("the person runs the plugin tool ") for s in found.steps)


def world(step):
    return step.context.setdefault("run", {})


def given_instance(step):
    """`a plugin tool p1`, `a context folder c1`."""
    if not ours(step) or step.kind not in ("plugin tool", "context folder"):
        return False
    world(step)[step.kind] = step.names[0]


def runs(step):
    """`the person runs the plugin tool p1 with the context folder c1`: the shop program run from the repository with
    `--root c1` before the plugin tool's name."""
    folder = step.names[-1]
    index = layout.located(step.repo / folder).index
    index.parent.mkdir(parents=True)
    index.write_text("---\nid: bounded-context/ex.com/prod/%s\n---\n# %s\n" % (folder, folder))
    W.init(step.repo)
    step.context["located"] = (step.repo / folder).resolve()
    step.context["result"] = step.run("shop", "--root", folder, *TOOL)


def envelope(step):
    done = step.context["result"]
    assert done.stdout.strip().startswith("{"), done.stdout + done.stderr
    return json.loads(done.stdout)


def located(step):
    """`the shop service locates the context folder c1`: the spec folder returned is the context folder's own."""
    found = envelope(step)
    assert (found["content"] or {}).get("spec") == str(layout.located(step.context["located"]).spec), found


def completed(step):
    """`the shop service completes this request`: the returned outcome, exit 0."""
    if not ours(step) or "result" not in step.context:
        return False
    found, done = envelope(step), step.context["result"]
    assert found["outcome"] == "returned" and done.returncode == 0, done.stdout + done.stderr


W.local("GivenK")(given_instance)
W.local("ThenCompletes")(completed)
W.local("ThenExitsOk")(completed)
S.handler("WhenRequests", "shop.run")(runs)      # keys of this scenario alone, which `features vocab --check` reads
S.handler("ThenDoes", "locate")(located)
