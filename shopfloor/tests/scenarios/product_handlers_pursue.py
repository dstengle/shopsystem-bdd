"""Handlers of features/product.feature's slices ordered and the goal run (product r142-r147, i1696; decision 0219),
`local`s tried before product_handlers', taking only a step of a scenario of their groups (`mine`).

A slice ordered (g142): the product file holds the slices the Givens bring in, each of the job `keep-notes`, entered by
`backlog.idea` in `bounded-context/example.org/notes`, committed; the When runs `spec order slice --slice <s> --after
<e>`, and the Thens read its exit and the kept product file: the slice keeping the earlier slice in its `after`, one
commit of the product file. `the earlier slice e2` a Then names, which no Given brings in, is the earlier slice the
slice keeps.

The goal run (g143-g147): product.pursue's graph, its slice runs unexposed, so the When runs product_pursue in the
test's process over a stand-in slice run (`Runs`), which keeps when each run starts and ends, waits a moment, and
closes its slice with a delivered transaction (product_run's `close`), or refuses naming the slice where the When
refuses that slice's run. The product file holds every slice and job the Givens bring in: a slice of the job that a
Given says has it, else of `keep-notes`; its status the one a Given gives it, else `open`; the earlier slices a Given
says it has in its `after`; `no slice of the job j1 whose status is `open` exists` adds a `closed` slice of j1. The
job pursued is the one the When names, else the job of the slice it names, with the mode the When gives (g154, g164,
g165, i1694, i1717), none where it gives none. The Thens read the stand-in's runs in order (a run of g143's When started before
any run ended, so at once), the goal run's end, and the mode the kept job or slice holds.

A mode changed (g155-g158): the When runs `spec mode job|slice <it> --mode <m>` over the same product file, and the
Thens read its exit, its one commit of the product file and the mode the kept job or slice holds."""
import sys
import threading
import time
from pathlib import Path

import product_store
from plumbing.shop_refused import Refused

P = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("/product_handlers.py"))]
W = sys.modules["shop_work_queue_world"]
GROUPS = {"r%d" % n for n in [*range(142, 148), *range(154, 159), 164, 165]}
JOB, USE_CASE, CONTEXT = "keep-notes", "backlog.idea", "bounded-context/example.org/notes"
STATEMENT = "When a change is wanted, the developer wants it specified, so they can build it."
SLICES = ("slice", "earlier slice", "later slice")


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "product" and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("goal run", {"kinds": {}, "job": {}, "status": {}, "after": {}, "done jobs": []})


def given(step):
    """Every Given of these groups: an instance, a job or an earlier slice a slice has, its status, a job with no
    open slice; the rest (a slice run, the goal run, waiting for no earlier slice) the world itself."""
    if not mine(step):
        return False
    w, names, text = world(step), step.names, step.text
    if step.kind and len(names) == 1 and text.startswith(("a ", "an ")):
        w["kinds"][names[0]] = step.kind
    elif "whose status is `open` exists" in text:
        w["done jobs"].append(names[0])
    elif text.startswith("the status of"):
        w["status"][names[0]] = text.rsplit("`", 2)[-2]
    elif " has the " in text and w["kinds"].get(names[0]) == "job":
        w["job"][names[1]] = names[0]
    elif " has the " in text:
        w["after"].setdefault(names[0], []).append(names[1])
    return None


def product(w):
    jobs = {j for j, k in w["kinds"].items() if k == "job"} | {JOB}
    slices = {s: {"job": w["job"].get(s, JOB), "use_case": USE_CASE, "context": CONTEXT, "mark": "marked",
                  "status": w["status"].get(s, "open"), **({"after": w["after"][s]} if s in w["after"] else {})}
              for s, k in w["kinds"].items() if k in SLICES}
    slices.update({"closed-%s" % j: {"job": j, "use_case": USE_CASE, "context": CONTEXT, "mark": "marked",
                                     "status": "closed"} for j in w["done jobs"]})
    return {"id": "example.org", "actors": ["the developer"], "contexts": {CONTEXT: {"addresses": []}}, "slices": slices,
            "jobs": {j: {"actors": ["the developer"], "statement": STATEMENT, "needs": []} for j in sorted(jobs)}}


class Runs:
    """A stand-in slice run: each start and end kept in order, the slice closed with a delivered transaction, or the
    run refused naming the slice when it is `refused`."""

    def __init__(self, refused):
        self.refused, self.events, self.lock = refused, [], threading.Lock()

    def __call__(self, root, ident):
        with self.lock:
            self.events.append(("start", ident))
        time.sleep(0.1)
        try:
            if ident in self.refused:
                raise Refused("{names}: the slice ends its run open, its transaction %s-1 countered" % ident,
                              reason="transaction countered", names=["slice:%s" % ident, "status:countered"])
            transaction = {"id": "%s-1" % ident, "status": "delivered", "slice": ident, "resolution": "notes#r1"}
            return P.scripts("product_run").close(root, ident, transaction)
        finally:
            with self.lock:
                self.events.append(("end", ident))


