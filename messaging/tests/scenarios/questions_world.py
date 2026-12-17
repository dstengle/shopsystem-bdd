"""The world of features/questions.feature's steps (test_questions.py): mail_client_world's, with the runs, the
questions, their statuses and answers, the run states and the participants the Givens name, kept before the request;
the questions and conversations programs run as the CLI adapter (spec/adapters/cli.toml) says, the runs service asked
in-process as the watcher and a run's node ask it."""
import os
import subprocess
import sys

import pytest

from mail_client_world import kept, store

RUN, PARTICIPANT = "MESSAGING_RUN", "MESSAGING_PARTICIPANT"


def questions():
    import question_store
    return question_store


def runs():
    import runs as service
    return service


@pytest.fixture
def qw(world, request):
    world.update({"scripts": request.config.rootpath / "scripts", "runs": {}, "on": {}, "nodes": {}, "states": {},
                  "questions": {}, "qids": {}, "in": {}, "holds": {}, "qstatus": {}, "answers": {}, "to": {},
                  "not_to": {}, "participants": {}, "named": {}, "run": None, "returned": None, "resumed": None})
    return world


def program(qw, name, *args, env=None):
    """Run the program `name` on the world's folder with the arguments `args` and the environment `env`."""
    kept_env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "MESSAGING_AGENT": os.environ["MESSAGING_AGENT"],
                "STAND_IN_GATE": os.environ["STAND_IN_GATE"], **(env or {})}
    qw["run"] = subprocess.run([sys.executable, str(qw["scripts"] / ("%s.py" % name)), "--root", str(qw["dir"]),
                                *args], capture_output=True, text=True, env=kept_env)
    return qw["run"]


def needed(qw):
    """The runs the Givens give a node, a question, a run state or a status: each kept, started in this process (its
    host) on its own conversation. A run only said to be on a conversation is one the request must not keep."""
    return set(qw["nodes"]) | set(qw["holds"].values()) | set(qw["states"]) | set(qw["named"].get("running", ()))


def kept_world(qw):
    """The conversations, runs, questions and answers the Givens name: each question asked in its conversation (one
    of its own when the Givens give it none), held by its run, its answers kept to it and its status set; an answer
    not to a question named kept to a question of its own, in a conversation of its own."""
    kept(qw)
    for r in sorted(needed(qw)):
        own = store().start(qw["dir"], "The conversation of " + r)[0]
        started = runs().start(qw["dir"], own)
        qw["runs"][r] = started.run
        if r in qw["states"]:
            qw["named"][qw["states"][r]] = started.state
    for q in qw["questions"]:
        c = qw["in"].get(q)
        where = qw["ids"][c] if c else store().start(qw["dir"], "The conversation of " + q)[0]
        run = qw["runs"].get(qw["holds"].get(q))
        qw["qids"][q] = questions().ask(qw["dir"], where, qw["questions"][q], run=run)
    for a, q in qw["to"].items():
        questions().keep_answer(qw["dir"], qw["qids"][q], "participant-of-" + a, qw["answers"][a])
    for a in qw["not_to"]:
        other = store().start(qw["dir"], "Another conversation of " + a)[0]
        elsewhere = questions().ask(qw["dir"], other, "Another question of " + a)
        questions().keep_answer(qw["dir"], elsewhere, "participant-of-" + a, qw["answers"][a])
        questions().set_status(qw["dir"], elsewhere, "answered")
    for q, value in qw["qstatus"].items():
        questions().set_status(qw["dir"], qw["qids"][q], value)


def answered(qw, a):
    """The answer a as the Givens kept it, or the one the request kept."""
    return qw["named"].get(a) or next(x for x in all_answers(qw) if x["text"] == qw["answers"][a])


def all_answers(qw):
    return [x for q in questions().ids(qw["dir"]) for x in questions().answers(qw["dir"], q)]
