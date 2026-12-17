"""runs: the runs service. A run of a graph takes a conversation forward: the watcher starts a run on a conversation
whose last message no answer follows (`start`), refused while a run on it is running, so a message is answered once;
the run's node answers the message in the conversation (`answer`), and the run ends (`finish`). What the watcher picks
and how it shares the work with the mail client's answer are left to a later item: this module holds no watcher.

A run is kept as a folder `runs/<n>/` of the repository it runs in: the shop's repository when the conversation is
with the shop (mailboxes keeps it), whose skills and live directives the run is given (shop_repository) and whose
agent, the shop agent (shop_agent), answers the last message as the run starts, else the context's folder. The folder holds `on.txt` (the context's folder and the conversation's id, a line each), `host.txt`
(the id of the process that hosts the run), `effects.txt` (a line `<status> <effect>` for each change the run makes
outside its conversation, `pending` or `retired`) and `log.jsonl`, the run's telemetry, a JSON line for each node
response. The run's state is its host's own, held in memory and written nowhere: it is lost with its host, the run is
then `lost`, and nothing of a run, neither its state nor a node response, is kept in its conversation. `runs.txt` in
the context's folder names the run on each conversation, a line `<conversation> <run folder>`.

A run started on a conversation whose run is lost reads the conversation and its branch, as a person would: a handoff
of the conversation within its budget (handoff), its branch and every checkpoint on the branch (checkpoints), never
the lost run's log; a message the handoff only references its node reads on demand (`read`); and every effect of the
lost run is retired, never replayed. A node answering a message, or marking its partial work (`checkpoint`), keeps a
checkpoint on the conversation's branch, a hidden git ref and never a commit; a conversation with no branch is given
`conversations/<id>`.

A node of a run asks a question in a conversation and waits on it (question_store): `wait` gives every answer to it,
one given before the node waited among them, and `resume` gives a run resumed its state and every answer to each
question it holds that is answered, none to one withdrawn."""
import json
import os
import time
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

import agent
import checkpoints
import conversation_store as store
import handoff
import mailboxes
import question_store as questions
import shop_agent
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
    """What a run started is given: the handoff of its conversation, its branch and every checkpoint on it; for the
    shop's conversation, the shop's skills and live directives and the node response of the shop agent's answer to its
    last message; the effects of a lost run retired; and the run's state, its own while it runs."""
    run: Path
    handoff: object = None
    branch: str = None
    checkpoints: list = field(default_factory=list)
    skills: list = field(default_factory=list)
    directives: list = field(default_factory=list)
    retired: list = field(default_factory=list)
    state: dict = field(default_factory=dict)
    answered: dict = None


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
    branch = store.branch(root, conversation)
    started = Started(run, handoff=handoff.of(root, conversation, lost=previous, repository=repository), branch=branch,
                      checkpoints=checkpoints.on(repository, branch), retired=retired,
                      state={"run": str(run), "host": host, "started": time.time()})
    _STATES[str(run)] = started.state
    if _for_shop(run):
        started.skills = shop_repository.skills(repository)
        started.directives = shop_repository.live_directives(repository)
        if (store.last(root, conversation) or ("agent",))[0] != "agent":
            started.answered = answer(run, given=started.handoff)
    return started


def with_shop(root, conversation):
    """Whether the conversation is with the shop, whose repository is kept."""
    return SHOP in store.participants(root, conversation) and mailboxes.repository(root, SHOP) is not None


def _for_shop(run):
    """Whether the run is on a conversation with the shop and runs in the shop's repository."""
    root, conversation = on(run)
    return with_shop(root, conversation) and Path(run).parent.parent == mailboxes.repository(root, SHOP)


_STATES = {}        # the state of each run this process hosts, by its folder: held in memory, written nowhere


@dataclass
class Resumed:
    """What a run resumed is given: its state, held by its host, and every answer to each of its questions answered."""
    run: Path
    state: dict = None
    answers: list = field(default_factory=list)


def wait(root, question):
    """A node of a run waits on the question: every answer to it kept so far, given before it waited or after; none
    while it waits or once it is withdrawn."""
    return questions.answers(root, question) if questions.status(root, question) == "answered" else []


def resume(run):
    """The watcher resumes the run where it stopped: its state and every answer to each question it holds that is
    answered; a question withdrawn gives no answer, and the run goes on without one."""
    root, _ = on(run)
    return Resumed(Path(run), _STATES.get(str(run)), [answer for question in questions.held(run)
                                                      for answer in wait(root, question)])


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


def _answered(run, root, conversation, given):
    """The answer to the conversation's last message and the agent run that wrote it: for a run in the shop's
    repository, the shop agent's, given the handoff `given` (the conversation's own by default) and the message; else
    the agent's, given the whole conversation in a folder outside any repository, and no agent run."""
    if not _for_shop(run):
        return agent.answer(store.transcript(root, conversation)), None
    repository = Path(run).parent.parent
    given = handoff.of(root, conversation, repository=repository) if given is None else given
    found = shop_agent.answer(repository, store.last(root, conversation)[1], given, home=run)
    return found.text, str(found.run)


def answer(run, node="answer", given=None):
    """The run's node answers the last message of its conversation: the answer is kept in the conversation as the
    agent's message, and the node response in the run's log, naming the shop agent's agent run where there is one.
    The node response."""
    root, conversation = on(run)
    number = len(store.messages(root, conversation))
    began = time.time()
    try:
        text, agent_run = _answered(run, root, conversation, given)
    except agent.AgentError as error:
        log(run, {"node": node, "message": number, "error": str(error), "seconds": round(time.time() - began, 3)})
        raise
    store.add(root, conversation, "agent", text)
    response = {"node": node, "message": number, "response": text, "seconds": round(time.time() - began, 3)}
    if agent_run:
        response["agent run"] = agent_run
    log(run, response)
    checkpoint(run, message=number)
    return response


def checkpoint(run, work=None, message=None):
    """Mark where the run stands on its conversation's branch: at the turn answering the message numbered `message`
    (the last one by default), with the partial work `work` done so far. The checkpoint."""
    root, conversation = on(run)
    branch = store.branch(root, conversation)
    if branch is None:
        branch = "conversations/%s" % conversation
        store.set_branch(root, conversation, branch)
    number = len(store.messages(root, conversation)) if message is None else message
    return checkpoints.keep(Path(run).parent.parent, branch, run, number, work=work)


def read(run, number):
    """The (author, text) of the message numbered `number` of the run's conversation, read on demand."""
    root, conversation = on(run)
    kept = store.messages(root, conversation)
    if not 1 <= int(number) <= len(kept):
        raise ValueError("the conversation %s holds no message %s" % (conversation, number))
    return kept[int(number) - 1]
