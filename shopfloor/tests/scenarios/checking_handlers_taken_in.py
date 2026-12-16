"""Handlers of checking's scenario of a context request asked of this bounded context on its thread (r218, i1633), each
a `work_queue_world.local` that takes only a step of its group (`mine`). The world is the smallest codified-2 context,
written at the When: its index, whose id is the request's upstream (this bounded context), and the context request the
given block holds: its frontmatter as `work sync` takes one in, naming its issue and asked_as and no part_of, source or
raised_for, under the sections `work sync` writes. The When runs `spec check`; the Then reads that no row under
`v17` names the request, and that the request was read (no file problem names it). Its r220 scenario (i1662), with
no given block: a request this context raised as part of the job-thread j1, with no origin and raised for no request."""
import re
import sys
from pathlib import Path

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
GROUPS = ("g218", "g220")
STATE = "taken_in"
# r220 (i1662): a request this context raised as part of a job-thread, with no origin and raised for no request
THREADED = ("---\nid: request/missingmass.io/shopsystem/shopsystem-bdd/q1\nkind: request\nasker: internal\n"
            "upstream: bounded-context/missingmass.io/shopsystem/shopsystem-bdd\npart_of: job-thread/example.org/prod/j1\n"
            "status: open\nturn: upstream\n---\n")
INDEX =("---\nid: %s\nkind: bounded-context\ntitle: Upstream\nlanguage: codified-2\nimports: []\n---\n\n"
         "# Upstream\n\nA context another context asks on its thread.\n")
BODY = "\n# Q1\n\n## Ask\n\n## Lines\n\n## Questions\n\n## Answers\n\n## Outcomes\n\n## Resolution\n\n## Comments\n"


def _module(stem):
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/%s.py" % stem))


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "checking" and set(GROUPS) & set(found.tags)


def given_request(step):
    """the context request `<path>` holds the block: the request file and its frontmatter, kept for the When."""
    if not mine(step):
        return False
    step.context[STATE] = {"path": step.names[0].strip("`"), "text": step.docstring.strip("\n") + "\n"}


def given(step):
    """a context request c1 addressing this context, not of it, with a thread t1; a context request c2 violating
    `v17`: the request the given block holds, which the Then looks for under v17."""
    return None if mine(step) else False


def runs(step):
    if not mine(step) or step.term != "`spec check`":
        return False
    lay = layout.located(step.repo)
    world = step.context.setdefault(STATE, {"path": lay.relative(lay.requests / "q1.md"), "text": THREADED})
    lay.spec.mkdir(parents=True, exist_ok=True)
    upstream = re.search(r"(?m)^upstream: (\S+)$", world["text"]).group(1)
    lay.index.write_text(INDEX % upstream)
    request = step.repo / world["path"]
    request.parent.mkdir(parents=True, exist_ok=True)
    request.write_text(world["text"] + BODY)
    world["result"] = step.run("spec", "check")


def then_not_returned(step):
    """the specification service does not return the context request c2: no v17 row names the request, which
    `spec check` read (no file problem names its file)."""
    if not mine(step) or "result" not in step.context.get(STATE, {}):
        return False
    world = step.context[STATE]
    done, name = world["result"], Path(world["path"]).stem
    out = done.stdout + done.stderr
    assert "Traceback" not in done.stderr, out
    assert not [l for l in done.stdout.splitlines() if l.startswith("file: ") and world["path"] in l], out
    assert not [r for r in _module("checking_handlers_item").rows(done.stdout, "v17") if name in r], out


W.local("GivenCodeText")(given_request)
for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenCode", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenPrintsNot")(then_not_returned)
sys.modules["vocab"].handler("GivenCodeText", "context request")(given_request)     # the key `features vocab --check` reads
