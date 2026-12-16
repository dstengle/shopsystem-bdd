"""Handlers of checking's scenarios of a context request asked of this bounded context on its thread (r218, i1633) and
of one this bounded context asked of an upstream, resolved to the upstream's line (r219, i1661), each a
`work_queue_world.local` that takes only a step of its groups (`mine`). The world is the smallest codified-2 context,
written at the When: its index, whose id is this bounded context (the request's upstream in g218, its asker in g219),
and the context request the given block holds, under each section `work sync` writes that the block does not. The
When runs `spec check`; the Then reads that no row under the group's rule (`v17`, `v3`) names the request, and that
the request was read (no file problem names it). Its r220 scenario (i1662), with no given block: a request this
context raised as part of the job-thread j1, with no origin and raised for no request. Its r221 scenario (i1666): a
request the product asked of this context on its thread (`asked_as` its own id there), which g218's world reads."""
import re
import sys
from pathlib import Path

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
GROUPS = {"g218": ("v17", "upstream"), "g219": ("v3", "asker"),
          "g220": ("v17", "upstream"), "g221": ("v17", "upstream")}     # its rule, and which side is this context
STATE = "taken_in"
# r220 (i1662): a request this context raised as part of a job-thread, with no origin and raised for no request
THREADED = ("---\nid: request/missingmass.io/shopsystem/shopsystem-bdd/q1\nkind: request\nasker: internal\n"
            "upstream: bounded-context/missingmass.io/shopsystem/shopsystem-bdd\npart_of: job-thread/example.org/prod/j1\n"
            "status: open\nturn: upstream\n---\n")
INDEX = ("---\nid: %s\nkind: bounded-context\ntitle: Upstream\nlanguage: codified-2\nimports: []\n---\n\n"
         "# Upstream\n\nA context another context asks on its thread.\n")
SECTIONS = ("Ask", "Lines", "Questions", "Answers", "Outcomes", "Resolution", "Comments")


def _module(stem):
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/%s.py" % stem))


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next((g for g in GROUPS if g in found.tags), None)


def mine(step):
    return group(step) is not None


def given_request(step):
    """the context request `<path>` holds the block: the request file and its frontmatter, kept for the When."""
    if not mine(step):
        return False
    step.context[STATE] = {"path": step.names[0].strip("`"), "text": step.docstring.strip("\n") + "\n",
                           "group": group(step)}


def given(step):
    """a context request c1 addressing this context, not of it, with a thread t1 (g218), or originating from this
    context and addressing a bounded context b1 (g219); a context request c2 violating the group's rule: the request
    the given block holds, which the Then looks for under that rule."""
    return None if mine(step) else False


def runs(step):
    if not mine(step) or step.term != "`spec check`":
        return False
    lay = layout.located(step.repo)
    world = step.context.setdefault(STATE, {"path": lay.relative(lay.requests / "q1.md"), "text": THREADED,
                                            "group": group(step)})
    lay.spec.mkdir(parents=True, exist_ok=True)
    side = GROUPS[world["group"]][1]
    this = re.search(r"(?m)^%s: (\S+)$" % side, world["text"]).group(1)
    lay.index.write_text(INDEX % this)
    request = step.repo / world["path"]
    request.parent.mkdir(parents=True, exist_ok=True)
    text = world["text"] if re.search(r"(?m)^# ", world["text"]) else world["text"] + "\n# Q1\n"
    missing = [s for s in SECTIONS if not re.search(r"(?m)^## %s$" % s, text)]
    request.write_text(text + "".join("\n## %s\n" % s for s in missing))
    world["result"] = step.run("spec", "check")


def then_not_returned(step):
    """the specification service does not return the context request c2: no row under the group's rule names the
    request, which `spec check` read (no file problem names its file)."""
    if not mine(step) or "result" not in step.context.get(STATE, {}):
        return False
    world = step.context[STATE]
    done, name = world["result"], Path(world["path"]).stem
    out = done.stdout + done.stderr
    assert "Traceback" not in done.stderr, out
    assert not [l for l in done.stdout.splitlines() if l.startswith("file: ") and world["path"] in l], out
    assert not [r for r in _module("checking_handlers_item").rows(done.stdout, GROUPS[world["group"]][0])
                if name in r], out


W.local("GivenCodeText")(given_request)
for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenCode", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenPrintsNot")(then_not_returned)
sys.modules["vocab"].handler("GivenCodeText", "context request")(given_request)     # the key `features vocab --check` reads
