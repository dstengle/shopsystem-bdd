"""Handlers of a layout file that moves a folder (b1043: decisions r28, items r77, directives r9, quotes r6, batches
r223), each a `work_queue_world.local` taking only a step of a scenario whose Givens have a context folder hold a
layout file, in one of those features (`ours`). The Givens are kept: the folder each layout file has (a spec folder or
a shop directory, named by the folder's name in the context folder) and the layout file the context folder holds, the
scenario's repository. Once the world has made the repository and committed it, just before the command runs
(backlog_world's `before_run`), the default folder of that kind is moved to the folder the layout file has, the layout
file `context.toml` written naming it, and the move committed; `work decision`, run by no such world, is run here
after the same move. The Thens read the layout file, the one file of the kind the run kept in the context's layout
(plumbing/layout's, read from its layout file) and the folder it is in."""
import sys

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
FEATURES = ("decisions", "items", "directives", "quotes", "batches")
ENTRIES = {"spec folder": "spec", "shop directory": "shop"}
KEPT = {"item": "backlog", "directive": "directives", "quote": "quotes", "batch plan": "batches",
        "design-decision": "decisions"}


def ours(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or found.feature.filename.rsplit("/", 1)[-1].removesuffix(".feature") not in FEATURES:
        return False
    return any(s.type == "given" and s.name.startswith("the context folder ") and " holds the layout file " in s.name
               for s in found.steps)


def world(step):
    return step.context.setdefault("moved", {"has": {}, "kinds": {}, "kept": {}})


def given_instance(step):
    """`a spec folder s1`, `a shop directory s1`, `a layout file l1`, `a context folder c1`."""
    if not ours(step) or step.kind not in ("spec folder", "shop directory", "layout file", "context folder"):
        return False
    world(step)["kinds"][step.names[0]] = step.kind


def given_does(step):
    """`the layout file l1 has the shop directory s1` (or the spec folder s1), `the context folder c1 holds the layout
    file l1`: the move made just before the command runs."""
    if not ours(step) or step.term not in ("has", "holds") or len(step.names) != 2:
        return False
    w = world(step)
    if step.term == "has":
        w["has"][step.names[0]] = step.names[1]
        return None
    w["file"] = step.names[1]
    step.context.setdefault("before_run", []).append(moved)


def moved(step):
    """The default folder of the kind the layout file has moved to the folder it names, the layout file written."""
    w = world(step)
    folder = w["has"][w["file"]]
    entry = ENTRIES[w["kinds"][folder]]
    default = getattr(layout.default(step.repo), entry)
    if default.is_dir():
        W.git(step.repo, "mv", layout.default(step.repo).relative(default), folder)
    (step.repo / layout.FILE).write_text('%s = "%s"\n' % (entry, folder))
    step.context["head"] = W.init(step.repo)


def when_enters(step):
    """`the person enters the design-decision d1`: `work decision` with its summary, text and tier, after the move."""
    if not ours(step) or step.term != "`work decision`":
        return False
    sys.modules["shop_design_model_check_handlers"].base(step.repo, step.context)
    W.init(step.repo)
    moved(step)
    step.context["result"] = step.run("work", "decision", "Decided once", "--summary", "One sentence.",
                                      "--decision", "So it is.", "--tier", "judgement")


def then_has(step):
    """`the layout file l1 has the shop directory s2`: the layout file names the folder the Given gave it."""
    if not ours(step) or step.term != "has" or step.subject is None or "layout file" not in step.subject:
        return False
    w = world(step)
    folder = w["has"][step.names[0]]
    import tomllib
    entries = tomllib.loads((step.repo / layout.FILE).read_text())
    assert entries == {ENTRIES[w["kinds"][folder]]: folder}, entries
    w["has"][step.names[-1]] = folder


def then_keeps(step):
    """`the backlog service keeps the item i2` (re-keyed `work` writes the item i2): the run kept one new file of the
    kind, in the folder of that kind of the context's layout read from its layout file."""
    if not ours(step) or step.term not in ("keep", "write") or kept_kind(step) not in KEPT:
        return False
    kept(step)


def kept(step):
    """The one file the run kept of the kind of the step's last noun phrase, bound to its name once."""
    name = step.names[-1]
    if name not in world(step)["kept"]:
        done = step.context["result"]
        assert done.returncode == 0 and '"refused"' not in done.stdout, done.stdout + done.stderr
        at = getattr(layout.located(step.repo), KEPT[kept_kind(step)])
        changed = W.runs(step)[-1]["changed"]
        new = [rel for rel in changed if (step.repo / rel).is_file() and is_kept(at, step.repo / rel)]
        assert len(new) == 1, (step.text, changed)
        world(step)["kept"][name] = step.repo / new[0]
    return world(step)["kept"][name]


def kept_kind(step):
    """The kind of what a keep names: `the item i2`'s item."""
    np = step.nps[-1] if step.nps else ""
    return np.removeprefix("the ").rsplit(" ", 1)[0]


def is_kept(at, path):
    """A file of the folder `at` (a batch plan, of a folder of it), not its index."""
    return path.name != "index.md" and at in path.parents and (path.parent == at or path.name == "plan.md")


def then_holds(step):
    """`the shop directory s2 holds the item i2`: the file the run kept is in the folder the layout file names."""
    if not ours(step) or step.term != "holds" or kept_kind(step) not in KEPT or len(step.names) != 2:
        return False
    path = kept(step)
    assert (step.repo / world(step)["has"][step.names[0]]) in path.parents, (step.text, str(path))


W.local("GivenK")(given_instance)
W.local("GivenDoes")(given_does)
W.local("WhenRuns")(when_enters)
W.local("ThenDoes")(then_has)
W.local("ThenDoes")(then_keeps)
W.local("ThenDoes")(then_holds)
