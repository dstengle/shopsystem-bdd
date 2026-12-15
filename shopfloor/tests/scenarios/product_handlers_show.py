"""Handlers of features/product.feature's product feature shown (product r109, r110, i1617), `local`s tried before
product_handlers', taking only a step of a scenario whose When shows a product feature (`ours`). The Givens are
product_handlers' instances (a product feature held unless a Given says this product does not hold it); an item that
moves forward the product feature p1 is written with `feature: feature-p1` (backlog_world's `write_item`), one that
does not with no feature, and its status `ready` unless a Given gives it one. At the When the product file
holds each held product feature `feature-p<n>` (serving the job `keep-notes`, made of the use case
`product.declare feature`), the repository is committed, and `spec show feature feature-p1 --json` run. The Thens read
what it printed: the product feature, each item (its id `b<n>`) placed under it with its status, and the number of
them and of them delivered, counted from what the Givens wrote; a refusal an error exit naming the product feature."""
import json
import re
import sys

P = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("/product_handlers.py"))]
W, B = sys.modules["shop_work_queue_world"], sys.modules["shop_backlog_world"]
WHEN = re.compile(r"When the person shows the product feature ")
JOB, USE_CASE = "keep-notes", "product.declare feature"
STATEMENT = "When a change is wanted, the developer wants it specified, so they can build it."


def ours(step):
    if not P.mine(step):
        return False
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and any(s.type == "when" and WHEN.match("When " + s.name) for s in found.steps)


def said(name):
    """What the scenario's product feature `p<n>` is named by in the product file and on the command line."""
    return "feature-%s" % name


def world(step):
    return step.context.setdefault("shown", {"under": {}, "status": {}})


def given_moves(step):
    """`the item i1 moves forward the product feature p1`: placed under it; `... does not move forward ...`: under none."""
    if not ours(step) or step.term not in ("move forward", "moves forward"):
        return False
    item, feature = step.names[0], step.names[-1]
    world(step)["under"][item] = None if step.template == "GivenDoesNot" else feature


def given_status(step):
    """`the status of the item i8 is `delivered``: the item written with it at the When."""
    if not ours(step) or step.attribute != "status":
        return False
    world(step)["status"][step.names[0]] = B.bare(step.values[0])


def runs(step):
    if not ours(step) or step.term != "`spec show feature`":
        return False
    w, p = world(step), P.world(step)
    held = [said(n) for n, k in p["kinds"].items() if k == "product feature" and n not in p["outside"]]
    product = {"id": "example.org", "actors": ["the developer"],
               "jobs": {JOB: {"actors": ["the developer"], "statement": STATEMENT, "needs": []}},
               "features": {f: {"serves": [JOB], "use_cases": [USE_CASE], "queries": []} for f in held}}
    (step.repo / P.REL).parent.mkdir(parents=True, exist_ok=True)
    (step.repo / P.REL).write_text(P.scripts("product_store").render(product), encoding="utf-8")
    B.index(step)
    for item, feature in w["under"].items():
        B.write_item(step, item, status=w["status"].get(item, "ready"), feature=feature and said(feature))
    step.context["head"] = W.init(step.repo)
    w["when"] = step.names[-1]
    step.context["result"] = step.run("spec", "show", "feature", said(step.names[-1]), "--json")


def shown(step):
    """The content of the envelope `spec show feature --json` printed: the operation returned."""
    done = step.context["result"]
    assert done.returncode == 0 and "Traceback" not in done.stderr, done.stdout + done.stderr
    got = json.loads(done.stdout)
    assert got["outcome"] == "returned", got
    return got["content"]


def then(step):
    """The product service returns (does not return) x, read off what `spec show feature --json` printed: the product
    feature, an item placed under it (its id), the status of one (as the Givens wrote it), the number of the items
    placed under it, and of those whose status is `delivered`."""
    if not ours(step) or "when" not in world(step):
        return False
    w, got, text = world(step), shown(step), step.text
    rows = {row["id"]: row["status"] for row in got["items"]}
    found = re.search(r"the number of items that move forward the product feature (p\d+)( whose status is `delivered`)?$",
                      text)
    if found:
        under = [i for i, f in w["under"].items() if f == found.group(1)]
        if found.group(2):
            assert got["delivered"] == sum(w["status"].get(i) == "delivered" for i in under) > 0, got
        else:
            assert got["count"] == len(under) and len(got["items"]) == len(under), got
    elif re.search(r"the status of the item (i\d+)$", text):
        item = step.names[-1]
        assert rows.get(B.ident(item)) == w["status"].get(item, "ready"), (text, got)
    elif re.search(r"the item (i\d+)$", text):
        item = step.names[-1]
        assert (B.ident(item) in rows) == (step.template == "ThenPrints"), (text, got)
    elif re.search(r"the product feature (p\d+)$", text):
        assert got["product feature"] == said(step.names[-1]), got
    else:
        return False


def names(step):
    """The product service names the product feature: an error exit, its id in what `spec` said, no traceback."""
    if not ours(step) or "when" not in world(step) or step.term not in ("name", "names") or not step.names:
        return False
    done = step.context["result"]
    told = done.stdout + done.stderr
    assert done.returncode != 0 and said(step.names[-1]) in told and "Traceback" not in told, told


W.local("GivenDoes")(given_moves)
W.local("GivenDoesNot")(given_moves)
W.local("GivenK_A", "item")(given_status)
W.local("WhenRuns")(runs)
W.local("ThenDoes")(names)
W.local("ThenPrints")(then)
W.local("ThenPrintsNot")(then)
