"""Handlers of batches' lines of an implementer's request refused with an open question, its item parked with that
question (r330-r332, i1373, decision 0193), first in their keys' chains. The When runs `work batch route <batch>
--from implementers.<build|repair|correct> --outcome refused --reply <file> --task <task> | --finding <finding>
--json` over batches_world's batch, the reply the implementer's (`{report, question}`) asking the scenario's open
question; a correction's finding is the first `fix now` finding of a review recorded on the batch (`work batch
review`, `brief`, the reviewer's reply citing the item, `reviewed`). The Then reads the next request: the park of the
item with the implementer's own question, made by the scenario's own line."""
import json
import sys
from pathlib import Path

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
LINES = {"g330": "batches#r330", "g331": "batches#r331", "g332": "batches#r332"}
NODES = {"build": "implementers.build", "repair": "implementers.repair", "correct": "implementers.correct"}
QUESTION = "Which of the two step forms does the line mean, %s?"


def _scenario(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node)


def mine(step):
    found = _scenario(step)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(set(LINES) & set(found.tags))


def world(step):
    return step.context.setdefault("route park", {})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenDoes", "build")
@first("GivenDoes", "repair")
@first("GivenDoes", "correct")
def requesting(step):
    """`the driver builds (repairs) the task t1`, `the driver corrects the review finding r2`: the request the When's
    refusal is on, its graph node the implementer's operation."""
    if not mine(step):
        return False
    world(step)["node"] = NODES[step.term]


@first("GivenK", "open question")
@first("GivenK", "review finding")
def introduced(step):
    """`a review finding r2`: made by the review the When records; `an open question o1`: the When's reply asks it."""
    if not mine(step):
        return False


@first("GivenDoes", "cite")
def cites(step):
    """`the review finding r2 cites the item i1`: the reviewer's finding names the item (`- item:`)."""
    if not mine(step):
        return False
    world(step)["cited"] = step.names[-1]


def _reviewed(step, batch, item):
    """The batch submitted and reviewed, the reviewer's one `fix now` finding, f1, citing the item."""
    for command in ("review", "brief"):
        done = T.run_batch(step, command, batch)
        assert done.returncode == 0, (command, done.stdout, done.stderr)
    brief = step.repo / done.stdout.strip().splitlines()[-1]
    path = next(line[len("Findings file: "):] for line in brief.read_text(encoding="utf-8").splitlines()
                if line.startswith("Findings file: "))
    (step.repo / path).write_text(
        "## Verdict\n\nThe reviewer's verdict.\n\n## Findings\n\n### Important fix now: the reviewer's finding\n"
        "- item: %s\n- where: src/%s.txt\nWhat the reviewer found.\n" % (item, item), encoding="utf-8")
    done = T.run_batch(step, "reviewed", batch)
    assert done.returncode == 0, ("reviewed", done.stdout, done.stderr)


@first("WhenHappens", "refuse")
def refuses(step):
    """`the implementers service refuses the request to build the task t1 with an open question o1`: `work batch route`
    of the refused request, the implementer's reply asking the question."""
    if not mine(step):
        return False
    step.context.setdefault("given", {})
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="in-batch")
        step.context["given"].setdefault("item", {}).setdefault(name, {})
    T.prepare(step)
    T.ensure_batch(step)
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    asked = QUESTION % step.names[-1]
    reply = T.outside(step) / "implementer-reply.json"
    reply.write_text(json.dumps({"report": "", "question": asked}))
    node = world(step)["node"]
    if node == "implementers.correct":
        _reviewed(step, batch, B.ident(world(step)["cited"]))
        about = ["--finding", "f1"]
    else:
        about = ["--task", T.task_id(step, step.names[0])]
    done = T.run_batch(step, "route", batch, "--from", node, "--outcome", "refused", "--reply", str(reply), *about,
                       "--json")
    world(step).update(response=json.loads(done.stdout), batch=batch, asked=asked)


@first("ThenDoes", "park")
def parks(step):
    """`the driver parks the item i1 with the open question o1`: the route returned one park of the item in the batch
    with the implementer's own question, made by the scenario's own line, and no other request."""
    if not mine(step):
        return False
    w = world(step)
    found = w["response"]
    assert found["outcome"] == "returned", (step.text, found)
    line = next(LINES[t] for t in _scenario(step).tags if t in LINES)
    item = B.ident(step.names[0])
    assert found["content"]["requests"] == [{"operation": "batches.park", "batch": w["batch"], "item": item,
                                             "question": w["asked"], "lines": [line]}], (step.text, found)
