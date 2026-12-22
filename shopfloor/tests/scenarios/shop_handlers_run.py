"""Handlers of features/shop.feature's run of a plugin tool with a context folder (shop r24, i1450; r34, r35, i1868),
beside shop_handlers.py and shop_handlers_layout.py: its Givens, its completion and its other Thens each a
`work_queue_world.local` tried before theirs, taking only a step of a scenario whose When runs a plugin tool (`ours`);
its When (`WhenRequests shop.run`) and its `locates` the handlers of keys only these scenarios' steps have, so
`features vocab --check` reads them. The Givens are kept: the plugin tool (`work`, its `context paths --json` reporting
the folders of the context folder it works from), the context folders, and the one the plugin tool has, which is given
after its subcommand. At the When each context folder is made in the scenario's repository holding an index file, and
the shop program is run from the repository, the context folder the person runs the plugin tool with given before the
plugin tool's name: `shop --root c1 work context paths --json` (r24), `shop work context paths --json --root c1` (r34),
`shop --root c2 work context paths --json --root c1` (r35). A context folder a Then names first stands for the one the
plugin tool has (`folder_of`). The Thens read the envelope: the spec folder returned is the context folder's own
(`locates the context folder c1`), the request completed (`completes this request`: the returned outcome, exit 0), or
the request refused and each context folder named by its one error."""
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
    return step.context.setdefault("run", {"folders": [], "has": None})


def given_instance(step):
    """`a plugin tool p1`, `a context folder c1`."""
    if not ours(step) or step.kind not in ("plugin tool", "context folder"):
        return False
    if step.kind == "context folder":
        world(step)["folders"].append(step.names[0])


def given_has(step):
    """`the plugin tool p1 has the context folder c1`: given after its subcommand at the When."""
    if not ours(step) or step.term != "has":
        return False
    world(step)["has"] = step.names[-1]


def runs(step):
    """`the person runs the plugin tool p1 with the context folder c1` (`--root c1` before the plugin tool's name), or
    `without a context folder` (none before it); the one the plugin tool has after its subcommand."""
    w = world(step)
    for folder in w["folders"]:
        index = layout.located(step.repo / folder).index
        index.parent.mkdir(parents=True)
        index.write_text("---\nid: bounded-context/ex.com/prod/%s\n---\n# %s\n" % (folder, folder))
    W.init(step.repo)
    before = ["--root", step.names[-1]] if len(step.names) > 1 else []
    after = ["--root", w["has"]] if w["has"] else []
    step.context["result"] = step.run("shop", *before, *TOOL, *after)


def folder_of(step, name):
    """The context folder `name` a Then names: a Given's, else the one the plugin tool has."""
    w = world(step)
    return name if name in w["folders"] else w["has"]


def envelope(step):
    done = step.context["result"]
    assert done.stdout.strip().startswith("{"), done.stdout + done.stderr
    return json.loads(done.stdout)


def located(step):
    """`the shop service locates the context folder c1`: the spec folder returned is the context folder's own."""
    found = envelope(step)
    want = layout.located((step.repo / folder_of(step, step.names[-1])).resolve()).spec
    assert (found["content"] or {}).get("spec") == str(want), found


def then(step):
    """`the shop service refuses this request`, `... names the context folder c2`, and `the plugin tool p1 has the
    context folder c3`, which says whose context folder c3 is."""
    if not ours(step) or "result" not in step.context:
        return False
    if step.term == "refuse":
        assert envelope(step)["outcome"] == "refused", step.context["result"].stdout
    elif step.term == "name":
        folder, found = folder_of(step, step.names[-1]), envelope(step)
        assert ["context folder:%s" % folder in e["names"] for e in found["errors"]] == [True], found
        assert folder in step.context["result"].stderr.split(), step.context["result"].stderr
    elif step.term in ("has", "have"):
        assert folder_of(step, step.names[-1]) == world(step)["has"]
    else:
        return False


def completed(step):
    """`the shop service completes this request`: the returned outcome, exit 0."""
    if not ours(step) or "result" not in step.context:
        return False
    found, done = envelope(step), step.context["result"]
    assert found["outcome"] == "returned" and done.returncode == 0, done.stdout + done.stderr


W.local("GivenK")(given_instance)
W.local("GivenDoes")(given_has)
W.local("ThenDoes")(then)
W.local("ThenCompletes")(completed)
W.local("ThenExitsOk")(completed)
S.handler("WhenRequests", "shop.run")(runs)      # keys of these scenarios alone, which `features vocab --check` reads
S.handler("ThenDoes", "locate")(located)
