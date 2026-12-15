"""Handlers of features/product.feature's product features marked and unmarked (product r111-r114, i1632; decision
0213), beside product_handlers.py, whose world, Givens of instances, refusal and completion they share; each a
`work_queue_world.local` tried before its, taking only a step of a scenario whose When marks or unmarks a product
feature (`ours`). `the mark of the product feature p1 is `marked`` is kept. At the When the product they describe is
written into the product file with the id `example.org` and committed: each product feature the Givens bring in that
this product holds, serving the job `keep-notes` and made of the use case `product.mark`, with its mark when a Given
gives one; then `spec mark feature <p>` (or `spec unmark feature <p>`) is run. The Thens read the kept product file:
the product service setting the mark of the product feature (one commit of the product file, the mark in it), and
what a refusal names (an error exit, the product feature's id)."""
import re
import sys

P = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("/product_handlers.py"))]
W = sys.modules["shop_work_queue_world"]
WHEN = re.compile(r"When the person (marks|unmarks) the product feature ")
STATEMENT = "When a change is wanted, the developer wants it specified, so they can build it."
JOB, USE_CASE = "keep-notes", "product.mark"


def ours(step):
    if not P.mine(step):
        return False
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and any(s.type == "when" and WHEN.match("When " + s.name) for s in found.steps)


def world(step):
    return step.context.setdefault("mark", {"marks": {}})


def given_mark(step):
    """`the mark of the product feature p1 is `marked``: the product feature written with that mark."""
    if not ours(step) or step.attribute != "mark":
        return False
    world(step)["marks"][step.names[0]] = step.values[0].strip("`")


def runs(step):
    if not ours(step) or step.term not in ("`spec mark feature`", "`spec unmark feature`"):
        return False
    w, p = world(step), P.world(step)
    held = [n for n, k in p["kinds"].items() if k == "product feature" and n not in p["outside"]]
    features = {n: {"serves": [JOB], "use_cases": [USE_CASE], "queries": [],
                    **({"mark": w["marks"][n]} if n in w["marks"] else {})} for n in held}
    product = {"id": "example.org", "actors": ["the developer"], "features": features,
               "jobs": {JOB: {"actors": ["the developer"], "statement": STATEMENT, "needs": []}}}
    (step.repo / P.REL).parent.mkdir(parents=True, exist_ok=True)
    (step.repo / P.REL).write_text(P.scripts("product_store").render(product), encoding="utf-8")
    step.context["head"] = W.init(step.repo)
    w["when"] = step.names[-1]
    step.context["result"] = step.run("spec", *step.term.strip("`").split()[1:], step.names[-1])


def then(step):
    """The product service sets the mark of the product feature to `v` (one commit of the product file, the mark in
    it); the product service names the product feature (an error exit, its id)."""
    if not ours(step) or "when" not in world(step):
        return False
    done = step.context["result"]
    said = done.stdout + done.stderr
    if step.term in ("set", "sets"):
        found = re.search(r"the mark of the product feature (p\d+) to `([^`]+)`", step.text)
        assert found, step.text
        assert done.returncode == 0, said
        assert P.git(step.repo, "show", "--name-only", "--format=", "HEAD").split() == [P.REL]
        assert P.git(step.repo, "rev-parse", "HEAD").strip() != step.context["head"]
        got = P.kept(step).get("features", {}).get(found.group(1), {})
        assert got.get("mark") == found.group(2), got
        assert got.get("use_cases") == [USE_CASE], got
    elif step.term == "name" and step.names:
        assert done.returncode != 0 and step.names[-1] in said and "Traceback" not in said, said
    else:
        return False


W.local("GivenK_A", "product feature")(given_mark)
W.local("WhenRuns")(runs)
W.local("ThenDoes")(then)
