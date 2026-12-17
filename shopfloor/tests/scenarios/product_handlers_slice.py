"""Handlers of features/product.feature's slices declared, marked and unmarked (product r119-r123, r134, r135, i1687,
i1689; decisions 0216-0219), `local`s tried before product_handlers', taking only a step of a scenario whose When declares, marks or
unmarks a slice (`ours`). The Givens are product_handlers' instances; `the mark of the slice s1 is `marked`` is kept.
At the When the product they describe is written into the product file with the id `example.org` and committed: each
job and each bounded context (`bounded-context/example.org/<b>`) the Givens bring in that this product holds, beside
the job `keep-notes` and the bounded context `bounded-context/example.org/notes`, and each slice they bring in that it
holds, a slice of `keep-notes` entered by `backlog.idea` in `notes`, with the mark a Given gives it, else `unmarked`.
Then `spec slice` is run with the values the instances stand for: the slice's id the id the When gives it, else its
own name; a job, a use case name and a bounded context the When gives none (and does not say it is declared without)
the defaults above, so that only what the line says is wrong; or `spec mark slice <s>` (`spec unmark slice <s>`),
with each option the When gives (`--mode <m>`: r152, r166, i1694, i1717), a delegated mark's run designing the
slice with a stand-in `claude` first on its PATH (`designer`, the design-decision `DECISION`), a mark's run reading its transaction's state every 0.05 seconds while a stand-in for the bounded context asked
(`upstream`) accepts and delivers the transaction once it is opened in the file mailbox; the repository stands for
that bounded context too (its index gives its id), holding no scenario its resolution names, so the slice's check
passes (i1697). The Thens read the kept
product file: this product holding the slice, the product service keeping it (one commit of the product file, the
slice in it with what the When gave), the job having it, its mark or status, the slice run (its one transaction
delivered, the slice closed with its resolution) and what a refusal names (an error exit, the value and its option). A slice the Thens name that no Given brings in (`the slice s2`, the slice of the
job) is the slice the When declared."""
import json
import os
import re
import sys
import tempfile
import threading
from pathlib import Path

from plumbing import layout

P =sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("/product_handlers.py"))]
W = sys.modules["shop_work_queue_world"]
WHEN = re.compile(r"When the person (declares|marks|unmarks) the slice ")
STATEMENT = "When a change is wanted, the developer wants it specified, so they can build it."
JOB, USE_CASE, CONTEXT = "keep-notes", "backlog.idea", "bounded-context/example.org/notes"
OPTIONS = {"job": "--job", "use case name": "--use-case", "bounded context": "--context"}
RESOLUTION = "notes#r1-r3 at 1.4.0"
DECISION = "0301"
ANSWER = "It keeps the idea the developer gives as an item of the backlog."
STAND_IN = """#!%s
import json
print(json.dumps({"type": "result", "is_error": False, "result": %r}))
"""


def ours(step):
    if not P.mine(step):
        return False
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and any(s.type == "when" and WHEN.match("When " + s.name) for s in found.steps)


def world(step):
    return step.context.setdefault("slice", {"marks": {}})


def value(step, name):
    kind = P.world(step)["kinds"].get(name)
    return "bounded-context/example.org/%s" % name if kind == "bounded context" else name


def given_mark(step):
    """`the mark of the slice s1 is `marked``: the slice written with that mark."""
    if not ours(step) or step.attribute != "mark":
        return False
    world(step)["marks"][step.names[0]] = step.values[0].strip("`")


def product(step):
    """The product the Givens describe."""
    p, w = P.world(step), world(step)
    held = [(n, k) for n, k in p["kinds"].items() if n not in p["outside"]]
    jobs = [n for n, k in held if k == "job"] + [JOB]
    contexts = [value(step, n) for n, k in held if k == "bounded context"] + [CONTEXT]
    slices = {n: {"job": JOB, "use_case": USE_CASE, "context": CONTEXT, "mark": w["marks"].get(n, "unmarked")}
              for n, k in held if k == "slice"}
    return {"id": "example.org", "actors": ["the developer"], "slices": slices,
            "jobs": {j: {"actors": ["the developer"], "statement": STATEMENT, "needs": []} for j in jobs},
            "contexts": {c: {"addresses": []} for c in contexts}}


def runs(step):
    if not ours(step) or step.term not in ("`spec slice`", "`spec mark slice`", "`spec unmark slice`"):
        return False
    w = world(step)
    (step.repo / P.REL).parent.mkdir(parents=True, exist_ok=True)
    (step.repo / P.REL).write_text(P.scripts("product_store").render(product(step)), encoding="utf-8")
    if step.term == "`spec mark slice`":     # the repository stands for the bounded context too, its check passing
        index = layout.located(step.repo).index
        index.parent.mkdir(parents=True, exist_ok=True)
        index.write_text(re.sub(r"(?m)^id: .*$", "id: %s" % CONTEXT, index.read_text(), count=1)
                         if index.is_file() else "---\nid: %s\n---\n# notes\n" % CONTEXT)
    step.context["head"] = W.init(step.repo)
    if step.term != "`spec slice`":
        w["when"] = {"id": step.names[-1]}
        stop = upstream(step.repo, step.names[-1]) if step.term == "`spec mark slice`" else threading.Event()
        options = [x.strip("`") for option in getattr(step, "options", None) or () for x in option]
        try:
            step.context["result"] = step.run("spec", *step.term.strip("`").split()[1:], step.names[-1], *options,
                                              timeout=120,
                                              env={**os.environ, "SHOPSYSTEM_TRANSACTION_POLL": "0.05",
                                                   "PATH": os.pathsep.join([designer(), os.environ["PATH"]])})
        finally:
            stop.set()
        return None
    kinds = {P.world(step)["kinds"].get(n): n for n in step.names}
    absent = step.context.get("absent", [])
    given = {k: (value(step, kinds[k]) if k in kinds else None if k in absent else default)
             for k, default in (("job", JOB), ("use case name", USE_CASE), ("bounded context", CONTEXT))}
    w["when"] = {"id": value(step, kinds.get("id", kinds["slice"])), **given}
    args = ["slice"] + ([] if "id" in absent else [w["when"]["id"]])
    args += [a for k, option in OPTIONS.items() if given[k] for a in (option, given[k])]
    step.context["result"] = step.run("spec", *args)


