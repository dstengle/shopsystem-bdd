"""Context requests' job-thread (i1662): a job-thread a Given names, `job-thread/ex.com/prod/<name>`; `work link
request` run on the request a Given wrote, naming that job-thread (r63); and the Then that a request has the
job-thread, read from its record's `part_of`, or, after a raise refused for want of one (r62), that the run wrote no
request; and the Then that an item refers to the request it was taken in from (r64) and has it as its origin (r65). Each a `local` of work_queue_world's table, taken only in a scenario of the requests' features."""
import re
import sys

from vocab import handler

W = sys.modules["shop_work_queue_world"]
THREADS = "job-thread/ex.com/prod/%s"


def _module(stem):
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/%s.py" % stem))


def _ours(step):
    return sys.modules["vocab"].origin(step.request.node) in ("context-requests", "requests", "intake")


def thread_of(step, name):
    return step.context.get("says", {}).get(name, THREADS % name)


@handler("GivenK", "job-thread")
def given_job_thread(step):
    """a job-thread j1: `job-thread/ex.com/prod/j1`, by which a refusal or a record names it."""
    step.context.setdefault("says", {})[step.names[0]] = THREADS % step.names[0]


@handler("GivenK", "origin")
def given_origin(step):
    """an origin o1: what a raised request comes from, given as its `--source`, by which a refusal names it (i1878)."""


@W.local("ThenDoes")
def item_has_origin(step):
    """`the origin o1 names the context request c1` and `the item i1 has the origin o1` (r65): the item the run wrote
    has, under `origin:`, the request it was taken in from, by the name of the request's record."""
    if not _ours(step) or not ((step.subject or "").startswith("the origin ") or step.term == "has" and step.nps
                               and step.nps[-1].startswith("the origin ")):
        return False
    done, B = step.context["result"], sys.modules["shop_backlog_world"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    named = step.context.setdefault("origin_names", {})
    if step.subject.startswith("the origin "):
        named[step.names[0]] = _module("requests_handlers").path_of(step, step.names[-1]).stem
        rel = next(r for r in B.changed(step) if B.is_item_file(r))
        wanted = named[step.names[0]]
    else:
        rel, wanted = B.bind_written(step, step.names[0]), named[step.names[-1]]
    assert W.field(step.repo / rel, "origin") == wanted, (step.text, wanted, W.field(step.repo / rel, "origin"))
    return None


@handler("WhenRuns", "`work link request`")
def work_link_request(step):
    """`work link request q<n> --thread <job-thread>` on the request a Given wrote."""
    handlers = _module("requests_handlers")
    request, thread = step.names[0], step.names[-1]
    nodes = step.context.setdefault("nodes", {})
    if nodes.get(request, ("request",))[0] != "request":      # a node of world_nodes' own: written as a request
        del nodes[request]
    q = handlers.prepare(step, request)
    handlers.run_work(step, "link", "request", q, "--thread", thread_of(step, thread))


@W.local("ThenDoes")
def has_job_thread(step):
    """`the context request c1 has the job-thread j1`: its record's `part_of` names the job-thread; after a refusal
    (r62, which names the job-thread the request lacks), no request was written."""
    if not _ours(step) or step.term != "has" or not step.nps or not step.nps[-1].startswith("the job-thread "):
        return False
    done = step.context.get("result")
    assert done is not None, ("no command ran before", step.text)
    if done.returncode != 0:
        assert W.runs(step)[-1]["args"][1:2] == ["request"], (step.text, "refused", done.stderr)
        written = [rel for rel in W.runs(step)[-1]["changed"] if re.search(r"(^|/)requests/q\d+\.md$", rel)]
        assert not written, (step.text, "a refused request was written", written)
        return None
    path = _module("requests_handlers").path_of(step, step.names[0])
    got = W.field(path, "part_of")
    assert got == thread_of(step, step.names[-1]), (step.text, got)
    return None


@W.local("ThenDoes")
def item_refers(step):
    """`the item i1 refers to the context request c1` (r64): the item the run wrote names in its header, under
    `request:`, the request it was taken in from, by the name of the request's record."""
    if not _ours(step) or not step.term.startswith("refer") or not step.subject.startswith("the item "):
        return False
    done, B = step.context["result"], sys.modules["shop_backlog_world"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    item, request = step.names
    wanted = _module("requests_handlers").path_of(step, request).stem
    got = W.field(step.repo / B.bind_written(step, item), "request")
    assert got == wanted, (step.text, wanted, got)
    return None
