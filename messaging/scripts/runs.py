#!/usr/bin/env python3
"""runs: the runs service. A run of a graph takes a conversation forward: the watcher notices a conversation whose
last message no answer follows (`unanswered`) and starts a run on it (`start`), refused while a run on it is running,
so a message is answered once; the run's node answers the message in the conversation (`answer`), and the run ends
(`finish`). `take_forward` is that one-node graph, `watch` the watcher's one look over every conversation.

A run is kept as a folder `runs/<n>/` of the repository it runs in: the shop's repository when the conversation is
with the shop (mailboxes keeps it), whose skills and live directives the run is given (shop_repository), else the
context's folder. The folder holds `on.txt` (the context's folder and the conversation's id, a line each), `host.txt`
(the id of the process that hosts the run), `effects.txt` (a line `<status> <effect>` for each change the run makes
outside its conversation, `pending` or `retired`) and `log.jsonl`, the run's telemetry, a JSON line for each node
response. The run's state is its host's own, held in memory and written nowhere: it is lost with its host, the run is
then `lost`, and nothing of a run, neither its state nor a node response, is kept in its conversation. `runs.txt` in
the context's folder names the run on each conversation, a line `<conversation> <run folder>`.

A run started on a conversation whose run is lost reads the conversation and its branch, as a person would: its first
message, its last message and its branch, never the lost run's log; and every effect of the lost run is retired,
never replayed."""
import argparse
import json
import os
import sys
import time
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

import agent
import conversation_store as store
import mailboxes
import shop_repository

FOLDER = "runs"
INDEX = "runs.txt"
ON, HOST, EFFECTS, LOG = "on.txt", "host.txt", "effects.txt", "log.jsonl"
SHOP = "shop"


class Refused(Exception):
    """A run on the conversation is running: the run is named."""

    def __init__(self, run):
        super().__init__("a run on the conversation is running: %s" % run)
        self.run = run


@dataclass
class Started:
    """What a run started is given: the conversation's first and last message and its branch; for the shop's
    conversation, the shop's skills and live directives; the effects of a lost run retired; and the run's state, its
    own while it runs."""
    run: Path
    first: tuple = None
    last: tuple = None
    branch: str = None
    skills: list = field(default_factory=list)
    directives: list = field(default_factory=list)
    retired: list = field(default_factory=list)
    state: dict = field(default_factory=dict)


def _index(root):
    path = Path(root) / INDEX
    lines = path.read_text().splitlines() if path.is_file() else []
    return [tuple(line.split(" ", 1)) for line in lines if " " in line]


def current(root, conversation):
    """The folder of the run on the conversation, or None when none was started on it or its run has finished."""
    return next((Path(run) for n, run in _index(root) if n == str(conversation)), None)


def _set_current(root, conversation, run):
    kept = [(n, r) for n, r in _index(root) if n != str(conversation)] + ([(str(conversation), str(run))] if run else [])
    (Path(root) / INDEX).write_text("".join("%s %s\n" % line for line in kept))


@contextmanager
def _claimed(root):
    """Hold the claim on the runs of the context's folder, so two watchers never start two runs on one conversation."""
    lock = Path(root) / (INDEX + ".lock")
    for _ in range(500):
        try:
            os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            break
        except FileExistsError:
            time.sleep(0.01)
    else:
        raise TimeoutError("the claim %s is held: remove it if no watcher runs" % lock)
    try:
        yield
    finally:
        lock.unlink()


def _alive(pid):
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def status(run):
    """`running` while the process hosting the run lives, else `lost`: its state went with its host."""
    return "running" if _alive(int((Path(run) / HOST).read_text())) else "lost"


def on(run):
    """The (context's folder, conversation id) the run is on."""
    root, conversation = (Path(run) / ON).read_text().splitlines()[:2]
    return Path(root), conversation


def _repository(root, conversation):
    """The folder a run on the conversation runs in: a participant's repository, else the context's folder."""
    found = (mailboxes.repository(root, name) for name in store.participants(root, conversation))
    return next((repository for repository in found if repository), Path(root).absolute())


def _keep(repository, root, conversation, host):
    home = Path(repository) / FOLDER
    home.mkdir(parents=True, exist_ok=True)
    while True:
        run = home / str(max((int(p.name) for p in home.iterdir() if p.name.isdigit()), default=0) + 1)
        try:
            run.mkdir()
            break
        except FileExistsError:
            continue
    (run / ON).write_text("%s\n%s\n" % (Path(root).absolute(), conversation))
    (run / HOST).write_text("%d\n" % host)
    (run / LOG).touch()
    return run


