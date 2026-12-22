"""Handlers of batches' lines of an open question on a task (r536, r538, r540, r542, r544, r546-r551, i1815), first in
their keys' chains. A When of a reply runs `work batch route <batch> --from <operation> --outcome <outcome> --reply
<file> --task <task> --json` over batches_world's batch: an implementer's refusal asking the scenario's question
(r548-r551), or a settler's reply to it, given as `--open-question` (r536-r544). A task that has an answer has it as the
shop gives it: a question settled on it, routed before the When. The Thens read the next requests, each made by the
scenario's own line, and the item on the base.

No agent runs. What a settler is held to is what its node gives it: the item changed as `work line` changes it and
the command its prompt names for that item run for real (r546); and, for what it leaves alone (r547), the tools its
node binding grants and its definition declares, the item its prompt names, and the other item, the specification and
the task's file as they were."""
import json
import re
import sys
from pathlib import Path

import backlog_items
import langgraph_nodes
import langgraph_target
from plumbing import layout, plugin_home

B, T, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_batches_world", "shop_world_four"))
MINE = {"r536", "r538", "r540", "r542", "r544", "r546", "r547", "r548", "r549", "r550", "r551"}
QUESTION = "Which of the two step forms does the line mean, %s?"
ANSWER = "The first of them, %s."
CHANGE = "The checker of the base reads the item being built, %s."
PERSON = "answer for the person to give"
SETTLE = "settlers.settle"


def _scenario(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node)


def mine(step):
    found = _scenario(step)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(MINE & set(found.tags))


def world(step):
    return step.context.setdefault("settle", {})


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


def line(step):
    return "batches#%s" % next(t for t in _scenario(step).tags if t in MINE)


@first("GivenK", "open question", "answer", "file", "worktree")
def introduced(step):
    """`an open question o1`, `an answer a1`: what the replies ask and give; `a file f1`, `a workspace w1`: the task's,
    which batches_world builds."""


@first("GivenDoes", "build", "repair", "settle")
def requesting(step):
    """The request the When's reply is of: its node is read off the When."""


@first("GivenDoes", "has")
def has(step):
    """`the task t1 has the answer a1`: a question settled on it before the When; `has no answer`: none is; the task's
    worktree is its own."""
    if "answer" not in step.text and "worktree" not in step.text:
        return False
    world(step)["answered"] = "the answer" in step.text


@first("GivenDoesNot", "has")
def has_not(step):
    """`the item i2 does not have the task t1`: it has the task batches_world gives it."""


@first("GivenDoes", "on")
def on_the_task(step):
    """`the open question o1 is on the task t1`: the task the node run was about."""


@first("GivenDoes", "holds")
def holds(step):
    """`the workspace w1 holds the file f1`: the file the task's branch holds."""
    return None if "the file" in step.text else False


def built(step):
    """The batch built with every item the scenario names in it: its name."""
    step.context.setdefault("given", {})
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="in-batch")
        step.context["given"].setdefault("item", {}).setdefault(name, {})
    T.prepare(step)
    T.ensure_batch(step)
    return T.batch_name(step, next(iter(step.context["given"]["batch"])))


def route(step, node, outcome, said, *more):
    """The envelope of `work batch route` of a node run of the scenario's task ended with `outcome`, its reply
    `said`."""
    reply = T.outside(step) / "agent-reply.json"
    reply.write_text(json.dumps(dict(said, outcome=outcome)))
    done = T.run_batch(step, "route", world(step)["batch"], "--from", node, "--outcome", outcome, "--reply", str(reply),
                       "--task", T.task_id(step, world(step)["task"]), *more, "--json")
    assert done.stdout, (step.text, done.stderr)
    return json.loads(done.stdout)


def asks(step, node, question):
    return route(step, node, "refused", {"report": "I stop.", "reason": "open question", "question": question})


def settles(step, outcome, said, question):
    return route(step, SETTLE, outcome, dict(said, report="I read the item."), "--open-question", question)


