"""Handlers of features/product.feature's superseded design-decision (product r148-r150, i1698; decision 0219),
`local`s tried before product_handlers', taking only a step of a scenario of their groups (`mine`).

The Givens are kept; at the When the context folder is written: design_model_check_handlers' base, each
design-decision a Given brings in but the When's new one, accepted, the one superseded `tier: requirement` with each
requirement that cites it under `enforced_by` (`thing#r<n>` of the requirement r<n>), each other one citing it by its
`source`; each item, its notes naming the superseded decision's id where it cites it; and the product file, holding
the job and the bounded context `bounded-context/example.org/notes` and each use case under `[use_cases."<u>"]` with
its name `notes.<u>`, its context, the jobs it serves and the decisions it cites. All committed, the When runs `work
decision --supersedes` with the superseded decision's id. The Thens read what it printed (each requirement, item, use
case and design-decision it names) and the kept product file: the use case's name and context, and the one slice that
reworks the superseded decision, `s1` of the Thens, with its job, use case name, context, mark and status."""
import sys
from pathlib import Path

from plumbing import layout

P = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("/product_handlers.py"))]
W = sys.modules["shop_work_queue_world"]
H = sys.modules["shop_design_model_check_handlers"]
B = sys.modules["shop_backlog_world"]
GROUPS = {"r148", "r149", "r150"}
CONTEXT, PATH = "bounded-context/example.org/notes", "ex.com/prod/ctx"
STATEMENT = "When a change is wanted, the developer wants it specified, so they can build it."


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "product" and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("rework", {"kinds": {}, "cites": {}, "serves": {}, "names": {}})


def given(step):
    """A Given's instance, a citation of the decision, a job a use case serves; a citation denied is the default."""
    if not mine(step):
        return False
    w, names, text = world(step), step.names, step.text
    if step.kind and len(names) == 1 and text.startswith(("a ", "an ")):
        w["kinds"][names[0]] = step.kind
    elif " serves " in text:
        w["serves"].setdefault(names[0], []).append(names[1])
    elif " cites " in text and not text.startswith("no "):
        w["cites"][names[0]] = names[1]
    return None


def ident(name):
    return "design-decision/%s/%s" % (PATH, name)


def of(w, kind):
    return [n for n, k in w["kinds"].items() if k == kind]


def decision(step, name, fields):
    path = layout.located(step.repo).decisions / ("%s.md" % name)
    path.parent.mkdir(parents=True, exist_ok=True)
    head = "".join("%s: %s\n" % kv for kv in fields.items())
    path.write_text("---\nid: %s\nkind: design-decision\nsummary: s\nstatus: accepted\n%s---\n# %s\n\n## Decision\n"
                    "So.\n" % (ident(name), head, name))


def product(w, old):
    uses = {u: {"name": "notes.%s" % u, "context": CONTEXT, "serves": w["serves"].get(u, []),
                "cites": [ident(old)] if w["cites"].get(u) == old else []} for u in of(w, "use case")}
    jobs = {j: {"actors": ["the developer"], "statement": STATEMENT, "needs": []} for j in of(w, "job")}
    return {"id": "example.org", "actors": ["the developer"], "contexts": {CONTEXT: {"addresses": []}}, "jobs": jobs,
            **({"use_cases": uses} if uses else {})}


def requests(step):
    """The When: the context folder the Givens describe, committed, then `work decision --supersedes`."""
    if not mine(step):
        return False
    w = world(step)
    new, old = step.names[0], step.names[-1]
    H.base(step.repo, step.context)
    citing = [r for r in of(w, "requirement") if w["cites"].get(r) == old]
    decision(step, old, {"tier": "requirement", "enforced_by": "[%s]" % ", ".join("thing#%s" % r for r in citing)})
    for name in of(w, "design-decision"):
        if name not in (new, old):
            cites = w["cites"].get(name) == old
            decision(step, name, {"tier": "judgement", **({"source": "[%s]" % ident(old)} if cites else {})})
    for name in of(w, "item"):
        B.write_item(step, name, sections={"Notes": "Stands on %s." % (
            ident(old) if w["cites"].get(name) == old else "nothing")})
    path = layout.located(step.repo).product
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(P.scripts("product_store").render(product(w, old)), encoding="utf-8")
    w["old"], step.context["head"] = old, W.init(step.repo)
    w["result"] = step.run("work", "decision", "Decided once", "--summary", "One sentence.", "--decision", "So it is.",
                           "--tier", "judgement", "--supersedes", ident(old))
    return None


def said(w, name):
    """The text of the instance `name` as the run names it."""
    kind = w["kinds"].get(name)
    return {"requirement": "thing#%s" % name, "item": B.ident(name), "use case": "notes.%s" % name,
            "design-decision": ident(name)}[kind]


def rework(step, w):
    """The one slice of the kept product file that reworks the superseded decision."""
    slices = [s for s in P.kept(step).get("slices", {}).values() if s.get("reworks") == ident(w["old"])]
    assert len(slices) == 1, P.kept(step)
    return slices[0]


def then(step):
    """What the run named, and the kept use case and slice, as each Then says."""
    if not mine(step) or "result" not in world(step):
        return False
    w, text, names = world(step), step.text, step.names
    done = w["result"]
    out = done.stdout + done.stderr
    assert done.returncode == 0, out
    lines, negated = out.split(), step.template == "ThenDoesNot"
    if step.term == "name" and negated:
        assert said(w, names[-1]) not in lines, out
    elif step.term == "name":
        assert said(w, names[-1]) in lines, out
    elif step.term == "keep" and negated:
        assert not P.kept(step).get("slices"), P.kept(step)
    elif " has the use case name " in text:
        w["names"][names[1]] = P.kept(step)["use_cases"][names[0]]["name"]
        assert w["names"][names[1]] == "notes.%s" % names[0], P.kept(step)
    elif " holds the use case " in text:
        w["names"][names[0]] = P.kept(step)["use_cases"][names[1]]["context"]
    elif " reworks the design-decision " in text:
        assert rework(step, w)["reworks"] == ident(names[-1])
    elif " has the bounded context " in text:
        assert rework(step, w)["context"] == w["names"][names[-1]]
    elif "sets the mark" in text or "sets the status" in text:
        field = "mark" if "mark" in text else "status"
        assert rework(step, w)[field] == text.rsplit("`", 2)[-2], rework(step, w)
    elif " declares the slice " in text:
        slice_ = rework(step, w)
        assert slice_["job"] == names[1] and slice_["use_case"] == w["names"][names[2]], slice_
        assert slice_["context"] == w["names"][names[3]], slice_
    else:
        return False
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenNone"):
    W.local(_template)(given)
for _template in ("WhenRequests", "WhenHappens", "WhenRuns"):
    W.local(_template)(requests)
for _template in ("ThenDoes", "ThenDoesNot", "ThenK_A", "ThenNo", "ThenExitsOk"):
    W.local(_template)(then)
for _verb in ("rework", "declare"):     # claims `features vocab --check` sees; W.local runs them
    sys.modules["vocab"].handler("ThenDoes", _verb)(then)
