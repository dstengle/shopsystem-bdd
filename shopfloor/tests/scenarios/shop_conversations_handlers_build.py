"""The build of features/shop-conversations.feature (shop-conversations r20, r21, r23-r29, i1874, i1888): the world of a
conversation message whose items a batch is opened for, and the Thens of what the shop did for it.

`prepared` makes the repository batches_world's, with the items the stand-in agent picks: those the scenario names, or
the world's own, `ready` with a line and no go-ahead; an item the batch is said not to hold is as ready and not picked,
so that only the go-ahead given holds it back; where the message asks for no ready item (r29), no more than an idea; the
batch the scenario says is `building` or `in-review`; or, where the opening is refused with no reason named (r27), a
specification with an uncommitted file. LangGraph is missing where the scenario says so (r28); else a stand-in of it is
installed, which stops at its import (`REACHED`): the batch's run is the real `work batch run`, detached, whose graph
ends broken at once, and what it said, kept beside the conversation run, shows that it was started, and on what.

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
from plumbing import layout

W, B, R, T = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_readiness_world",
                                       "shop_batches_world"))
sys.modules["shop_conversation_build"] = sys.modules[__name__]
BATCH = "batch-1"       # the one opened, or the one open already
STARTED = 60            # seconds given to the detached run to end
REACHED = "the stand-in graph library was reached"


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "shop-conversations"
            and "done" in step.context.get("shop conversation", {}))


def prepared(step, w):
    """The environment of the run; where the scenario has items to build, the repository made for it and `w`'s picks."""
    text = " ".join(W.scenario_texts(step))
    lacking, unready = "the presence of `langgraph` is `missing`" in text, "asks for no item" in text
    if not (lacking or unready or re.search(r"\bthe batch b\d", text)):
        return dict(os.environ)
    apart = re.findall(r"the batch b\d+ does not hold the item (i\d+)", text)
    named = [i for i in dict.fromkeys(re.findall(r"\b(?:the|an) item (i\d+)\b", text)) if i not in apart]
    named = named or [T.OWN_START]
    opened = re.search(r"the status of the batch b1 is `([\w-]+)`", text)
    refused = "refuses the request to open the batch" in step.text and not opened
    R.codify(step)
    for name in named + apart:
        B.write_item(step, name, status="idea" if unready else "ready")
    if apart or len(named) > 1:
        T.give_batch_lines(step, named + apart)
    elif not unready:
        R.give_lines(step, named[0], T.SECOND)
    T.prepare(step)
    if opened:
        T.given(step, "batch", "b1")["status"] = opened.group(1)
        step.context["plans"] = {"b2": None}        # never opened, so not made
        T.ensure_batch(step)
    if refused:
        (layout.located(step.repo).spec / "loose.md").write_text("not committed\n", encoding="utf-8")
    w["picks"] = [B.ident(name) for name in named]
    return _library(step, lacking)


def _library(step, lacking):
    """The batches' environment with the interpreter's own LangGraph hidden by a module of its name that holds no graph,
    and a data directory with the grammar tools, which the opening needs, and, unless `lacking`, the stand-in LangGraph
    where `tools install` puts the real one."""
    world, data = T.env(step), T.outside(step) / "library"
    data.mkdir()
    (data / ("%s.py" % graph_library.NAME)).write_text("")
    env = dict(world, PYTHONPATH=str(data), XDG_DATA_HOME=str(data))
    for home in (tools_grammar.gf_home, tools_grammar.rgl_home):
        home(env).parent.mkdir(parents=True, exist_ok=True)
        home(env).symlink_to(home(world))
    if not lacking:
        graph = tools_grammar.gf_home(env).parent / graph_library.home().name / graph_library.NAME / "graph"
        graph.mkdir(parents=True)
        (graph.parent / "__init__.py").write_text("")       # else the module above is found before it
        (graph / "__init__.py").write_text("raise ImportError(%r)\n" % REACHED)
    return env


def runs(step):
    """What each batch run started from a conversation run said."""
    import conversation_build  # here, not above: the vocabulary's audit loads this file beside scripts that may lack it
    return sorted(conversation_runs.folder(step.repo).glob("*/%s" % conversation_build.RUN))


def started(step):
    """The one run started is `work batch run` of the batch: its graph went as far as the stand-in library."""
    path, = runs(step)
    until = time.monotonic() + STARTED
    while REACHED not in path.read_text(encoding="utf-8") and time.monotonic() < until:
        time.sleep(0.1)
    said = path.read_text(encoding="utf-8")
    assert REACHED in said and BATCH in said, said


def then(step):
    if not mine(step):
        return False
    w, text = step.context["shop conversation"], step.text
    content = w["envelope"].content
    answer = content.get("conversation answer", "")
    item = re.search(r"(names?|to) the item (i\d+)", text)
    status = re.search(r"names the status of the item (i\d+)", text)
    if "go-ahead" in text:
        assert backlog_items.find(step.repo, B.ident(item.group(2))).go_ahead == "granted", (text, w["done"].stdout)
    elif "does not open a batch" in text:
        assert not batch_plan.names(step.repo) and not runs(step), text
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
    elif " holds the question " in text and w["picks"]:     # the shop's own, what to do with the items not ready
        assert answer.endswith("?"), content
    elif " holds the question " in text:
        assert answer == sys.modules["shop_conversation"].QUESTION, content
    elif " holds the reason " in text:
        assert "uncommitted changes" in content["reason"] and content["reason"].rstrip(".") in answer, content
        assert not batch_plan.names(step.repo), text
    elif "names `langgraph`" in text:
        assert "%s %s " % (graph_library.NAME, graph_library.VERSION) in answer, content
        assert set(graph_library.NAMES) <= set(content["names"]), content
    elif " the installation " in text:      # the toolchain's own, the command that brings the library
        assert "`%s`" % tools_grammar.install_command() in answer, content
    elif status:
        b = B.ident(status.group(1))
        held = backlog_items.find(step.repo, b).status
        assert held == "idea" and re.search(r"\b%s\b.*\b%s\b" % (b, held), answer), content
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
