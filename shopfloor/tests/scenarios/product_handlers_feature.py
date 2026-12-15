"""Handlers of features/product.feature's product features declared (product r105-r107, i1611), `local`s tried before
product_handlers', taking only a step of a scenario whose When declares a product feature (`ours`). The Givens are
product_handlers' instances; `the product feature p1 has no use case name` (or no query name) is kept. At the When the
product they describe is written into the product file with the id `example.org` and committed: each job the Givens
bring in that this product holds, of product_handlers_drop's statement, and `spec feature` run with the values the
instances stand for: the product feature's id the id the When gives it, else its own name; a job the When gives no
one (and does not say it is declared without) the job `keep-notes` the product holds, and a use case name the When
gives none `product.declare feature` unless a Given says the product feature has none, so that only what the line
says is wrong. The Thens read the kept product file: this product holding the product feature (its jobs, use case
names and query names the When gave), the product service keeping it (one commit of the product file), and what a
refusal names (an error exit, the value)."""
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = sys.modules["shop_handlers_%s" % hashlib.sha256(str(HERE / "product_handlers.py").encode()).hexdigest()[:12]]
W = sys.modules["shop_work_queue_world"]
WHEN = re.compile(r"When the person declares the product feature ")
STATEMENT = "When a change is wanted, the developer wants it specified, so they can build it."
JOB, USE_CASE = "keep-notes", "product.declare feature"
OPTIONS = {"job": "--job", "use case name": "--use-case", "query name": "--query"}


def ours(step):
    if not P.mine(step):
        return False
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and any(s.type == "when" and WHEN.match("When " + s.name) for s in found.steps)


def world(step):
    return step.context.setdefault("feature", {"bare": set()})


def given_none(step):
    """`the product feature p1 has no use case name` (or no query name): it is declared with none."""
    if not ours(step) or step.term not in ("have", "has") or " has no " not in step.text:
        return False
    world(step)["bare"].add(step.names[0])


W.local("GivenDoes")(given_none)
def runs(step):
    if not ours(step) or step.term != "`spec feature`":
        return False
    w, p = world(step), P.world(step)
    kinds = {p["kinds"].get(n): n for n in step.names}
    absent = step.context.get("absent", [])
    feature = kinds["product feature"]
    w["id"] = kinds["id"] if "id" in kinds else feature
    w["jobs"] = [kinds["job"]] if "job" in kinds else [] if "job" in absent else [JOB]
    w["use cases"] = [kinds["use case name"]] if "use case name" in kinds else [] if (
        feature in w["bare"] or "query name" in kinds) else [USE_CASE]
    w["queries"] = [kinds["query name"]] if "query name" in kinds else []
    jobs = [n for n, k in p["kinds"].items() if k == "job" and n not in p["outside"]] + [JOB]
    product = {"id": "example.org", "actors": ["the developer"],
               "jobs": {j: {"actors": ["the developer"], "statement": STATEMENT, "needs": []} for j in jobs}}
    (step.repo / P.REL).parent.mkdir(parents=True, exist_ok=True)
    (step.repo / P.REL).write_text(P.scripts("product_store").render(product), encoding="utf-8")
    step.context["head"] = W.init(step.repo)
    args = ["feature"] + ([] if "id" in absent else [w["id"]])
    args += [a for j in w["jobs"] for a in ("--job", j)]
    args += [a for u in w["use cases"] for a in ("--use-case", u)]
    args += [a for q in w["queries"] for a in ("--query", q)]
    w["when"] = True
    step.context["result"] = step.run("spec", *args)


def holds(step):
    """Whether the kept product holds the product feature the When declared, with what the When gave it."""
    w = world(step)
    found = P.kept(step).get("features", {}).get(w["id"])
    return found == {"serves": w["jobs"], "use_cases": w["use cases"], "queries": w["queries"]}


def then(step):
    """This product holds the product feature; the product service keeps it (one commit of the product file, a change
    from the head before the run, the feature in it); the product service names x (an error exit, x's value)."""
    if not ours(step) or "when" not in world(step):
        return False
    done = step.context["result"]
    said = done.stdout + done.stderr
    if step.term in ("hold", "holds"):
        assert holds(step), P.kept(step)
    elif step.term in ("write", "keep"):
        assert done.returncode == 0, said
        assert P.git(step.repo, "show", "--name-only", "--format=", "HEAD").split() == [P.REL]
        assert P.git(step.repo, "rev-parse", "HEAD").strip() != step.context["head"]
        assert holds(step), P.kept(step)
    elif step.term == "name" and step.names:
        name = step.names[-1]
        kind = P.world(step)["kinds"].get(name)
        it = world(step)["id"] if kind == "product feature" else name
        assert done.returncode != 0 and it in said and "Traceback" not in said, said
        if kind in OPTIONS:
            assert OPTIONS[kind] in said, said
    else:
        return False


W.local("WhenRuns")(runs)
W.local("ThenDoes")(then)
