"""Handlers of features/product.feature's product kept by the shop (product r115, r116, i1679, decision 0211), each a
`work_queue_world.local` tried before product_handlers' and product_handlers_assign's (this file sorts after them),
taking only a step of a scenario of one of its groups (`mine`). The scenario's repository is the project folder p1, below
the top level of a git repository of its own (project_folder.py, the `repo` fixture), and that top level the shop
folder: at the When its shop file lists the project folder as a bounded context (plumbing/shop_layout's `render`), and
of r116 the product the Givens describe (product_handlers_assign's `held`) is written into the shop folder's product
file, then `spec product` or `spec assign` run from the project folder with product_handlers' or
product_handlers_assign's values. The Thens read the product file at the shop folder's top level, the project folder
holding none, and the one commit the run made of it."""
import hashlib
import sys
import tomllib
from pathlib import Path

from plumbing import layout, shop_layout

HERE = Path(__file__).resolve().parent
W = sys.modules["shop_work_queue_world"]
GROUPS = {"g115", "g116"}
KINDS = ("project folder", "shop file", "shop folder", "product file")


def _module(name):
    return sys.modules["shop_handlers_%s" % hashlib.sha256(str(HERE / name).encode()).hexdigest()[:12]]


P, A = _module("product_handlers.py"), _module("product_handlers_assign.py")


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return P.mine(step) and found is not None and bool(GROUPS & set(found.tags))


def shop(step):
    """The shop folder: the top level the `repo` fixture made the project folder in."""
    return step.repo.parent


def product_file(step):
    return layout.default(shop(step)).product


def given_instance(step):
    """`a project folder p1` (the scenario's repository), `a shop file s3`, `a shop folder s2`, `a product file p2`."""
    if not mine(step) or step.kind not in KINDS:
        return False
    P.world(step)["kinds"][step.names[0]] = step.kind
    if step.kind == "project folder":
        assert step.repo.name == step.names[0], (step.text, step.repo)


def given_does(step):
    """`the session s1 works in the project folder p1` (below a top level), `the shop file s3 holds the project folder
    p1`, `the shop folder s2 holds the shop file s3` (the shop file lists p1), `the shop folder s2 holds the product file
    p2`, `the product file p2 holds the product p3`, `the product p3 holds the job j1` (held, as by default)."""
    if not mine(step) or step.term not in ("work", "hold", "holds"):
        return False
    if step.term == "work":
        assert (shop(step) / ".git").is_dir(), (step.text, "the project folder is not below a top level")
        return None
    kinds = [P.world(step)["kinds"].get(name) for name in step.names]
    if kinds == ["shop folder", "product file"]:
        P.world(step)["shop product"] = True
    elif kinds not in (["shop file", "project folder"], ["shop folder", "shop file"], ["product file", "product"],
                       ["product", "job"]):
        return False


def runs(step):
    """`spec product` or `spec assign`, from the project folder, the shop file listing it written first."""
    if not mine(step) or step.term not in ("`spec product`", "`spec assign`"):
        return False
    w = P.world(step)
    kinds = {w["kinds"].get(n): n for n in step.names}
    shop_layout.file(shop(step)).write_text(shop_layout.render({step.repo.name: step.repo.name}))
    if w.get("shop product"):
        product_file(step).parent.mkdir(parents=True, exist_ok=True)
        product_file(step).write_text(P.scripts("product_store").render(A.held(w)))
    step.context["head"] = W.init(step.repo)
    if step.term == "`spec product`":
        args = ["product", P.value(w, kinds["id"], "product"), "--purpose", P.value(w, kinds["purpose"])]
    else:
        args = ["assign", A.value(w, kinds["job"]), "--to", A.value(w, kinds["bounded context"])]
    w["shop when"] = kinds
    step.context["result"] = step.run("spec", *args)


def kept(step):
    """The product kept in the shop folder's product file; the project folder holds no product file of its own."""
    assert not layout.located(step.repo).product.exists(), "the project folder holds a product file"
    path = product_file(step)
    assert path.is_file(), (path, "no product file in the shop folder")
    return tomllib.loads(path.read_text(encoding="utf-8"))


def holds(step, w, name):
    """Whether the kept product holds the product the When declared, or the bounded context the When named the job."""
    product, given = kept(step), w["shop when"]
    if w["kinds"].get(name) == "product":
        return (product.get("id"), product.get("purpose")) == (P.value(w, given["id"], "product"),
                                                              P.value(w, given["purpose"]))
    context = product.get("contexts", {}).get(A.value(w, given["bounded context"]), {})
    return A.value(w, name) in context.get("jobs", [])


def then(step):
    """`the shop folder s2 holds the product file p4`, `the product file p4 holds the product p2`, `the bounded context
    b1 holds the job j1`, `the product service keeps x` (one commit, of the shop folder's product file alone)."""
    if not mine(step) or "shop when" not in P.world(step) or step.term not in ("holds", "hold", "keep"):
        return False
    w, done = P.world(step), step.context["result"]
    assert done.returncode == 0, done.stdout + done.stderr
    kinds = [w["kinds"].get(name) for name in step.names]
    if step.term == "keep":
        rel = product_file(step).relative_to(shop(step)).as_posix()
        assert P.git(shop(step), "show", "--name-only", "--format=", "HEAD").split() == [rel]
        assert P.git(shop(step), "rev-parse", "HEAD").strip() != step.context["head"]
        assert holds(step, w, step.names[-1]), kept(step)
    elif kinds[0] == "shop folder":
        kept(step)
    else:
        assert holds(step, w, step.names[-1]), kept(step)


W.local("GivenK")(given_instance)
W.local("GivenDoes")(given_does)
W.local("WhenRuns")(runs)
W.local("ThenDoes")(then)
