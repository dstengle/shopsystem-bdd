"""The agent's adapter: the one place the agent's command-line program is named. The agent is given the whole
conversation as text on its stdin and its stdout is its answer. `MESSAGING_AGENT`, a command line, replaces it, as
the scenarios' stand-in agent does. The agent program runs in an empty folder of its own, outside any repository, so
no repository's project settings, hooks or CLAUDE.md reach it: it answers from the conversation alone; the shop's
agent alone is run in the shop's repository, with its skills (runs)."""
import os
import shlex
import subprocess
import tempfile

AGENT = ["claude", "-p"]
VARIABLE = "MESSAGING_AGENT"


class AgentError(Exception):
    """The agent did not answer: it is missing, or it exited with a failure."""


def command(environ=None):
    """The agent's command line: `MESSAGING_AGENT` where it is set, else Claude Code run headless."""
    given = (os.environ if environ is None else environ).get(VARIABLE, "").strip()
    return shlex.split(given) if given else list(AGENT)


def named(line):
    """The agent program as its failure names it: its command line."""
    return "the agent program `%s`" % shlex.join(line)


def answer(conversation, environ=None, folder=None):
    """The agent's answer to `conversation`, the whole conversation as text, written in `folder`, as the shop's agent
    answers in the shop's repository, or else in an empty folder."""
    line = command(environ)
    with tempfile.TemporaryDirectory(prefix="messaging-agent-") as empty:
        try:
            run = subprocess.run(line, input=conversation, capture_output=True, text=True, cwd=folder or empty)
        except OSError as error:
            raise AgentError("%s did not start: %s" % (named(line), error)) from error
    if run.returncode != 0:
        raise AgentError("%s exited %d: %s" % (named(line), run.returncode, run.stderr.strip()))
    return run.stdout.strip()
