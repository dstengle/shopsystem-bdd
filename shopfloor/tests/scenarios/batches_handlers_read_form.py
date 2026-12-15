"""Handlers of batches' scenarios of a batch monitored in the read object form (r301-r309, i1333), each taking only a
step of a scenario of its groups (`mine`), first in its key's chain.

The Givens are kept as the things they name and what has or holds what; the When builds batches_world's batch from
them, then what it does not make: the worktree of the task that has the workspace, the review record holding the
review finding (batch_findings' `render`, committed) and the refused finish with its reason (batch_refusals' `count`,
where `work batch done` keeps it), and runs `work batch status --json`. A Then finds the thing the scenario names in
the reply by the id the world gave it: `conforms` reads it against the domain model (its id, each attribute of its kind
with one of its values, and each relation the Givens state in either direction, `has` read `of` and `holds` `in` on
the thing had or held), `returns` finds it among the objects of its kind."""
import datetime
import json
import sys
from pathlib import Path

import batch_findings
import batch_git
import batch_plan
import batch_refusals
import domain_model

T, F, B = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four", "shop_backlog_world"))
four, parts = F.four, F.parts
requested = sys.modules["vocab"].vocab4.requested
GROUPS = {"g%d" % n for n in range(301, 310)} | {"g313", "g314", "g462"}
# the scenario's words (batches' older ones, requested_words' RENAMES) -> the kind of the domain model and the reply's key
KINDS = {"batch": ("batch", None), "task": ("task", "tasks"), "item": ("item", "items"),
         "agent time": ("agent time", "agent times"), "cost": ("cost", "costs"),
         "worktree": ("workspace", "workspaces"), "commit": ("kept change", "kept changes"),
         "pull request": ("proposed change", "proposed changes"), "review": ("review", "reviews"),
         "review finding": ("review finding", "review findings"),
         "refused finish": ("refused finish", "refused finishes"), "reason": ("reason", "reasons")}
INVERSE = {"has": "of", "holds": "in", "conflicts with": "conflicts with"}
REASON = "the tests failed in the worktree; failed: test_one"
GIVENS = [("GivenK", k) for k in KINDS] + [("GivenDoes", v) for v in ("has", "have", "hold", "holds")] + [
    ("GivenR", "in"), ("GivenR", "of")]


def mine(step):
    found = requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def world(step):
    return step.context.setdefault("read form", {"things": {}, "rows": []})


def given(step):
    """A thing the scenario names, or what has or holds what: kept, the world made at the When."""
    if not mine(step):
        return False
    if step.template == "GivenK":
        world(step)["things"][step.names[0]] = step.term
        return None
    found = parts(step)
    (k1, n1), (k2, n2) = found[0], found[-1]
    verb = "holds" if step.term in ("hold", "holds", "in") else "has"
    if step.template == "GivenR":       # `the item i1 in the batch b1`: the batch holds the item
        (k1, n1), (k2, n2) = (k2, n2), (k1, n1)
    world(step)["things"].update({n1: k1, n2: k2})
    world(step)["rows"].append((n1, verb, n2))


for _key in GIVENS:
    first(*_key)(given)


def _of(step, kind):
    return [n for n, k in world(step)["things"].items() if k == kind]


def _owner(step, name, verb="has"):
    return next((a for a, v, b in world(step)["rows"] if b == name and v == verb), None)


def _shape(step):
    """batches_world's batch of the Givens: each task, item and pull request of the batch."""
    batch = (_of(step, "batch") or ["b1"])[0]
    T.given(step, "batch", batch)
    for name in _of(step, "task"):
        T.given(step, "task", name)["batch"] = batch
    for name in _of(step, "item"):
        B.write_item(step, name, status="in-batch")
        T.given(step, "item", name)["batch"] = batch
    for name in _of(step, "pull request"):
        T.given(step, "pull request", name)["batch"] = batch
    T.prepare(step)
    T.ensure_batch(step)
    return T.batch_name(step, batch)


def _task(step, name=None):
    """(the plan's id, the scenario's name) of the task `name`, else of the batch's first task."""
    tasks = step.context["given"]["task"]
    name = name if name in tasks else next(iter(tasks))
    return T.task_id(step, name), name


def _ids(step, n):
    """{scenario name: the id the reply gives it} of each thing the Givens name."""
    found = {}
    for name, kind in world(step)["things"].items():
        if kind == "batch":
            found[name] = n
        elif kind == "task":
            found[name] = _task(step, name)[0]
        elif kind == "item":
            found[name] = B.ident(name)
        elif kind == "worktree":
            found[name] = "%s-%s" % (n, _task(step, _owner(step, name))[0])
        elif kind == "commit" and name in step.context.get("read form kept", {}):
            found[name] = step.context["read form kept"][name]     # batches_handlers_read_project's (r313)
        elif kind == "file":
            found[name] = step.context["read form files"][name]
        elif kind == "commit":
            found[name] = step.context["commits"]["_%s" % step.context["given"]["task"][_task(step)[1]]["item"]]
        elif kind == "pull request":
            found[name] = step.context["prs"][name]
        elif kind == "review":
            found[name] = "review-1"
        elif kind == "review finding":
            found[name] = "f1"
        elif kind == "refused finish":
            found[name] = "%s-refused-1" % _task(step, _owner(step, name))[0]
        elif kind == "reason":
            found[name] = REASON
        elif kind == "agent time":
            found[name] = "%s-agent-time" % _task(step, _owner(step, name))[0]
        elif kind == "cost":
            found[name] = "%s-cost" % n
    return found


