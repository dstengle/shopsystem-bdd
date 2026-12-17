"""shop_agent: the shop agent, the driven port the runs service answers a message of a conversation with the shop
through (runs.answer). Given the shop's repository, a handoff of the conversation (handoff) and the message, it keeps
a fresh agent run, a folder `agent-runs/<n>/` of the folder it is given (the run's own, in the repository), holding
`handoff.json`, the handoff, `message.txt`, the message, and once answered `answer.txt`, the answer it returns. An
agent run answers one message and is never resumed or held for another.

Its first adapter is Claude Code run headless in the shop's repository, so the repository's CLAUDE.md, skills, live
directives and shop commands reach it: the agent program (command: Claude Code with the shop's TOOLS allowed and no
prompt; `MESSAGING_AGENT` replaces its whole command line) runs in the repository, is given the handoff and the message as text on its stdin, the message last, and its stdout is its
answer. No session is resumed or held: each message gets a run of its own."""
import dataclasses
import json
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path

import agent

FOLDER = "agent-runs"
HANDOFF, MESSAGE, ANSWER = "handoff.json", "message.txt", "answer.txt"
# The tools the shop agent may use with no prompt, in its one place: it reads and searches, runs the shop's commands
# through python3, git, skills and workflows; no Edit or Write, so the shop changes only through its own commands.
TOOLS = ("Read", "Glob", "Grep", "Skill", "Workflow", "Bash(python3:*)", "Bash(git:*)")
PERMISSION_MODE = "dontAsk"


@dataclass
class Answered:
    """The agent run kept, its folder, and the answer it returned."""
    run: Path
    text: str


def _keep(home):
    """A new agent run's folder, numbered after the last one kept in `home`."""
    folder = Path(home) / FOLDER
    folder.mkdir(parents=True, exist_ok=True)
    while True:
        run = folder / str(max((int(p.name) for p in folder.iterdir() if p.name.isdigit()), default=0) + 1)
        try:
            run.mkdir()
            return run
        except FileExistsError:
            continue


def command(environ=None):
    """The shop agent's command line: `MESSAGING_AGENT` where it is set, whole, else Claude Code run headless with
    the shop's tools allowed and every other tool denied, never prompting."""
    if (os.environ if environ is None else environ).get(agent.VARIABLE, "").strip():
        return agent.command(environ)
    return list(agent.AGENT) + ["--permission-mode", PERMISSION_MODE, "--allowedTools", *TOOLS]


def brief(handoff, message):
    """The text the agent program is given: the handoff of the conversation, then the message to answer, last."""
    parts = ["You answer, for the shop and in its repository, a message of a conversation the person holds with the "
             "shop. What you read of the conversation is its handoff; the message to answer comes last."]
    if handoff is not None:
        if handoff.first is not None:
            parts.append("The first message (%d, %s):\n%s" % (handoff.first.number, handoff.first.author,
                                                               handoff.first.text))
        if handoff.outcomes:
            parts.append("Key outcomes:\n" + "\n".join("- " + text for text in handoff.outcomes))
        if handoff.partial:
            parts.append("Partial work of an interrupted turn:\n" + "\n".join("- " + text for text in handoff.partial))
        if handoff.references:
            parts.append("Messages not given here, by number: %s" % ", ".join(map(str, handoff.references)))
        if handoff.turns:
            turns = ("(%d, %s, %s):\n%s" % (t.number, t.author, t.status, t.text) for t in handoff.turns)
            parts.append("The latest turns:\n" + "\n\n".join(turns))
    parts.append("The message to answer:\n" + message)
    return "\n\n".join(parts) + "\n"


def answer(repository, message, handoff, home=None, environ=None):
    """Answer `message`, given the `handoff` of its conversation, in a fresh agent run in the shop's `repository`,
    kept in `home` (the repository by default). What it answered, or AgentError naming the agent program."""
    run = _keep(repository if home is None else home)
    (run / HANDOFF).write_text(json.dumps(dataclasses.asdict(handoff) if handoff is not None else None) + "\n")
    (run / MESSAGE).write_text(message)
    line = command(environ)
    try:
        done = subprocess.run(line, input=brief(handoff, message), capture_output=True, text=True, cwd=repository)
    except OSError as error:
        raise agent.AgentError("%s did not start: %s" % (agent.named(line), error)) from error
    if done.returncode != 0:
        raise agent.AgentError("%s exited %d: %s" % (agent.named(line), done.returncode, done.stderr.strip()))
    text = done.stdout.strip()
    (run / ANSWER).write_text(text)
    return Answered(run, text)


def handoff_of(run):
    """The handoff the agent run was given, as a dict, or None when it was given none."""
    return json.loads((Path(run) / HANDOFF).read_text())


def message_of(run):
    """The message the agent run answers."""
    return (Path(run) / MESSAGE).read_text()


def answer_of(run):
    """The answer the agent run returned, or None while it has not."""
    path = Path(run) / ANSWER
    return path.read_text() if path.is_file() else None
