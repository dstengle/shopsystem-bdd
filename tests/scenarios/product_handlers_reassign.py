"""Handlers of features/product.feature's reassignments (product r79-r86, b677), beside product_handlers.py and
product_handlers_assign.py, whose Givens, values and product file they share; each a `work_queue_world.local` tried
before theirs, taking only a step of a scenario whose When reassigns (`ours`). At the When of `spec reassign` the
product the Givens describe (product_handlers_assign's `held`) is written into the product file and committed, with a
holder h1 a bounded context `bounded-context/example.org/<h>` that holds the job a Given says has it, and an earlier
assignment e1 a Given says a job has an entry of the job's `earlier`, `bounded-context/example.org/<e>`. A job no
Given says anything of the holder of, one the product does not hold too (r82), is held by
`bounded-context/example.org/held`, so that only what the line says is wrong (r82's job, held by no bounded context,
would be refused by r86 alone); one no bounded context holds (r86) by none. The Thens read the
kept product file: the job under the bounded context's `jobs` or out of the holder's, the job's `earlier`, whose last
entry is the holder an earlier assignment the run made holds; a change kept in one commit of the product file; what a
refusal names (an error exit, the value)."""
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
P, A = (sys.modules["shop_handlers_%s" % hashlib.sha256(str(HERE / name).encode()).hexdigest()[:12]]
        for name in ("product_handlers.py", "product_handlers_assign.py"))
W = sys.modules["shop_work_queue_world"]
WHEN = re.compile(r"the person reassigns ")


def ours(step):
    if not P.mine(step):
        return False
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and any(s.type == "when" and WHEN.match(s.name) for s in found.steps)


def world(step):
    return step.context.setdefault("reassign", {"holders": {}, "earlier": {}, "unheld": False})


def value(step, name):
    w = P.world(step)
    return A.context_id(w, name) if w["kinds"].get(name) in ("holder", "earlier assignment") else A.value(w, name)


def given(step):
    """`the job j1 has the holder h1`; `the job j1 has the earlier assignment e1`; `no bounded context holds the job
    j1`; `the bounded context b1 holds the job j1` is product_handlers_assign's."""
    if not ours(step) or step.term not in ("has", "holds"):
        return False
    w, kinds = world(step), P.world(step)["kinds"]
    if step.term == "holds" and step.subject == "no bounded context":
        w["unheld"] = True
    elif step.term == "has" and kinds.get(step.names[-1]) == "holder":
        w["holders"][step.names[-1]] = step.names[0]
    elif step.term == "has" and kinds.get(step.names[-1]) == "earlier assignment":
        w["earlier"].setdefault(step.names[0], []).append(step.names[-1])
    else:
        return False


def given_not(step):
    """`the bounded context b1 does not hold the job j1`: the job among none of its jobs, as without a Given."""
    if not ours(step) or step.term != "holds" or len(step.names) != 2:
        return False


def held(step):
    """The product file's product before the run."""
    w, p = world(step), P.world(step)
    product = A.held(p)
    contexts = product.setdefault("contexts", {})
    for holder, job in w["holders"].items():
        contexts[value(step, holder)] = {"addresses": [], "jobs": [job]}
    for job, found in w["earlier"].items():
        product["jobs"][job]["earlier"] = [value(step, e) for e in found]
    placed = {j for entry in contexts.values() for j in entry.get("jobs", [])}
    free = [name for name, kind in p["kinds"].items() if kind == "job" and name not in placed]
    if free and not w["unheld"]:
        contexts[A.context_id(p, "held")] = {"addresses": [], "jobs": free}
    return product


def runs(step):
    if not ours(step) or step.term != "`spec reassign`":
        return False
    w, repo = world(step), step.repo
    kinds = {P.world(step)["kinds"].get(n): n for n in step.names}
    w["before"], w["job"], w["to"] = held(step), kinds["job"], kinds["bounded context"]
    (repo / P.REL).parent.mkdir(parents=True, exist_ok=True)
    (repo / P.REL).write_text(P.scripts("product_store").render(w["before"]))
    step.context["head"] = W.init(repo)
    step.context["result"] = step.run("spec", "reassign", value(step, w["job"]), "--to", value(step, w["to"]))


def jobs(step, context):
    return P.kept(step)["contexts"][value(step, context)].get("jobs", [])


def earlier(step, job):
    return P.kept(step)["jobs"][value(step, job)].get("earlier", [])


def made(step, name):
    """The id the earlier assignment `name` holds: the Given's, or of one the run made the job's last."""
    w = world(step)
    if name in {e for found in w["earlier"].values() for e in found}:
        return value(step, name)
    before = w["before"]["jobs"][w["job"]].get("earlier", [])
    now = earlier(step, w["job"])
    assert now[:-1] == before, (before, now)
    return now[-1]


def committed(step):
    """The run completed, with one commit, of the product file alone."""
    done = step.context["result"]
    assert done.returncode == 0, done.stdout + done.stderr
    assert P.git(step.repo, "show", "--name-only", "--format=", "HEAD").split() == [P.REL]
    assert P.git(step.repo, "rev-parse", "HEAD^").strip() == step.context["head"]


def then(step):
    """The bounded context b2 holds the job j1; the product service keeps the job j1 (in the bounded context the When
    named) or the earlier assignment e1 (in the job's `earlier`); the job j1 has the earlier assignment e1; the
    earlier assignment e1 holds the holder h1; the product service names x (an error exit, its value)."""
    if not ours(step) or not step.names or step.term not in ("holds", "has", "write", "name"):
        return False
    w, done, name = world(step), step.context["result"], step.names[-1]
    assignment = any(np.startswith("the earlier assignment ") for np in step.nps)
    if step.term == "name":
        said = done.stdout + done.stderr
        assert done.returncode != 0 and value(step, name) in said, said
    elif step.term == "write":
        committed(step)
        if assignment:
            assert made(step, name) in earlier(step, w["job"]), P.kept(step)
        else:
            assert value(step, name) in jobs(step, w["to"]), P.kept(step)
    elif step.term == "has":
        assert assignment and made(step, name) in earlier(step, step.names[0]), P.kept(step)
    elif step.subject.startswith("the earlier assignment "):
        assert made(step, step.names[0]) == value(step, name), P.kept(step)
    else:
        assert value(step, name) in jobs(step, step.names[0]), P.kept(step)


def then_not(step):
    """The holder h1 does not hold the job j1; the product service does not keep the job j1 (in the holder it had)."""
    if not ours(step) or step.term not in ("holds", "write"):
        return False
    owners = [step.names[0]] if step.term == "holds" else list(world(step)["holders"])
    if step.term == "write":
        committed(step)
    assert owners and not any(value(step, step.names[-1]) in jobs(step, o) for o in owners), P.kept(step)


W.local("GivenDoes")(given)
W.local("GivenDoesNot")(given_not)
W.local("WhenRuns")(runs)
W.local("ThenDoes")(then)
W.local("ThenDoesNot")(then_not)
