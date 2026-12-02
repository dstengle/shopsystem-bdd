"""Handlers of a batch advanced by its driver (batches r211-r218, b1002): over batches_world's batch, `work batch
advance <batch> --json` run, and the batch step it returns read off the envelope's content by batches_handlers_next's
Thens (the run marks the scenario `polling`, as a poll does)."""
import json
import re
import sys

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")


def advancing(step):
    return " advances the batch " in " ".join(W.scenario_texts(step))


@four("WhenRuns", "`work batch advance`", *BOTH)
def batch_advance(step):
    """`work batch advance` on the batch: a scenario of an item that breaks is `[batch] tests` that fail naming its
    scenario test (batches_handlers_next's `failing_suite`), and each running task is given its worktree on its
    branch, as `work batch resume` leaves it."""
    step.context["polling"] = step.context["advancing"] = True
    failing = step.context.get("failing")
    if failing:
        step.context["delivery"] = _next().failing_suite(step, failing)
    step.context["item_tasks"] = [n for n, f in step.context.get("given", {}).get("task", {}).items() if "item" in f]
    reviewing = [n for n, f in step.context.get("given", {}).get("batch", {}).items() if f.get("status") == "in-review"]
    for name in reviewing:          # submitted below, by the batch's own command, which opens its pull request
        step.context["given"]["batch"][name]["status"] = "building"
        for pr in [p for p, f in step.context["given"].get("pull request", {}).items() if f.get("batch") == name]:
            del step.context["given"]["pull request"][pr]
    T.prepare(step)
    T.ensure_batch(step)
    T.batch_git.trees_dir(step.repo)
    batch = next(n for n in step.names if n in step.context["given"]["batch"])
    for name, found in step.context["given"]["task"].items():
        if found["status"] == "running":
            n = T.batch_name(step, found["batch"])
            tree = step.repo / ".shop" / "worktrees" / ("%s-%s" % (n, T.task_id(step, name)))
            T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (n, B.ident(found["item"])))
    for name in reviewing:
        _module("batches_handlers_advance_review").submitted(step, name)
    done = T.run_batch(step, "advance", T.batch_name(step, batch), "--json")
    step.context["polled"] = json.loads(done.stdout) if done.returncode == 0 else None


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _module(stem):
    """A handler module of the glob, by its file's stem."""
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/%s.py" % stem))


def _next():
    return _module("batches_handlers_next")


@first("GivenK_A", "task")
def outcome_running(step):
    """`the status of the task t3 is `running`` after `no task of the batch b1 whose status is `running` exists`: under
    an advance, a task the advance's resume makes running, so `pending` before it."""
    denied = {status for _, status in step.context.get("no_task", ())}
    if not advancing(step) or step.text.startswith("no ") or B.bare(step.values[0]) != "running" or (
            "running" not in denied):
        return False
    T.given(step, "task", step.names[0])["status"] = "pending"


def advanced_world(step):
    """Under an advance, before the batch is made: a task the batch has with no item given is the task of an item
    of the same status the scenario gives (its plan's task, `task_ids`), so that each item has one task; an item of a
    pending or running task no kept change cites is unbuilt; a pending task the advance does not return is the task of
    a parked item (batches_handlers_next's `PARKED`), which the advance's resume leaves pending."""
    if not step.context.get("advancing"):
        return
    text = " ".join(W.scenario_texts(step))
    tasks, items = step.context["given"]["task"], step.context["given"]["item"]
    owned = [n for n, f in tasks.items() if f.get("item") in items and n in step.context.get("item_tasks", ())]
    seen = set()
    for k, name in enumerate(owned):     # a second task of an item: the task of an item of its own, on its branch
        if tasks[name]["item"] in seen:
            item = "i8%d" % k
            B.write_item(step, item, title="an item of the task %s" % name, status="in-batch")
            items[item] = {"batch": tasks[name]["batch"]}
            tasks[name]["item"] = item
        seen.add(tasks[name]["item"])
    for name in [n for n in tasks if n not in owned]:
        match = next((o for o in owned if tasks[o]["status"] == tasks[name]["status"]
                      and o not in step.context.get("aliased", set())), None)
        if match is None:
            continue
        step.context.setdefault("aliased", set()).add(match)
        step.context.setdefault("task_ids", {})[name] = T.task_id(step, match)
        del tasks[name]
    for name, found in items.items():
        cited = re.search(r"\bthe kept change [a-z]+\d+ cites the item %s\b" % name, text)
        if not cited and any(t["item"] == name and t["status"] in ("pending", "running") for t in tasks.values()):
            found["unbuilt"] = True
    if "is `build task`" in text:
        for name in re.findall(r"\bdoes not return the task ([a-z]+\d+)\b", text):
            found = tasks.get(name)
            if found and found["status"] == "pending":
                B.write_item(step, _next().PARKED, title="an item parked in the batch", status="needs-input")
                items.setdefault(_next().PARKED, {"batch": found["batch"]})
                found["item"] = _next().PARKED


T.BEFORE_BATCH.insert(0, advanced_world)


@first("ThenPrints", "`work`")
def returns_item_scenario(step):
    """`the batches service returns the scenario s1` of an item: the item's scenario test among the step's failed
    tests, the ids the refused `work batch done` named."""
    kind, name = parts(step)[-1]
    if kind != "scenario" or not step.context.get("advancing") or name not in step.context.get("scenario_of", {}):
        return False
    content = _next()._step(step)
    title = step.context["item_fields"][step.context["scenario_of"][name]]["title"]
    test = "tests/scenarios/test_work_queue.py::%s" % _next().batch_broken.test_name(title)
    assert test in (content.get("failed tests") or ()), (step.text, content)


def _subjects(step):
    """The subjects of the commits the When made on the base branch."""
    return T.git(step, "log", "--format=%s", "%s..HEAD" % step.context["head"]).splitlines()


@four("ThenDoes", "resume", *BOTH)
def resumes(step):
    """`the batches service resumes the batch b1`: a commit of `work batch resume` of the batch, its tasks running."""
    batch = T.batch_name(step, step.names[-1])
    assert any(s.startswith("work batch resume: %s " % batch) for s in _subjects(step)), (step.text, _subjects(step), step.context["polled"])


@four("ThenDoes", "submit", *BOTH)
def submits(step):
    """`the batches service submits the batch b1`: a commit of `work batch review` taking the batch in-review."""
    batch = T.batch_name(step, step.names[-1])
    assert any(s.startswith("work batch review: %s -> in-review " % batch) for s in _subjects(step)), (
        step.text, _subjects(step), step.context["polled"])


@first("GivenDoes", "fail")
def none_breaks(step):
    """`no scenario of the item i1 breaks in the workspace w1`, `no scenario breaks in a workspace of the batch b1`:
    under an advance, the world's tests pass, as they do unless a Given breaks one."""
    if not (advancing(step) and step.text.startswith("no scenario ")):
        return False
