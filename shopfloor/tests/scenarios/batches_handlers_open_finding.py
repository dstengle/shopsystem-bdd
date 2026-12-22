"""Handlers of batches' lines of an open question on a review finding (r537, r539, r541, r543, r545, r554, r557, r558, i1820, r571-r573,
i1842;
one on a task: batches_handlers_open_question, whose replies and kept notes these share), first in their keys' chains.
A When of a reply runs `work batch route <batch> --from <operation> --outcome <outcome> --reply <file> --finding f1
--json` over batches_world's batch: an implementer's refused correction asking the scenario's question (r557, r558), or
a settler's reply to it, given as `--open-question` with its task (r537-r545, r571-r573; of a settler that ends with no
outcome or refuses with no reason, the reply the graph's own node run gives, batches_handlers_unsettled's). The finding, f1, is the `fix now` one of
a review recorded on the batch (`reviewed`: `work batch review`, `brief`, the reviewer's reply citing the item,
`reviewed`). A task that has an answer has it from a question settled on it before the When. The Thens read the next
requests, each made by the scenario's own line, the item on the base, and what the settler's node is given (r554)."""
import json
import re
import sys
from pathlib import Path

import batch_plan

B, T, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_batches_world", "shop_world_four"))
MINE = {"r537", "r539", "r541", "r543", "r545", "r557", "r558", "r554", "r571", "r572", "r573"}
CORRECT, SETTLE = "implementers.correct", "settlers.settle"
FINDING = "f1"


def shared():
    """batches_handlers_open_question, loaded after this module: read when a step runs."""
    return next(m for m in list(sys.modules.values())
                if str(getattr(m, "__file__", None)).endswith("/batches_handlers_open_question.py"))


def unsettled():
    """batches_handlers_unsettled, loaded after this module too."""
    return next(m for m in list(sys.modules.values())
                if str(getattr(m, "__file__", None)).endswith("/batches_handlers_unsettled.py"))


def _scenario(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node)


def mine(step):
    found = _scenario(step)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(MINE & set(found.tags))


def world(step):
    return shared().world(step)


def line(step):
    return "batches#%s" % next(t for t in _scenario(step).tags if t in MINE)


def first(template, *terms):
    """`four`, the handler put first in the chain of each key, tried for a scenario of these lines alone."""
    def mark(fn):
        def held(step):
            return fn(step) if mine(step) else False
        for term in terms:
            F.four(template, term, "backlog", "batches")(held)
            chain = F.CHAINS[(template, term)]
            chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "open question", "answer", "review finding", "proposed change", "file", "worktree")
def introduced(step):
    """`an open question o1`, `an answer a1`: what the replies ask and give; `a review finding r1` on `a proposed
    change p1`: made by the review the When records; `a file f1`, `a workspace w1`: the task's own."""


@first("GivenDoes", "correct", "settle")
def requesting(step):
    """The request the When's reply is of: its node is read off the When."""


@first("GivenDoes", "has")
def has(step):
    """`the task t1 has the answer a1`: a question settled on it before the When; `has no answer`: none is; the batch's
    proposed change and the task's worktree are the world's own."""
    if "answer" in step.text:
        world(step)["answered"] = "the answer" in step.text
    elif "proposed change" not in step.text and "worktree" not in step.text:
        return False


@first("GivenDoesNot", "has")
def has_not(step):
    """`the item i2 does not have the task t1`: it has the task batches_world gives it."""


@first("GivenDoes", "cite")
def cites(step):
    """`the review finding r2 cites the item i1`: the reviewer's finding names the item (`- item:`)."""
    world(step)["cited"] = step.names[-1]


@first("GivenDoes", "on")
def on(step):
    """`the review finding r1 is on the proposed change p1`, `the open question o1 is on the review finding r1`: the
    review the When records is of the batch's change, and the node run routed is about its finding."""


@first("GivenDoes", "holds")
def holds(step):
    """`the workspace w1 holds the file f1`: the file the task's branch holds."""
    return None if "the file" in step.text else False


def reviewed(step, batch, item):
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


def built(step):
    """The batch built, and reviewed with f1 on the item the scenario's finding cites (none named: the batch's first
    task's): its name, the plan's task of that item and the item kept in the world."""
    w = world(step)
    step.context.get("given", {}).pop("pull request", None)      # its proposed change is the one the submit opens
    batch = shared().built(step)
    tasks = batch_plan.find(step.repo, batch).tasks
    item = B.ident(w["cited"]) if "cited" in w else tasks[0].item
    w.update(batch=batch, item=item, plan=next(t for t in tasks if t.item == item))
    reviewed(step, batch, item)


def route(step, node, outcome, said, *more):
    """The envelope of `work batch route` of a node run about f1 ended with `outcome`, its reply `said`."""
    reply = T.outside(step) / "agent-reply.json"
    reply.write_text(json.dumps(dict(said, outcome=outcome)))
    done = T.run_batch(step, "route", world(step)["batch"], "--from", node, "--outcome", outcome, "--reply", str(reply),
                       "--finding", FINDING, *more, "--json")
    assert done.stdout, (step.text, done.stderr)
    return json.loads(done.stdout)