@first("WhenHappens", "refuse", "complete", "fail")
def replies(step):
    """The implementer's refusal asking o1, or the settler's reply to o1, routed."""
    w = world(step)
    batch = built(step)
    task = next(iter(step.context["given"]["task"]))
    w.update(batch=batch, task=task, item=B.ident(step.context["given"]["task"][task]["item"]))
    name = next((n for n in re.findall(r"\b(o\d+)\b", step.text)), "o1")
    w["asked"] = QUESTION % name
    if "the implementers service" in step.text:
        if w.get("answered"):
            assert settles(step, "done", {"answer": ANSWER % "a1"}, QUESTION % "o0")["outcome"] == "returned"
        node = "implementers.%s" % re.search(r"request to (\w+) the task", step.text).group(1)
        w["response"] = asks(step, node, w["asked"])
    elif "completes" in step.text:
        w["answer"] = ANSWER % "a1"
        w["response"] = settles(step, "done", {"answer": w["answer"]}, w["asked"])
    elif "fails" in step.text:
        w["response"] = settles(step, "failed", {}, w["asked"])
    elif PERSON in step.text:
        w["why"] = PERSON
        w["response"] = settles(step, "refused", {"reason": PERSON}, w["asked"])
    else:
        w["why"] = CHANGE % "p1"
        w["response"] = settles(step, "refused", {"reason": "prior change", "prior_change": w["why"]}, w["asked"])


def requests(step):
    found = world(step)["response"]
    assert found["outcome"] == "returned", (step.text, found)
    return found["content"]["requests"]


@first("ThenDoes", "settle")
def settled(step):
    """One request to settle the implementer's own question on the task, and nothing parked."""
    w = world(step)
    [made] = requests(step)
    want = {"operation": SETTLE, "task": T.task_id(step, w["task"]), "item": w["item"], "open question": w["asked"],
            "lines": [line(step)]}
    assert {k: made.get(k) for k in want} == want, (step.text, made)


@first("ThenDoes", "park")
def parks(step):
    """One park of the item, its question the implementer's own, with why it was not settled where the settler said."""
    w = world(step)
    [made] = requests(step)
    why = {None: "", PERSON: " (%s)" % PERSON}.get(w.get("why"), " (prior change: %s)" % w.get("why"))
    assert made == {"operation": "batches.park", "batch": w["batch"], "item": B.ident(step.names[0]),
                    "question": w["asked"] + why, "lines": [line(step)]}, (step.text, made)


@first("ThenDoes", "name")
def names(step):
    """The driver names the prior change, or the reason, in the question the item is parked with."""
    assert world(step)["why"] in requests(step)[0]["question"], (step.text, requests(step))


@first("ThenDoes", "repair")
def repairs(step):
    """One repair of the task on its own branch, with the settler's answer and the question it answers."""
    w = world(step)
    [made] = requests(step)
    want = {"operation": "implementers.repair", "task": T.task_id(step, w["task"]), "answer": w["answer"],
            "branch": T.task_row(step, w["task"])[1], "open question": w["asked"], "lines": [line(step)]}
    assert {k: made.get(k) for k in want} == want, (step.text, made)


def _kept(step):
    """r544: the item on the base, committed, still in its batch, its notes holding the question with the answer."""
    w = world(step)
    assert w["response"]["outcome"] == "returned", (step.text, w["response"])
    item = backlog_items.find(step.repo, w["item"])
    held = [x for x in item.sections.get("Notes", "").splitlines() if w["asked"] in x and w["answer"] in x]
    assert len(held) == 1 and item.status == "in-batch", (step.text, item.sections, item.status)
    assert T.git(step, "status", "--porcelain", "--", backlog_items.rel_of(step.repo, w["item"])) == "", step.text


@first("ThenDoes", "on")
def on_the_item(step):
    """`the open question o1 is on the item i1`, `the answer a1 is on the item i1`."""
    _kept(step)


@first("ThenDoes", "keep", "has")
def keeps(step):
    """The question, the answer and the task that has it are kept: a second question on the task is not settled."""
    _kept(step)
    if "the task" in step.text:
        [made] = asks(step, "implementers.repair", QUESTION % "o9")["content"]["requests"]
        assert made["operation"] == "batches.park", (step.text, made)


