"""shop_agent: the shop agent, the driven port the runs service answers a message of a conversation with the shop
through (runs.answer). Given the shop's repository, a handoff of the conversation (handoff) and the message, it keeps
a fresh agent run, a folder `agent-runs/<n>/` of the folder it is given (the run's own, in the repository), holding
`handoff.json`, the handoff, `message.txt`, the message, and once answered `answer.txt`, the answer it returns. An
agent run answers one message and is never resumed or held for another.

Its adapter hands the message to the shop's conversation graph (i13): `shop work converse --message=<the message>
--handoff=<the handoff as text> --json`, the shop's own plugin (`plugin/scripts/shop` of its repository) run in the
shop's repository, takes it forward through the graph runner, and the `conversation answer` of its response (outcome
done) is the answer; any other outcome or exit is an AgentError naming the command. `MESSAGING_AGENT` replaces the
whole command line, given the handoff and the message as text on its stdin, the message last, its stdout the answer.
No session is resumed or held: each message gets a run of its own."""
import dataclasses
import json
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path

import agent

FOLDER = "agent-runs"
HANDOFF, MESSAGE, ANSWER = "handoff.json", "message.txt", "answer.txt"
SHOP = ("plugin", "scripts", "shop")     # the shop's own plugin, in its repository
CONVERSE = ["work", "converse"]
ANSWERED = "conversation answer"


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


def told(environ=None):
    """Whether `MESSAGING_AGENT` replaces the command line."""
    return bool((os.environ if environ is None else environ).get(agent.VARIABLE, "").strip())


def command(repository, message, handoff, environ=None):
    """The shop agent's command line: `MESSAGING_AGENT` where it is set, whole, else the shop's conversation graph run
    by the shop's own plugin in `repository` on the message and its handoff as text, each joined to its option, so
    that one starting with a dash is not read as an option."""
    if told(environ):
        return agent.command(environ)
    return (["python3", str(Path(repository).joinpath(*SHOP))] + CONVERSE
            + ["--message=" + message, "--handoff=" + handoff_text(handoff), "--json"])


def handoff_text(handoff):
    """The handoff of the conversation as text: its first message, key outcomes, partial work, references and latest
    turns; empty when there is none."""
    return "\n\n".join(_handoff_parts(handoff))


def brief(handoff, message):
    """The text the agent program is given: the handoff of the conversation, then the message to answer, last."""
    parts = ["You answer, for the shop and in its repository, a message of a conversation the person holds with the "
             "shop. What you read of the conversation is its handoff; the message to answer comes last."]
    parts += _handoff_parts(handoff)
    parts.append("The message to answer:\n" + message)
    return "\n\n".join(parts) + "\n"


def _handoff_parts(handoff):
    parts = []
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
    return parts


def answer(repository, message, handoff, home=None, environ=None):
    """Answer `message`, given the `handoff` of its conversation, in a fresh agent run in the shop's `repository`,
    kept in `home` (the repository by default). What it answered, or AgentError naming the command."""
    run = _keep(repository if home is None else home)
    (run / HANDOFF).write_text(json.dumps(dataclasses.asdict(handoff) if handoff is not None else None) + "\n")
    (run / MESSAGE).write_text(message)
    line, plain = command(repository, message, handoff, environ), told(environ)
    given = {"input": brief(handoff, message)} if plain else {"stdin": subprocess.DEVNULL}
    try:
        done = subprocess.run(line, capture_output=True, text=True, cwd=repository, **given)
    except OSError as error:
        raise agent.AgentError("%s did not start: %s" % (agent.named(line), error)) from error
    text = done.stdout.strip() if plain else _conversation_answer(line, done)
    if plain and done.returncode != 0:
        raise agent.AgentError("%s exited %d: %s" % (agent.named(line), done.returncode, done.stderr.strip()))
    (run / ANSWER).write_text(text)
    return Answered(run, text)


def _conversation_answer(line, done):
    """The conversation answer of `work converse`'s JSON response, or AgentError naming the command and why not."""
    try:
        said = json.loads(done.stdout)
    except ValueError:
        said = None
    said = said if isinstance(said, dict) else {}
    content = said.get("content") if isinstance(said.get("content"), dict) else {}
    if done.returncode == 0 and said.get("outcome") == "done" and isinstance(content.get(ANSWERED), str):
        return content[ANSWERED].strip()
    why = "; ".join(str(e.get("reason", "")) for e in said.get("errors") or [] if isinstance(e, dict))
    raise agent.AgentError("%s exited %d, outcome %s: %s" % (agent.named(line), done.returncode,
                                                             said.get("outcome", "none"),
                                                             why or done.stderr.strip() or done.stdout.strip()))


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