def asks(step, question):
    return route(step, CORRECT, "refused", {"report": "I stop.", "reason": "open question", "question": question})


def settles(step, outcome, said, question):
    return route(step, SETTLE, outcome, dict(said, report="I read the item."), "--task", world(step)["plan"].task,
                 "--open-question", question)


@first("WhenHappens", "refuse", "complete", "fail")
def replies(step):
    """The implementer's refused correction asking o1, or the settler's reply to o1, routed."""
    w, q = world(step), shared()
    built(step)
    w["asked"] = q.QUESTION % "o1"
    if "the implementers service" in step.text:
        if w.get("answered"):
            assert settles(step, "done", {"answer": q.ANSWER % "a1"}, q.QUESTION % "o0")["outcome"] == "returned"
        w["response"] = asks(step, w["asked"])
    elif "completes" in step.text:
        w["answer"] = q.ANSWER % "a1"
        w["response"] = settles(step, "done", {"answer": w["answer"]}, w["asked"])
    elif "fails" in step.text:
        w["response"] = settles(step, "failed", {}, w["asked"])
    elif q.PERSON in step.text:
        w["why"] = q.PERSON
        w["response"] = settles(step, "refused", {"reason": q.PERSON}, w["asked"])
    elif unsettled().LOOSE in step.text:
        w["why"] = unsettled().LOOSE
        w["response"] = settles(step, "refused", {"reason": w["why"]}, w["asked"])
    elif any(reason in step.text for reason in unsettled().FINALS):
        given = unsettled().given_by_the_run(next(f for r, f in unsettled().FINALS.items() if r in step.text))
        w["response"] = settles(step, given["outcome"], json.loads(given["text"] or "{}"), w["asked"])
    else:
        w["why"] = q.CHANGE % "p1"
        w["response"] = settles(step, "refused", {"reason": "prior change", "prior_change": w["why"]}, w["asked"])


@first("ThenDoes", "settle")
def settled(step):
    """One request to settle the implementer's own question on the finding, and nothing parked."""
    w = world(step)
    [made] = shared().requests(step)
    want = {"operation": SETTLE, "task": w["plan"].task, "item": w["item"], "review finding": FINDING,
            "branch": w["plan"].branch, "open question": w["asked"], "lines": [line(step)]}
    assert {k: made.get(k) for k in want} == want, (step.text, made)


@first("ThenDoes", "park")
def parks(step):
    """One park of the item the finding cites, its question the implementer's own, with why it was not settled where the
    settler said."""
    w, alone = world(step), (shared().PERSON, unsettled().LOOSE)
    [made] = shared().requests(step)
    why = "" if w.get("why") is None else " (%s%s)" % ("" if w["why"] in alone else "prior change: ", w["why"])
    assert made == {"operation": "batches.park", "batch": w["batch"], "item": B.ident(step.names[0]),
                    "question": w["asked"] + why, "lines": [line(step)]}, (step.text, made)


@first("ThenDoes", "name")
def names(step):
    """The driver names the prior change, or the reason, in the question the item is parked with."""
    [made] = shared().requests(step)
    assert world(step)["why"] in made["question"], (step.text, made)


@first("ThenDoes", "correct")
def corrects(step):
    """One correction of the finding on its item's branch, with the settler's answer and the question it answers."""
    w = world(step)
    [made] = shared().requests(step)
    want = {"operation": CORRECT, "review finding": FINDING, "item": w["item"], "branch": w["plan"].branch,
            "answer": w["answer"], "open question": w["asked"], "lines": [line(step)]}
    assert {k: made.get(k) for k in want} == want, (step.text, made)


@first("ThenDoes", "on", "keep", "has")
def keeps(step):
    """The question and the answer are on the item, kept, and so is the task that has the answer: a second question on
    its item's finding is parked as one of a task that has an answer (r558)."""
    shared()._kept(step)
    if "the task" in step.text:
        [made] = asks(step, shared().QUESTION % "o9")["content"]["requests"]
        assert (made["operation"], made["lines"]) == ("batches.park", ["batches#r558"]), (step.text, made)


@first("WhenRequests", SETTLE)
def settle(step):
    """`the driver settles the open question o1`: the request and the prompt of the settler's node."""
    w, q = world(step), shared()
    built(step)
    w.update(task="t1", other=B.ident("i2"))
    w["before"] = q._untouched(step)
    [made] = asks(step, q.QUESTION % "o1")["content"]["requests"]
    w["request"], w["binding"], w["prompt"] = q.given_settler(step, made)


@first("ThenDoesNot", "change")
def leaves(step):
    """The thing is as it was, and the settler, told of the finding, is granted no tool that writes a file and asked for
    the finding's item alone."""
    assert re.search(r"\breview finding %s\b" % FINDING, world(step)["prompt"]), world(step)["prompt"]
    shared().leaves(step)
