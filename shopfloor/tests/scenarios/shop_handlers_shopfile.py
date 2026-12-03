"""Handlers of features/shop.feature's shop file (shop r18-r21, b1011), beside shop_handlers.py and
shop_handlers_layout.py, each a `work_queue_world.local` tried before theirs (this file sorts after them), taking only a
step of a scenario that holds a shop folder or a project folder (`ours`). The Givens are kept: the context folders each
shop file holds and does not hold, the shop file each shop folder holds. At the When the shop folder is made in the
scenario's repository, each context folder a folder in it, and its shop file written as `shop.toml` (plumbing/
shop_layout's `render`, of the context folders it holds; one holding none an empty `[contexts]`); then `work locate
contexts --shop-folder <folder> --json` (r18, r19) or `work context paths --context-folder <folder> --json` (r20) is
run from the repository. The keeping of a bounded context with a project folder (r21) runs `work context keep <id>
--project <folder>` in shop_handlers' bounded context, its id shop_handlers' `id_of`. The Thens read the envelope
(each context folder returned or not, the refusal and what its one error names), and of the keeping the commit it
made and the files it founded in the project folder."""
import importlib.util
import json
import sys
import tomllib

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
S = sys.modules["vocab"]


def _own(name):
    """The plugin's plumbing module `name` of this checkout, whichever `plumbing` the run imported first."""
    key = "shop_plumbing_%s" % name
    if key not in sys.modules:
        spec = importlib.util.spec_from_file_location(key, S.SCRIPTS / "plumbing" / ("%s.py" % name))
        sys.modules[key] = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sys.modules[key])
    return sys.modules[key]


shop_layout = _own("shop_layout")


def handlers():
    return next(m for name, m in sys.modules.items() if name.startswith("shop_handlers_")
                and getattr(m, "__file__", "").endswith("shop_handlers.py"))


def ours(step):
    found = S.vocab4.requested.scenario(step.request.node)
    if found is None or not found.feature.filename.endswith("shop.feature"):
        return False
    return any(s.type == "given" and (" shop folder " in s.name + " " or " project folder " in s.name + " ")
               for s in found.steps)


def world(step):
    return step.context.setdefault("shopfile", {"holds": {}, "files": {}})


def given_instance(step):
    """`a context folder c1`, `a shop file s2`, `a shop folder s1`, `a project folder p1` (kept as Given), and of
    r21 the bounded context and the id, which shop_handlers keeps."""
    if not ours(step):
        return False
    if step.kind in ("bounded context", "id"):
        return False
    if step.kind not in ("context folder", "shop file", "shop folder", "project folder"):
        return False
    if step.kind == "shop file":
        world(step)["holds"].setdefault(step.names[0], [])
    if step.kind == "shop folder":
        world(step)["files"].setdefault(step.names[0], None)


def given_does(step):
    """`the shop file s2 holds the context folder c1`, `the shop folder s1 holds the shop file s2`, `the shop folder
    s1 holds no index file` and `... no layout file` (it is made holding none), `no shop folder holds the project
    folder p1` (r22: it is named beside the shop folder, `../<repository>-p1`), `no shop file in the shop folder s1
    holds a context folder` (its shop file holds none)."""
    if not ours(step) or step.term != "holds":
        return False
    w = world(step)
    if step.subject.startswith("no shop folder"):
        w.setdefault("outside", []).append(step.names[-1])
    elif step.subject.startswith("the shop file"):
        w["holds"].setdefault(step.names[0], []).append(step.names[1])
    elif step.subject.startswith("no shop file"):
        w["files"][step.names[0]] = "empty"
    elif len(step.names) > 1:
        w["files"][step.names[0]] = step.names[1]


def given_not(step):
    """`the shop file s2 does not hold the context folder c4`: c4 is made in the shop folder, not in its shop file."""
    if not ours(step) or step.term not in ("holds", "hold"):
        return False
    world(step).setdefault("unlisted", []).append(step.names[-1])


def shop_folder(step):
    return (step.repo / world(step)["shop"]).resolve()


def made(step, name):
    """The shop folder `name` made with its context folders and its shop file."""
    w = world(step)
    w["shop"] = name
    at = shop_folder(step)
    at.mkdir(parents=True, exist_ok=True)
    held = w["files"].get(name)
    listed = [] if held in (None, "empty") else w["holds"].get(held, [])
    for folder in listed + w.get("unlisted", []):
        (at / folder).mkdir(parents=True, exist_ok=True)
    if held is not None:
        shop_layout.file(at).write_text(shop_layout.render({f: f for f in listed}))


def runs(step):
    if not ours(step) or step.term not in ("`work locate contexts`", "`work context paths`", "`work context keep`"):
        return False
    if step.term == "`work context keep`":
        return keeps(step)
    made(step, step.names[0])
    step.context["head"] = W.init(step.repo)
    option = "--shop-folder" if step.term == "`work locate contexts`" else "--context-folder"
    words = step.term.strip("`").split()[1:]
    step.context["result"] = step.run("work", *words, option, step.names[0], "--json")


def keeps(step):
    """r21: shop_handlers' bounded context and its repository, `work context keep <id> --project <folder>` run."""
    H = handlers()
    w, repo = H.world(step), step.repo
    index = layout.default(repo).index
    index.parent.mkdir(parents=True, exist_ok=True)
    index.write_text(H.INDEX)
    step.context["head"] = W.init(repo)
    context, ident, project = step.names
    w["contexts"][context] = ident
    world(step)["project"] = project
    if project in world(step).get("outside", []):
        project = world(step)["project"] = "../%s-%s" % (repo.resolve().name, project)
    step.context["result"] = step.run("work", "context", "keep", H.id_of(w, ident), "--project", project)