def designer():
    """A folder holding a stand-in `claude`, the slice designer a delegated slice run dispatches (r159), which replies
    with the design-decision `DECISION`; no agent runs."""
    folder = Path(tempfile.mkdtemp(prefix="slice-designer-"))
    (folder / "claude").write_text(STAND_IN % (sys.executable, "design-decision: %s" % DECISION), encoding="utf-8")
    (folder / "claude").chmod(0o755)
    return str(folder)


def upstream(repo, ident):
    """A stand-in for the bounded context a marked slice's run asks (r135): once the transaction for the slice `ident`
    is opened in the file mailbox, it is accepted, then delivered with the resolution `RESOLUTION`; and for the person
    asked about an involved slice (r162, i1695): a question about it in the file mailbox answered with `ANSWER`; the
    event that stops it before."""
    stop = threading.Event()
    transactions_mailbox = P.scripts("transactions_mailbox")     # imported when run (an earlier plugin's audit)
    questions = P.scripts("product_questions")

    def answer():
        while not stop.wait(0.02):
            for thread in questions.threads(repo, ident).values():
                if questions.answer(thread) is None:
                    (thread / "answer.tmp").write_text(json.dumps({"type": "answer", "answer": ANSWER}))
                    (thread / "answer.tmp").rename(thread / "0002-answer.json")     # whole once the run reads it
            found = [t for t in transactions_mailbox.threads(repo) if t.rpartition("-")[0] == ident]
            if found:
                transactions_mailbox.reply(repo, found[0], {"type": "response", "answer": "accepted"})
                transactions_mailbox.reply(repo, found[0], {"type": "result", "resolution": RESOLUTION})
                return
    threading.Thread(target=answer, daemon=True).start()
    return stop


def kept(step):
    """The slice the When named, as the kept product file holds it, or None."""
    return P.kept(step).get("slices", {}).get(world(step)["when"]["id"])


def holds(step):
    """Whether the kept product holds the slice the When declared, with what the When gave it."""
    want = world(step)["when"]
    return kept(step) is not None and (kept(step)["job"], kept(step)["use_case"], kept(step)["context"]) == (
        want["job"], want["use case name"], want["bounded context"])


def then(step):
    """This product holds the slice; the product service keeps it (one commit of the product file, a change from the
    head before the run, the slice in it); the job has it; the product service sets its attribute (mark, status, mode,
    ...) to `v` (that key of the slice in the kept file, of one commit); the product service names x (an error exit, x's value and its option)."""
    if not ours(step) or "when" not in world(step):
        return False
    done = step.context["result"]
    said = done.stdout + done.stderr
    if step.term in ("hold", "holds"):
        assert holds(step), P.kept(step)
    elif step.term in ("set", "sets", "write", "keep", "keeps"):
        assert done.returncode == 0, said
        assert P.git(step.repo, "show", "--name-only", "--format=", "HEAD").split() == [P.REL]
        assert P.git(step.repo, "rev-parse", "HEAD").strip() != step.context["head"]
        found = re.search(r"the (\w+) of the slice .* to `([^`]+)`", step.text)
        if found:       # whichever attribute the line sets (mark, status, mode, ...): the kept slice holds it
            assert (kept(step) or {}).get(found.group(1)) == found.group(2), P.kept(step)
        if "job" in world(step)["when"]:
            assert holds(step), P.kept(step)
    elif step.term in ("run", "runs"):      # the slice's run (r135): its transaction opened, delivered, the slice closed
        transactions_mailbox = P.scripts("transactions_mailbox")
        held = [t for t in transactions_mailbox.threads(step.repo) if t.rpartition("-")[0] == world(step)["when"]["id"]]
        assert done.returncode == 0 and len(held) == 1, (said, held)
        assert transactions_mailbox.read(step.repo, held[0])["status"] == "delivered", held
        assert ((kept(step) or {}).get("status"), (kept(step) or {}).get("resolution")) == ("closed", RESOLUTION), (
            P.kept(step))
    elif step.term in ("has", "have"):
        assert (kept(step) or {}).get("job") == value(step, step.names[0]), P.kept(step)
    elif step.term == "name" and step.names:
        name = step.names[-1]
        kind = P.world(step)["kinds"].get(name)
        it = world(step)["when"]["id"] if kind == "slice" else value(step, name)
        assert done.returncode != 0 and it in said and "Traceback" not in said, said
        if kind in OPTIONS:
            assert OPTIONS[kind] in said, said
    else:
        return False


W.local("GivenK_A", "slice")(given_mark)
W.local("WhenRuns")(runs)
W.local("ThenDoes")(then)
