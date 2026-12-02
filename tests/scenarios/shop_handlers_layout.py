"""Handlers of features/shop.feature's location of a context folder (shop r14-r16, b1021), beside shop_handlers.py,
each a `work_queue_world.local` tried before its, taking only a step of a scenario whose When locates a context folder
(`ours`). The Givens are kept: the spec folders, the layout files and the spec folder each has (the latest, as a layout
file has one), whether one is out of the layout file form, and the context folders and the layout file each holds
(none, when a Given says so). At the When each context folder is made in the scenario's repository, its layout file
written as `context.toml` (`spec = "<spec folder>"`, or, out of its form, the byte 0xff, not UTF-8), and `work
context paths --context-folder <folder> --json` is run from the repository. The Thens read its envelope: the spec
folder returned, every folder of the default layout returned, the refusal and what its one error names."""
import json
import sys

W = sys.modules["shop_work_queue_world"]
DEFAULT = {"spec": "spec", "features": "features", "tests": "tests", "code": ["scripts"], "shop": ".shop"}


def ours(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or not found.feature.filename.endswith("shop.feature"):
        return False
    return any(s.type == "when" and s.name.startswith("the person locates ") for s in found.steps)


def world(step):
    return step.context.setdefault("layout", {"has": {}, "holds": {}, "unformed": set()})


def given_instance(step):
    """`a spec folder s1`, `a layout file l1`, `a context folder c1`."""
    if not ours(step) or step.kind not in ("spec folder", "layout file", "context folder"):
        return False
    if step.kind == "context folder":
        world(step)["holds"].setdefault(step.names[0], None)


def given_does(step):
    """`the layout file l1 has the spec folder s1`, `the context folder c1 holds the layout file l1`, `the context
    folder c1 holds no layout file`."""
    if not ours(step) or step.term not in ("has", "holds"):
        return False
    w = world(step)
    if step.term == "has":
        w["has"][step.names[0]] = step.names[1]
    else:
        w["holds"][step.names[0]] = step.names[1] if len(step.names) > 1 else None


def given_not(step):
    """`the layout file l1 does not conform to the layout file form`."""
    if not ours(step) or step.term != "conform":
        return False
    world(step)["unformed"].add(step.names[0])


def folder(step, name):
    return (step.repo / name).resolve()


def runs(step):
    if not ours(step) or step.term != "`work context paths`":
        return False
    w = world(step)
    for name, held in w["holds"].items():
        folder(step, name).mkdir(parents=True, exist_ok=True)
        if held is None:
            continue
        path = folder(step, name) / "context.toml"
        if held in w["unformed"]:
            path.write_bytes(b"\xff")
        else:
            path.write_text('spec = "%s"\n' % w["has"].get(held, "spec"))
    W.init(step.repo)
    step.context["located"] = step.names[0]
    step.context["result"] = step.run("work", "context", "paths", "--context-folder", step.names[0], "--json")


def envelope(step):
    done = step.context["result"]
    assert done.stdout.strip().startswith("{"), done.stdout + done.stderr
    return json.loads(done.stdout)


def returned(step):
    """`returns the spec folder s2` (the spec folder of the layout file, in the context folder), `returns the default
    layout` (every folder of the default layout, each in the context folder)."""
    if not ours(step) or "result" not in step.context:
        return False
    found, at = envelope(step), folder(step, step.context["located"])
    assert found["outcome"] == "returned", step.context["result"].stdout + step.context["result"].stderr
    if step.names:
        assert found["content"]["spec"] == str(at / step.names[-1]), found
        return None
    want = {key: [str(at / p) for p in rel] if key == "code" else str(at / rel) for key, rel in DEFAULT.items()}
    assert {key: found["content"][key] for key in DEFAULT} == want, found


def refuses(step):
    """`refuses this request` (the envelope's refused outcome), `names the layout file l1` (its one error, the layout
    file the context folder holds)."""
    if not ours(step) or step.term not in ("refuse", "name"):
        return False
    found = envelope(step)
    assert found["outcome"] == "refused", found
    if step.term == "name":
        held = next(c for c, f in world(step)["holds"].items() if f == step.names[-1])
        want = "layout file:%s" % (folder(step, held) / "context.toml")
        assert [e["names"] for e in found["errors"]] == [[want]], found


W.local("GivenK")(given_instance)
W.local("GivenDoes")(given_does)
W.local("GivenDoesNot")(given_not)
W.local("WhenRuns")(runs)
W.local("ThenPrints")(returned)
W.local("ThenDoes")(refuses)