def _spent(step, n):
    """r462: Claude Code's transcripts in the scenario's own store (`CLAUDE_CONFIG_DIR`), from now: the subagent of
    the task that has the agent time, described `<batch> t<k> <item>`, three requests ten seconds apart, and the
    batch's reviewer's two; kept as what the reply's agent time (20 seconds) and cost (all five) are."""
    import measure_batch_read
    import measure_cost
    testing = sys.modules["shop_telemetry_sessions_world"]._testing()
    store = T.outside(step) / "store"
    step.context.setdefault("env", {})["CLAUDE_CONFIG_DIR"] = str(store)
    project = store / "projects" / measure_batch_read.project_dir(step.repo).name
    at = datetime.datetime.now(datetime.UTC).replace(microsecond=0)
    iso = [(at + datetime.timedelta(seconds=s)).isoformat() for s in (0, 10, 20)]
    tid = _task(step, _owner(step, _of(step, "agent time")[0]))[0] if _of(step, "agent time") else _task(step)[0]
    testing.write_agent(project, "starter", "reviewer", testing.store_rows("starter", iso[:2], agent="reviewer"),
                        "general-purpose", "%s review 1" % n)
    testing.write_agent(project, "starter", "builder", testing.store_rows("starter", iso, agent="builder"),
                        "general-purpose", "%s %s i1" % (n, tid))
    one = measure_batch_read.Request("q", "s", None, at, "claude-opus-5-5", testing.USAGE["input_tokens"], 0, 0,
                                     testing.USAGE["cache_read_input_tokens"], testing.USAGE["output_tokens"])
    step.context["read form spent"] = {"agent time": 20,
                                       "cost": round(5 * measure_cost.cost(one, measure_cost.prices(step.repo)), 6)}


def _made(step, n):
    """What batches_world does not make: the workspace's worktree, the review record, the refused finish."""
    lay = step.context.setdefault("read form ids", _ids(step, n))
    if _of(step, "worktree"):
        tid, name = _task(step, _owner(step, _of(step, "worktree")[0]))
        branch = "%s-%s" % (n, B.ident(step.context["given"]["task"][name]["item"]))
        T.git(step, "worktree", "add", "-q", str(batch_git.trees_dir(step.repo) / ("%s-%s" % (n, tid))), branch)
    if _of(step, "review"):
        item = B.ident(step.context["given"]["task"][_task(step)[1]]["item"])
        head = T.git(step, "rev-parse", n).strip()
        review = batch_findings.Review(
            number=1, batch=n, ident="review/ex.com/prod/ctx/%s/review-1" % n, pull_request=T.URL % 1, head=head,
            range="%s..%s" % (head, head), result="fix-now", verdict="The reviewer's verdict.", findings=[batch_findings.Finding(
                "f1", "Important", "fix now", "the reviewer's finding", item, "src/%s.txt" % item, "What it found.")])
        (batch_plan.folder_of(step.repo, n) / "review-1.md").write_text(batch_findings.render(review))
        T.git(step, "add", "-A")
        T.git(step, "commit", "-q", "-m", "the review of %s" % n)
    for name in _of(step, "refused finish"):
        batch_refusals.count(step.repo, "%s-%s" % (n, _task(step, _owner(step, name))[0]), REASON)
    if _of(step, "agent time") or _of(step, "cost"):
        _spent(step, n)
    return lay


@first("WhenRuns", "`work batch status`")
def monitors(step):
    """`the person monitors the batch b1`: `work batch status --json batch-1` over the world the Givens made."""
    if not mine(step):
        return False
    n = _shape(step)
    _made(step, n)
    done = T.run_batch(step, "status", "--json", n)
    assert done.returncode == 0, (done.stdout, done.stderr)
    world(step)["reply"] = json.loads(done.stdout)["content"]["batch"]


def _found(step, kind, name):
    """The object of the reply that is the thing `name` of the scenario's word `kind`, or None."""
    reply, ident = world(step)["reply"], step.context["read form ids"][name]
    key = KINDS[kind][1]
    held = [reply] if key is None else reply.get(key) or []
    return next((o for o in held if isinstance(o, dict) and o.get("id") == ident), None)


@first("ThenDoes", "conform")
def conforms(step):
    """`the task t1 conforms to the read object form`: the reply's object of the task holds its id, each attribute the
    domain model gives its kind with one of its values, and the ids of what each relation the Givens state of it
    relates it to, under the word a line reads it by."""
    if not mine(step):
        return False
    (kind, name) = parts(step)[0]
    found = _found(step, kind, name)
    assert found is not None, (step.text, world(step)["reply"])
    model = domain_model.load(requested.ROOT).objects.get(KINDS[kind][0])
    for attribute in model.attributes if model else ():
        assert attribute.name in found, (step.text, attribute.name, found)
        assert found[attribute.name] is None or found[attribute.name] in attribute.values, (step.text, found)
    ids = step.context["read form ids"]
    for a, verb, b in world(step)["rows"]:
        if a == name:
            assert ids[b] in found.get(verb, []), (step.text, verb, ids[b], found)
        if b == name:
            assert ids[a] in found.get(INVERSE[verb], []), (step.text, INVERSE[verb], ids[a], found)


@first("ThenPrints", "`work`")
def returns(step):
    """`the batches service returns the task t1`: the reply holds an object that is the task; an agent time the session
    time the transcripts give its task so far, of the task, and a cost what they cost so far, of the batch (r462)."""
    if not mine(step):
        return False
    (kind, name) = parts(step)[-1]
    found = _found(step, kind, name)
    assert found is not None, (step.text, world(step)["reply"])
    spent = step.context.get("read form spent", {})
    if kind == "agent time":
        assert found["seconds"] == spent[kind], (step.text, found)
        assert found["of"] == [step.context["read form ids"][_owner(step, name)]], (step.text, found)
    if kind == "cost":
        assert found["dollars"] == spent[kind], (step.text, found)
        assert found["of"] == [world(step)["reply"]["id"]], (step.text, found)