def start(root, conversation, host=None):
    """Start a run on the conversation, hosted by the process `host` (this one by default); refused while a run on it
    is running. A lost run before it has its effects retired."""
    store.subject(root, conversation)
    with _claimed(root):
        previous = current(root, conversation)
        if previous is not None and status(previous) == "running":
            raise Refused(previous)
        retired = retire(previous) if previous is not None else []
        repository = _repository(root, conversation)
        host = os.getpid() if host is None else host
        run = _keep(repository, root, conversation, host)
        _set_current(root, conversation, run)
    kept = store.messages(root, conversation)
    started = Started(run, first=kept[0] if kept else None, last=kept[-1] if kept else None,
                      branch=store.branch(root, conversation), retired=retired,
                      state={"run": str(run), "host": host, "started": time.time()})
    if SHOP in store.participants(root, conversation) and repository == mailboxes.repository(root, SHOP):
        started.skills = shop_repository.skills(repository)
        started.directives = shop_repository.live_directives(repository)
    return started


def finish(run):
    """The run has ended: it is no longer the run on its conversation."""
    root, conversation = on(run)
    with _claimed(root):
        if current(root, conversation) == Path(run):
            _set_current(root, conversation, None)


def log_file(run):
    return Path(run) / LOG


def log(run, response):
    """Keep a node response, a JSON object, in the run's log."""
    with log_file(run).open("a") as kept:
        kept.write(json.dumps(response) + "\n")


def responses(run):
    """Every node response the run's log holds, in the order kept."""
    path = log_file(run)
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()] if path.is_file() else []


def effect(run, name):
    """Keep `name`, a change the run makes outside its conversation, as an effect of the run, `pending`."""
    with (Path(run) / EFFECTS).open("a") as kept:
        kept.write("pending %s\n" % " ".join(str(name).split()))


def effects(run):
    """The status, `pending` or `retired`, of each effect of the run, by its name."""
    path = Path(run) / EFFECTS
    lines = path.read_text().splitlines() if path.is_file() else []
    return dict(reversed(line.split(" ", 1)) for line in lines if " " in line)


def retire(run):
    """Set every effect of the run `retired`, never to be replayed; the names of those retired."""
    names = list(effects(run))
    if names:
        (Path(run) / EFFECTS).write_text("".join("retired %s\n" % name for name in names))
    return names


def answer(run, node="answer"):
    """The run's node answers the last message of its conversation: the answer is kept in the conversation as the
    agent's message, and the node response in the run's log. The node response."""
    root, conversation = on(run)
    number = len(store.messages(root, conversation))
    repository = Path(run).parent.parent
    shop = repository == mailboxes.repository(root, SHOP)
    told = "".join("The person's live directive %s: %s\n\n" % d for d in shop_repository.live_directives(repository)) \
        if shop else ""
    began = time.time()
    try:
        text = agent.answer(told + store.transcript(root, conversation), folder=repository if shop else None)
    except agent.AgentError as error:
        log(run, {"node": node, "message": number, "error": str(error), "seconds": round(time.time() - began, 3)})
        raise
    store.add(root, conversation, "agent", text)
    response = {"node": node, "message": number, "response": text, "seconds": round(time.time() - began, 3)}
    log(run, response)
    return response


def unanswered(root):
    """The id of every conversation whose last message the person wrote and no answer follows."""
    return [n for n, _ in store.listed(root) if (store.last(root, n) or ("agent",))[0] == "person"]


def take_forward(root, conversation):
    """The one-node graph: start a run on the conversation, its node answers, and the run ends."""
    run = start(root, conversation).run
    try:
        return answer(run)
    finally:
        finish(run)


def watch(root):
    """The watcher's one look: take forward every conversation no answer follows that no run is running on."""
    for conversation in unanswered(root):
        try:
            take_forward(root, conversation)
        except (Refused, agent.AgentError) as error:
            print("conversation %s: %s" % (conversation, error), file=sys.stderr)


def main(argv=None):
    top = argparse.ArgumentParser(prog="runs", description="the watcher: take forward each unanswered conversation")
    top.add_argument("--root", default=".", help="the context's folder the conversations are kept in")
    watch(top.parse_args(argv).root)
    return 0


if __name__ == "__main__":
    sys.exit(main())
