"""Handlers of batches' task whose kept change joins a requirement to an operation (r524, i1362, i1779), each taking
only a step of that requirement's scenario (`mine`), first in its key's chain: once batches_world's batch is made, the
running task's branch is given one more commit after the world's, citing its item, that writes a `graph:` line under
the first requirement of the world's capability (`work-queue`), its short sha kept as the kept change's.
The When is batches_handlers_parked's `work batch done` and the Then reads the kept change's short sha in what it
printed."""
import re
import sys
from pathlib import Path

from plumbing import layout

B, T, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_batches_world", "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
REQUIREMENT = "r524"
CAPABILITY = "work-queue"


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and REQUIREMENT in found.tags


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def world(step):
    return step.context.setdefault("joining", {"kept": [], "sha": {}})


@first("GivenK", "requirement")
def given_requirement(step):
    """`a requirement r1`: the first requirement of the world's capability, which the kept change joins."""
    if not mine(step):
        return False


@first("GivenDoes", "has")
def task_has(step):
    """`the task t1 has the kept change k1`: a commit on the task's own branch (`_adding`)."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) != ("task", "commit"):
        return False
    world(step)["kept"].append(n2)


@first("GivenDoes", "join")
def joins(step):
    """`the kept change k1 joins the requirement r1`: its commit writes a `graph:` line under the requirement."""
    if not mine(step):
        return False
    (k1, _), (k2, _) = parts(step)
    if (k1, k2) != ("commit", "requirement"):
        return False


def _joined(text):
    """The capability's text with a `graph:` line under its first requirement's heading."""
    found = re.search(r"(?m)^### \[r\d+\][^\n]*\n", text)
    assert found, text
    return text[:found.end()] + "graph: work-queue.run\n" + text[found.end():]


def _adding(step, name):
    """Once the batch is made: a commit citing the item on the running task's branch for each kept change, each
    joining the capability's first requirement to an operation."""
    kept = step.context.get("joining", {}).get("kept")
    if not kept:
        return
    n = T.batch_name(step, name)
    for found in step.context["given"]["task"].values():
        if found["status"] != "running" or found["batch"] != name:
            continue
        b = B.ident(found["item"])
        tree = T.outside(step) / ("joining-%s" % b)
        T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (n, b))
        cap = layout.located(tree).capability(CAPABILITY)
        for k in kept:
            cap.write_text(_joined(cap.read_text()))
            T.git(step, "add", "-A", cwd=tree)
            T.git(step, "commit", "-q", "-m", "a graph pair by hand\n\nItem: %s" % b, cwd=tree)
            world(step)["sha"][k] = T.git(step, "rev-parse", "--short", "HEAD", cwd=tree).strip()
        T.git(step, "worktree", "remove", "--force", str(tree))


T.AFTER_BATCH.append(_adding)


@first("ThenDoes", "name")
def then_names(step):
    """`the batches service names the kept change k1`: refused, its short sha in what `work batch done` printed; `...
    names `kept change joining a requirement``: the refusal's reason is that text whole, not one that goes on."""
    if not mine(step):
        return False
    kind, name = parts(step)[-1]
    reason = re.search(r"names `([^`]+)`$", step.text)
    if kind != "commit" and reason is None:
        return False
    said = world(step)["sha"][name] if reason is None else ": %s: " % reason.group(1)
    done = step.context["result"]
    assert done.returncode == 1 and said in done.stderr, (step.text, said, done.stdout, done.stderr)
