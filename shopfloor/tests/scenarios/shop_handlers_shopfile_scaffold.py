"""Handlers of features/shop.feature's context scaffold (shop r29, r30, r32, i1652), beside shop_handlers_shopfile.py,
each a `work_queue_world.local` tried before its (this file sorts after it), taking only a step of a scenario
shop_handlers_shopfile takes (`ours`). `a context purpose c1` is `PURPOSE`, given to `work context keep` as
`--purpose`. The tracked files of the given block (r32) are written into the scenario's repository: the shop file
names the project folder, the project folder's own context configuration the id, and the shop's context
configuration is written holding that id (this shop holds the bounded context); then `work context keep <id> --project
<folder>` runs for it again, then once more with `--purpose` (its index file has no context purpose). The Thens: `work` writes the context scaffold c1 (each of its files tracked at the head,
the head moved), the project folder holds it (each file there, the index file with its title and imports, and the context purpose of the keeping with `--purpose`), and the
index file has the context purpose (its text under the index's `## Purpose`)."""
import sys

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
PURPOSE = "Messages kept between the people of a household."


def shopfile():
    return next(m for name, m in sys.modules.items() if name.startswith("shop_handlers_")
                and getattr(m, "__file__", "").endswith("shop_handlers_shopfile.py"))


def world(step):
    return step.context.setdefault("scaffold", {"tracked": {}})


def given_purpose(step):
    if not shopfile().ours(step) or step.kind != "context purpose":
        return False
    world(step)["purpose"] = PURPOSE


def given_tracked(step):
    """`the tracked file `<path>` holds:` its text, written at the When."""
    if not shopfile().ours(step) or step.kind != "tracked file":
        return False
    world(step)["tracked"][step.names[0].strip("`")] = step.docstring + "\n"


def runs(step):
    """r30: the keeping with a context purpose; r32: the keeping again of the context the tracked files found."""
    if not shopfile().ours(step) or step.term != "`work context keep`":
        return False
    w = world(step)
    if w["tracked"]:
        return again(step, w["tracked"])
    if "purpose" not in w:
        return False
    F, H = shopfile(), shopfile().handlers()
    context, ident, project = step.names[:3]
    index = layout.default(step.repo).index
    index.parent.mkdir(parents=True, exist_ok=True)
    index.write_text(H.INDEX)
    step.context["head"] = W.init(step.repo)
    H.world(step)["contexts"][context] = ident
    F.world(step)["project"] = project
    step.context["result"] = step.run("work", "context", "keep", H.id_of(H.world(step), ident), "--project", project,
                                      "--purpose", w["purpose"])


def again(step, tracked):
    import tomllib
    F, H = shopfile(), shopfile().handlers()
    for rel, text in tracked.items():
        (step.repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (step.repo / rel).write_text(text)
    folder = next(iter(tomllib.loads(tracked[F.shop_layout.FILE])["contexts"].values()))
    own = layout.default(step.repo / folder).contexts_file
    ident = tomllib.loads(own.read_text())["contexts"][0]
    index, shop = layout.default(step.repo).index, layout.default(step.repo).contexts_file
    for path in (index, shop):
        path.parent.mkdir(parents=True, exist_ok=True)
    index.write_text(H.INDEX)
    shop.write_text(H.scripts("shop_contexts").render([ident]))
    step.context["head"] = W.init(step.repo)
    F.world(step)["project"] = folder
    step.context["result"] = step.run("work", "context", "keep", ident, "--project", folder)
    # an index file kept with no context purpose is given one kept again with `--purpose` (r30, i1652 f1)
    step.context["purposed"] = step.run("work", "context", "keep", ident, "--project", folder, "--purpose", PURPOSE)


def scaffold(step):
    """The files of the context scaffold in the project folder."""
    project = (step.repo / shopfile().world(step)["project"]).resolve()
    laid, modules = layout.default(project), shopfile().handlers().scripts("spec_modules").NAME
    return project, [laid.index, laid.universal, laid.spec / modules / ".gitkeep", laid.vocabulary / ".gitkeep",
                     laid.capabilities / ".gitkeep", laid.scenarios / "conftest.py"]


def then(step):
    if not shopfile().ours(step) or "result" not in step.context:
        return False
    if "context scaffold" not in step.text and "context purpose" not in step.text:
        return False
    done = step.context["result"]
    assert done.returncode == 0, done.stdout + done.stderr
    project, files = scaffold(step)
    if "context purpose" in step.text:
        text = layout.default(project).index.read_text()
        assert "## Purpose\n\n%s\n" % PURPOSE in text, text
    elif step.term == "write":
        assert W.git(step.repo, "rev-parse", "HEAD").strip() != step.context["head"]
        tracked = W.git(step.repo, "ls-files").split()
        top = step.repo.resolve()
        missing = [f for f in files if f.relative_to(top).as_posix() not in tracked]
        assert not missing, missing
    else:
        assert all(f.is_file() for f in files), [f for f in files if not f.is_file()]
        text = layout.default(project).index.read_text()
        head = text.split("\n---\n", 1)[0]
        assert "\ntitle: " in head and "\nimports: [" in head, text
        if "purposed" in step.context:
            again = step.context["purposed"]
            assert again.returncode == 0, again.stdout + again.stderr
            assert "## Purpose\n\n%s\n" % PURPOSE in text, text


W.local("GivenK")(given_purpose)
W.local("GivenCodeText")(given_tracked)
W.local("WhenRuns")(runs)
W.local("ThenDoes")(then)
