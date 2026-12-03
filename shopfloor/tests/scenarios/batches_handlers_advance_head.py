"""Handlers of a batch advanced in review and its branch's head (batches r219-r222, b1005): over the world of
batches_handlers_advance_review, the head of a batch is its branch's newest commit, and a review brief is for the head
its `Head:` line names. A brief for the head is written by `work batch brief` after the world's submit; a reply that
follows it is saved at its findings file after it. No brief for the head: after the brief and a reply saved at its
findings file, a commit made on the batch's branch and pushed, so the brief and its reply are of the branch's old head.
No findings file holds a reply that follows the brief: a pr-reviewer dispatch naming the brief that is still running,
and one that finished but started before the brief was written, kept in a store of the scenario's own."""
import datetime
import json
import re
import sys
from pathlib import Path

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
parts = F.parts
STALE = "## Verdict\n\nThe reviewer's verdict.\n\n## Findings\n\nNone.\n"


def _module(stem):
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/%s.py" % stem))


def advancing(step):
    return _module("batches_handlers_advance").advancing(step)


def first(template, term):
    return _module("batches_handlers_advance").first(template, term)


def store(step):
    """The scenario's own store of Claude Code's transcripts, given to every run (`CLAUDE_CONFIG_DIR`), never the
    person's: its project directory of the repository is measure_batch_read's `project_dir` under it."""
    where = T.outside(step) / "store"
    step.context.setdefault("env", {})["CLAUDE_CONFIG_DIR"] = str(where)
    return where


@first("GivenDoes", "has")
def has_head(step):
    """`the batch b1 has the head h1`: its branch's newest commit, which the world's submit pushes."""
    if not advancing(step) or [k for k, _ in parts(step)] != ["batch", "head"]:
        return False
    store(step)


@first("GivenDoes", "for")
def brief_for_head(step):
    """`the review brief r3 is for the head h1`: the brief `work batch brief` writes after the world's submit; `no
    review brief is for the head h1`: that brief and a reply to it, then the branch moved (`moved`)."""
    if not advancing(step):
        return False
    step.context["briefed"] = True
    if step.text.startswith("no "):
        step.context["moved"] = True


@first("GivenDoes", "holds")
def folder_holds(step):
    """`the review folder r1 holds the review brief r2`: the brief written after the world's submit; `no findings
    file in the review folder r1 holds a reply that follows the review brief r2`: dispatches that give no reply
    that follows it (`unfollowed`)."""
    if not advancing(step):
        return False
    kinds = [k for k, _ in parts(step)]
    if step.text.startswith("no findings file in "):
        step.context["briefed"] = step.context["unfollowed"] = True
    elif kinds == ["review folder", "review brief"]:
        step.context["briefed"] = True
    else:
        return False


@first("GivenDoes", "follow")
def reply_follows(step):
    """`the reply r4 follows the review brief r3`: the reply is saved at the brief's findings file after the brief is
    written, as the world's submit does."""
    if not advancing(step) or [k for k, _ in parts(step)] != ["reply", "review brief"]:
        return False
    step.context["replied"] = True


def _dispatch(step, agent, brief, started, finished):
    """A pr-reviewer transcript in the scenario's store whose prompt names `brief`, started at `started`: its reply
    given and its meta `finished`, else still running a tool."""
    where = store(step) / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(step.repo.resolve())) / "s-1" / "subagents"
    where.mkdir(parents=True, exist_ok=True)
    at = started.isoformat().replace("+00:00", "Z")
    last = ({"type": "text", "text": STALE} if finished else
            {"type": "tool_use", "id": "t-%s" % agent, "name": "Bash", "input": {"command": "true"}})
    rows = [{"type": "user", "agentId": agent, "sessionId": "s-1", "timestamp": at,
             "message": {"role": "user", "content": "Review the batch: %s" % brief}},
            {"type": "assistant", "agentId": agent, "sessionId": "s-1", "timestamp": at,
             "message": {"role": "assistant", "id": "m-%s" % agent, "content": [{"type": "text", "text": STALE}],
                         "usage": {"output_tokens": 9}}},
            {"type": "assistant", "agentId": agent, "sessionId": "s-1", "timestamp": at,
             "message": {"role": "assistant", "id": "n-%s" % agent, "content": [last],
                         "stop_reason": "end_turn" if finished else "tool_use", "usage": {"output_tokens": 9}}}]
    (where / ("agent-%s.jsonl" % agent)).write_text("".join(json.dumps(r) + "\n" for r in rows))
    meta = {"agentType": "shopsystem-bdd:pr-reviewer"}
    meta.update({"finished": True} if finished else {})
    (where / ("agent-%s.meta.json" % agent)).write_text(json.dumps(meta))


def after_brief(step, batch, brief):
    """What the Givens say of the brief after it is written: the branch moved, or replies that do not follow it."""
    if step.context.get("unfollowed"):
        store(step)
        written = datetime.datetime.fromtimestamp(Path(brief).stat().st_mtime, datetime.UTC)
        _dispatch(step, "running", brief.resolve(), written + datetime.timedelta(seconds=1), finished=False)
        _dispatch(step, "earlier", brief.resolve(), written - datetime.timedelta(minutes=5), finished=True)
    if step.context.get("moved"):
        tree = T.batch_git.trees_dir(step.repo) / T.batch_name(step, batch)
        (tree / "moved.txt").write_text("a change made after the brief\n")
        T.git(step, "add", "moved.txt", cwd=tree)
        T.git(step, "commit", "-q", "-m", "a change after the review brief", cwd=tree)
        T.git(step, "push", "-q", "origin", "HEAD", cwd=tree)


@first("ThenDoes", "for")
def brief_is_for_head(step):
    """`the review brief r1 is for the head h1`: the brief in the folder the batch step returns names the batch
    branch's newest commit as its `Head:`."""
    if not step.context.get("advancing") or [k for k, _ in parts(step)] != ["review brief", "head"]:
        return False
    content = _module("batches_handlers_advance_review")._content(step)
    brief = Path(content["review folder"] or "") / "brief.md"
    head = T.git(step, "rev-parse", content["batch"]).strip()
    assert brief.is_file() and "\nHead: %s\n" % head in brief.read_text(encoding="utf-8"), (step.text, content)