def requests(step):
    """The When: the slice ordered on the command line, else the goal run of the job in the test's process."""
    if not mine(step):
        return False
    w = world(step)
    (step.repo / P.REL).parent.mkdir(parents=True, exist_ok=True)
    (step.repo / P.REL).write_text(product_store.render(product(w)), encoding="utf-8")
    step.context["head"] = W.init(step.repo)
    options = [x.strip("`") for option in getattr(step, "options", None) or () for x in option]
    if " orders " in step.text or "order slice" in (step.term or ""):
        w["ordered"] = step.names[:2]
        w["result"] = step.run("spec", "order", "slice", "--slice", step.names[0], "--after", step.names[1])
        return None
    if getattr(step, "operation", None) in ("product.change mode", "product.change slice mode"):     # g155-g158
        w["result"] = step.run("spec", "mode", w["kinds"][step.names[-1]], step.names[-1], *options)
        return None
    named = step.names[-1]
    job = named if w["kinds"].get(named) == "job" else w["job"].get(named, JOB)
    w["runs"] = runs = Runs({named} if "refuses the request to run" in step.text else set())
    w["when"] = step.text
    pairs = dict(zip(options[::2], options[1::2]))
    given = {"mode": pairs["--mode"]} if "--mode" in pairs else {}     # g154, g165; g164 gives none
    try:
        w["ended"], w["refused"] = P.scripts("product_pursue").pursue(step.repo, job, run=runs, said=lambda _: None,
                                                                      **given), None
    except Refused as why:
        w["ended"], w["refused"] = None, why
    return None


def _mode(step):
    """`the product service sets (does not set) the mode of the job j1 (the slice s1) to `m``: the kept job or slice
    holds that mode (does not), the request done."""
    w = world(step)
    done = w.get("result")
    assert (done.returncode == 0 if done else w["refused"] is None), done.stdout + done.stderr if done else w["refused"]
    name, kept = step.names[-1], P.kept(step)
    entry = kept.get("jobs" if w["kinds"].get(name) == "job" else "slices", {}).get(name, {})
    value = step.text.rsplit("`", 2)[-2]
    assert (entry.get("mode") != value) if " does not set " in step.text else (entry.get("mode") == value), kept


def then(step):
    """The order's exit and the kept slice; the goal run's slice runs and its end, as each Then says."""
    if not mine(step) or not ("result" in world(step) or "runs" in world(step)):
        return False
    w, text = world(step), step.text
    if " mode of " in text:
        return _mode(step)
    if "result" in w:
        done = w["result"]
        said = done.stdout + done.stderr
        assert done.returncode == 0, said
        if "ordered" not in w:      # a mode changed (g155-g158): one commit of the product file
            assert P.git(step.repo, "show", "--name-only", "--format=", "HEAD").split() == [P.REL]
            assert P.git(step.repo, "rev-parse", "HEAD").strip() != step.context["head"]
            return None
        kept = P.kept(step).get("slices", {}).get(w["ordered"][0], {})
        if "keeps" in text or " has " in text:
            assert P.git(step.repo, "show", "--name-only", "--format=", "HEAD").split() == [P.REL]
            assert P.git(step.repo, "rev-parse", "HEAD").strip() != step.context["head"]
            assert kept.get("after") == [w["ordered"][1]], P.kept(step)
        return None
    events, refused = w["runs"].events, w["refused"]
    started = [s for kind, s in events if kind == "start"]
    if " does not run the " in text:
        assert step.names[-1] not in started, events
    elif " runs the " in text:
        ident = step.names[-1]
        assert started.count(ident) == 1, events
        if "pursue" in w["when"]:      # at once: started before any run of the goal run ended
            assert events.index(("start", ident)) < next(i for i, e in enumerate(events) if e[0] == "end"), events
        for earlier in w["after"].get(ident, []):      # only once each earlier slice it has has closed
            assert events.index(("end", earlier)) < events.index(("start", ident)), events
    elif "to pursue" in text and ("completes the request" in text or "exits successfully" in text):
        assert refused is None and w["ended"] == step.names[-1], refused
        kept = P.kept(step).get("slices", {})
        assert started and all(e["status"] == "closed" for e in kept.values() if e["job"] == step.names[-1]), kept
    elif "this request" in text:
        assert refused is None and w["ended"] and not events, (refused, events)
    elif "refuses the request to pursue" in text:
        assert refused is not None and w["ended"] is None, events
    elif "names the slice" in text:
        ident = step.names[-1]
        assert refused is not None and "slice:%s" % ident in refused.names and ident in str(refused), refused
    else:
        return False
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenNone"):
    W.local(_template)(given)
W.local("WhenRequests")(requests)
W.local("WhenHappens")(requests)
W.local("WhenRuns")(requests)
for _template in ("ThenDoes", "ThenDoesNot", "ThenK_A", "ThenExitsOk"):
    W.local(_template)(then)
sys.modules["vocab"].handler("WhenRequests", "product.pursue")(requests)     # claims `features vocab --check` sees
sys.modules["vocab"].handler("WhenRequests", "product.order slice")(requests)
sys.modules["vocab"].handler("WhenRequests", "product.change mode")(requests)
sys.modules["vocab"].handler("WhenRequests", "product.change slice mode")(requests)
sys.modules["vocab"].handler("ThenDoesNot", "run")(then)     # `the product service does not run the slice s3`
