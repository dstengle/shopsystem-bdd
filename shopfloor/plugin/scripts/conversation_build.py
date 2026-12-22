"""The build node of the shop's conversation graph (shop-conversations r20, r23-r27, i1874, decision 0221): the items
the shop agent picked for a conversation message are each given their go-ahead, since an opening takes only items that
have it, then a batch is opened and its run started, detached (`built`). The shop does this itself, in the conversation
run's own process: no agent of the graph runs a batch command, and nothing here waits for, drives, reviews or merges a
batch.

`built` gives the conversation answer with the batch it is about and what it names. A batch opened is answered with the
items it holds, which are every ready item with a go-ahead and not only those picked; a picked one it does not hold is
said, with why. A batch being built or in review already is answered in place of a new one (r25, r26), and any other
refusal, or an opening that keeps no item, with its reason (r27); none of these starts a run. The output of the run is
kept beside the conversation run (`RUN`)."""
import subprocess
import sys
from pathlib import Path

import backlog_items
import batch_start
from backlog_go_ahead import set_go_ahead
from batch_plan import BESIDE
from plumbing import plugin_home
from plumbing.shop_refused import Refused

RUN = "batch-run.txt"


def built(root, names, kept):
    """The content of the response to a message that builds the items `names`, `kept` the folder of its conversation
    run: the conversation answer, the batch it holds, the reason it holds, and the items it names."""
    granted = []
    try:
        for name in names:
            granted.append(set_go_ahead(root, name, "granted").name)
        batch, pick = batch_start.start(root)
    except Refused as why:
        return _refused(why, granted)
    if batch is None:
        why = "; ".join(batch_start.said(root, None, pick).splitlines()[1:]) or "no item can be built"
        return _unopened(why, granted)
    start_run(root, batch.name, kept)
    held = [task.item for task in batch.tasks]
    said = ["I opened %s and started its run, which goes on by itself. It builds:" % batch.name]
    said += ["- %s" % backlog_items.label(backlog_items.find(root, name)) for name in held]
    missing = [name for name in granted if name not in held]
    said += ["", "Not in it, though it has its go-ahead:"] if missing else []
    said += ["- %s: %s" % (backlog_items.label(backlog_items.find(root, name)), _why(root, name, pick))
             for name in missing]
    return {"conversation answer": "\n".join(said), "batch": batch.name, "names": ["item:%s" % name for name in held]}


def start_run(root, batch, kept):
    """The run of the batch started in a session of its own, so that it outlives this process, and never waited on."""
    root = Path(root).resolve()
    argv = [sys.executable, str(plugin_home.script("work")), "--root", str(root), "batch", "run", batch, "--json"]
    with (Path(kept) / RUN).open("w", encoding="utf-8") as out:
        return subprocess.Popen(argv, cwd=root, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT,
                                start_new_session=True)


def _why(root, name, pick):
    """Why the opening did not take an item: what the pick says of it, else its status."""
    said = {item.name: reasons for item, reasons in [*pick.returned, *pick.left_out]}
    return "; ".join(said.get(name) or ["it is %s" % backlog_items.find(root, name).status])


def _go_aheads(granted):
    return " %s has its go-ahead, for a later batch." % ", ".join(granted) if granted else ""


def _refused(why, granted):
    """The answer to a refused go-ahead or opening: the batch already open where that is why, else the reason."""
    beside = [name.split(":", 1)[1] for name in why.names if name.startswith("batch:")]
    if why.reason not in BESIDE.values() or not beside:
        return _unopened(str(why), granted)
    status = next(status for status, reason in BESIDE.items() if reason == why.reason)
    return {"conversation answer": "%s is %s, and one batch is built at a time, so I started none.%s" % (
        beside[0], {"building": "being built", "in-review": "in review"}[status], _go_aheads(granted)),
        "batch": beside[0], "reason": why.reason}


def _unopened(why, granted):
    return {"conversation answer": "I started no batch: %s.%s" % (why.rstrip("."), _go_aheads(granted)), "reason": why}
