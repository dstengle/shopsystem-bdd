"""The build of features/shop-conversations.feature (shop-conversations r20, r21, r23-r27, i1874): the world of a
conversation message whose items a batch is opened for, and the Thens of what the shop did for it.

`prepared` makes the repository batches_world's, with the items the stand-in agent picks: those the scenario names, or
the world's own, `ready` with a line and no go-ahead; an item the batch is said not to hold is as ready and not picked,
so that only the go-ahead given holds it back; the batch the scenario says is `building` or `in-review`; or, where the
opening is refused with no reason named (r27), an item that is no more than an idea. The batch's run is the real `work
batch run`, detached, with LangGraph missing, so that it ends refused at once and no graph runs: what it said, kept
beside the conversation run, shows that it was started, and on what.

In r25 and r26 the batch the answer holds is worded b2, the one asked to be opened, which never comes to be: the line's
`the batch` is the one already open, as its title says, and that one is looked for."""
import os
import re
import sys
import time

import backlog_items
import batch_plan
import conversation_runs
import graph_library
import tools_grammar

W, B, R, T = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_readiness_world",
                                       "shop_batches_world"))
sys.modules["shop_conversation_build"] = sys.modules[__name__]
BATCH = "batch-1"       # the one opened, or the one open already
STARTED = 60            # seconds given to the detached run to end


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "shop-conversations"
            and "done" in step.context.get("shop conversation", {}))


def prepared(step, w):
    """The environment of the run; where the scenario opens a batch, the repository made for it and `w`'s picks."""
    text = " ".join(W.scenario_texts(step))
    if not re.search(r"\bthe batch b\d", text):
        return dict(os.environ)
    apart = re.findall(r"the batch b\d+ does not hold the item (i\d+)", text)
    named = [i for i in dict.fromkeys(re.findall(r"\bthe item (i\d+)\b", text)) if i not in apart] or [T.OWN_START]
    opened = re.search(r"the status of the batch b1 is `([\w-]+)`", text)
    refused = "refuses the request to open the batch" in step.text and not opened
    R.codify(step)
    for name in named + apart:
        B.write_item(step, name, status="idea" if refused else "ready")
    if apart or len(named) > 1:
        T.give_batch_lines(step, named + apart)
    elif not refused:
        R.give_lines(step, named[0], T.SECOND)
    T.prepare(step)
    if opened:
        T.given(step, "batch", "b1")["status"] = opened.group(1)
        step.context["plans"] = {"b2": None}        # never opened, so not made
        T.ensure_batch(step)
    w["picks"] = [B.ident(name) for name in named]
    return _without_library(step)


def _without_library(step):
    """The batches' environment, with no LangGraph found: a module of its name that holds no graph, and a data
    directory with the grammar tools alone, which the opening needs."""
    world, lacking = T.env(step), T.outside(step) / "lacking"
    lacking.mkdir()
    (lacking / ("%s.py" % graph_library.NAME)).write_text("")
    env = dict(world, PYTHONPATH=str(lacking), XDG_DATA_HOME=str(lacking))
    for home in (tools_grammar.gf_home, tools_grammar.rgl_home):
        home(env).parent.mkdir(parents=True, exist_ok=True)
        home(env).symlink_to(home(world))
    return env


def runs(step):
    """What each batch run started from a conversation run said."""
    import conversation_build  # here, not above: the vocabulary's audit loads this file beside scripts that may lack it
    return sorted(conversation_runs.folder(step.repo).glob("*/%s" % conversation_build.RUN))


def started(step):
    """The one run started is `work batch run` of the batch: it refused, for want of the library no other step needs."""
    path, = runs(step)
    until = time.monotonic() + STARTED
    while graph_library.MISSING not in path.read_text(encoding="utf-8") and time.monotonic() < until:
        time.sleep(0.1)
    said = path.read_text(encoding="utf-8")
    assert graph_library.MISSING in said, said


def then(step):
    if not mine(step):
        return False
    w, text = step.context["shop conversation"], step.text
    content = w["envelope"].content
    answer = content.get("conversation answer", "")
    item = re.search(r"(names?|to) the item (i\d+)", text)
    if "go-ahead" in text:
        assert backlog_items.find(step.repo, B.ident(item.group(2))).go_ahead == "granted", (text, w["done"].stdout)
    elif "does not open a batch" in text:
        assert not batch_plan.names(step.repo), text
    elif " opens the batch " in text:
        batch = batch_plan.find(step.repo, BATCH)
        assert batch.status == "building" and [t.item for t in batch.tasks] == w["picks"], (batch, w["done"].stdout)
    elif "does not start the run" in text:
        assert not runs(step), text
    elif " starts the run of the batch " in text:
        started(step)
    elif " holds the batch " in text:
        assert content["batch"] == BATCH and BATCH in answer, content
        assert batch_plan.names(step.repo) == [BATCH], text
    elif " holds the question " in text:
        assert answer == sys.modules["shop_conversation"].QUESTION, content
    elif " holds the reason " in text:
        assert "no item is ready" in content["reason"] and content["reason"].rstrip(".") in answer, content
        assert not batch_plan.names(step.repo), text
    elif item and "does not name" in text:
        b = B.ident(item.group(2))
        assert "item:%s" % b not in content["names"] and not re.search(r"\b%s\b" % b, answer), content
    elif item:
        b = B.ident(item.group(2))
        assert "item:%s" % b in content["names"] and re.search(r"\b%s\b" % b, answer), content
    else:
        return False
    return None


for _template in ("ThenDoes", "ThenDoesNot", "ThenExitsOk", "ThenPrints", "ThenK_A", "ThenCompletes", "ThenRequests"):
    W.local(_template)(then)