def settling(step, asked):
    """What the settler of a question on the scenario's task is given."""
    return given_settler(step, asks(step, "implementers.build", asked)["content"]["requests"][0])


def given_settler(step, made):
    """(the settle request `made`, its node binding, the prompt its node gives the settler)."""
    assert made["operation"] == SETTLE, (step.text, made)
    binding = langgraph_target.contract(plugin_home.PLACE)["nodes"][SETTLE]
    node = {"operation": SETTLE, "grants": langgraph_target.grants(binding),
            "role": langgraph_target.agent_role(binding)}
    return made, binding, langgraph_nodes.prompt(node, made, None)


@first("WhenHappens", "change")
def changes(step):
    """`the settlers service changes the item i1`: its lines changed on the base as `work line` changes them, then the
    amendment its prompt asks of a settler that changed the item run."""
    w = world(step)
    batch, name = built(step), step.names[-1]
    task = next(t for t, f in step.context["given"]["task"].items() if f["item"] == name)
    w.update(batch=batch, task=task, item=B.ident(name))
    _, _, prompt = settling(step, QUESTION % "o1")
    asked = re.search(r"amend it once you changed it: `\S+ work --root \S+ (batch amend \S+)`", prompt)
    assert asked, prompt
    next(m for m in list(sys.modules.values()) if getattr(m, "__file__", None) and str(m.__file__).endswith(
        "/batches_handlers_amend.py"))._change(step, name)
    done = T.run_batch(step, *asked.group(1).split()[1:])
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)


@first("ThenDoes", "amend")
def amends(step):
    """The task's branch holds each changed line, in a commit citing the item."""
    branch = T.task_row(step, world(step)["task"])[1]
    assert step.context["amended"], step.text
    for capability, rid, text in step.context["amended"]:
        rel = layout.located(step.repo).relative(layout.located(step.repo).capability(capability))
        spec = T.git(step, "show", "%s:%s" % (branch, rel))
        assert re.search(r"(?m)^### \[%s\] .*\n%s$" % (rid, re.escape(text)), spec), (step.text, spec)
    said = T.git(step, "log", "-1", "--format=%B", branch)
    assert "amended" in said and "Item: %s" % world(step)["item"] in said, (step.text, said)


def _untouched(step):
    """What a settler leaves alone, as it is now: the other item, the specification and the task's file."""
    lay, w = layout.located(step.repo), world(step)
    branch = T.task_row(step, w["task"])[1]
    return {"item": (step.repo / backlog_items.rel_of(step.repo, w["other"])).read_bytes(),
            "specification": {str(p): p.read_bytes() for p in sorted(lay.spec.rglob("*")) if p.is_file()},
            "file": T.git(step, "show", "%s:src/%s.txt" % (branch, w["item"]))}


@first("WhenRequests", SETTLE)
def settle(step):
    """`the driver settles the open question o1`: the request and the prompt of the settler's node."""
    w = world(step)
    w.update(batch=built(step), task="t1", item=B.ident("i1"), other=B.ident("i2"))
    w["before"] = _untouched(step)
    w["request"], w["binding"], w["prompt"] = settling(step, QUESTION % "o1")


@first("ThenDoesNot", "change")
def leaves(step):
    """The thing is as it was; the settler is granted and declares no tool that edits or writes a file, and is asked
    for its own item alone."""
    w = world(step)
    kind = next(k for k in ("item", "specification", "file") if " %s" % k in step.text.split("change", 1)[1])
    assert _untouched(step)[kind] == w["before"][kind], step.text
    definition = (plugin_home.AGENTS / ("%s.md" % w["binding"]["agent"])).read_text()
    tools = re.search(r"(?m)^tools: (.*)$", definition).group(1).split(", ")
    assert not {"Edit", "Write", "NotebookEdit"} & set(tools + w["binding"]["allowed_tools"]), (step.text, tools)
    assert w["request"]["item"] == w["item"] and not re.search(r"\b%s\b" % w["other"], w["prompt"]), w["prompt"]
    told = {"item": "Change no other item", "specification": "nothing under `<spec>/`",
            "file": "no file in the task's workspace"}[kind]
    assert told in definition and "change no other item, no specification and no file of the workspace" in w["prompt"]