def envelope(step):
    done = step.context["result"]
    assert done.stdout.strip().startswith("{"), done.stdout + done.stderr
    return json.loads(done.stdout)


def returned_folders(step):
    found = envelope(step)
    assert found["outcome"] == "returned", found
    return found["content"]


def returned(step):
    """`returns the context folder c2` (the folder in the shop folder), `returns the shop folder s1` (itself)."""
    if not ours(step) or "result" not in step.context or "shop" not in world(step):
        return False
    at = shop_folder(step)
    want = at if step.names[-1] == world(step)["shop"] else at / step.names[-1]
    assert str(want) in returned_folders(step), returned_folders(step)


def not_returned(step):
    if not ours(step) or "result" not in step.context or "shop" not in world(step):
        return False
    assert str(shop_folder(step) / step.names[-1]) not in returned_folders(step), returned_folders(step)


def founded(step, kind):
    """The path of what the keeping founds of `kind`, in the project folder or the shop folder."""
    project = (step.repo / world(step)["project"]).resolve()
    laid = layout.default(project)
    return {"shop file": shop_layout.file(step.repo.resolve()), "index file": laid.index,
            "layout file": project / layout.FILE, "shop directory": laid.shop,
            "pytest configuration": project / shop_layout.PYTEST}[kind]


def kind_of(text, after):
    return text.split(after, 1)[1].rsplit(" ", 1)[0]


def committed(step):
    return W.git(step.repo, "show", "--name-only", "--format=", "HEAD").split()


def kept_then(step):
    """r21: `this shop holds the bounded context b1` and `work writes the bounded context b1` are shop_handlers'
    but for the commit; `work writes the <kind> x` (a file of the one commit, or a file under the directory), `the
    shop file s1 holds the project folder p1`, `the project folder p1 holds the <kind> x`."""
    if not ours(step) or "project" not in world(step) or "result" not in step.context:
        return False
    H, done = handlers(), step.context["result"]
    assert done.returncode == 0, done.stdout + done.stderr
    assert W.git(step.repo, "rev-parse", "HEAD").strip() != step.context["head"]
    if step.term == "write" and step.text.startswith("`work` writes the bounded context"):
        assert H.id_of(H.world(step), step.names[-1]) in H.kept_ids(step), committed(step)
        assert layout.default().contexts_file.as_posix() in committed(step), committed(step)
    elif step.term == "write":
        path = founded(step, kind_of(step.text, "writes the "))
        rel = path.relative_to(step.repo.resolve()).as_posix()
        assert any(c == rel or c.startswith(rel + "/") for c in committed(step)), (rel, committed(step))
    elif step.term == "holds" and step.subject.startswith("the shop file"):
        data = tomllib.loads(founded(step, "shop file").read_text())
        assert world(step)["project"] in data["contexts"].values(), data
    elif step.term == "holds" and step.subject.startswith("the project folder"):
        kind = kind_of(step.text, "holds the ")
        holds(step, kind, founded(step, kind))
    else:
        return False


def holds(step, kind, path):
    H = handlers()
    if kind == "index file":
        assert "id: %s\n" % H.id_of(H.world(step), "i1") in path.read_text(), path.read_text()
    elif kind == "layout file":
        assert layout.located(path.parent).shown() == layout.default(path.parent).shown(), path.read_text()
        assert set(tomllib.loads(path.read_text())) == set(layout.DEFAULT), path.read_text()
    elif kind == "shop directory":
        assert path.is_dir() and any(path.iterdir()), path
    else:
        assert "[pytest]" in path.read_text(), path.read_text()


def refuses(step):
    """`refuses work context paths` (the envelope's refused outcome), `names the shop file s2` (its one error, the
    shop file of the shop folder)."""
    if not ours(step) or "shop" not in world(step) or step.term not in ("refuse", "name"):
        return False
    found = envelope(step)
    assert found["outcome"] == "refused", found
    if step.term == "name":
        want = "shop file:%s" % shop_layout.file(shop_folder(step))
        assert [e["names"] for e in found["errors"]] == [[want]], found


def kept_refused(step):
    """r22: `refuses this request` (an error exit, a message on stderr, the shop's head and the project folder
    untouched), `names the project folder p1` (the folder as given, on stderr)."""
    if not ours(step) or "project" not in world(step) or step.term not in ("refuse", "name"):
        return False
    done, project = step.context["result"], world(step)["project"]
    assert done.returncode != 0 and done.stderr.strip(), done.stdout + done.stderr
    assert W.git(step.repo, "rev-parse", "HEAD").strip() == step.context["head"]
    assert not (step.repo / project).exists(), project
    if step.term == "name":
        assert project in done.stderr, done.stderr


def then_does(step):
    if refuses(step) is not False or kept_refused(step) is not False:
        return None
    return kept_then(step)


W.local("GivenK")(given_instance)
W.local("GivenDoes")(given_does)
W.local("GivenDoesNot")(given_not)
W.local("WhenRuns")(runs)
W.local("ThenPrints")(returned)
W.local("ThenPrintsNot")(not_returned)
W.local("ThenDoes")(then_does)
