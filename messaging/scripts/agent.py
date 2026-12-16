"""The agent's adapter: the one place the agent's command-line program is named. The agent is given the whole
conversation as text on its stdin and its stdout is its answer. `MESSAGING_AGENT`, a command line, replaces it, as
the scenarios' stand-in agent does."""
import os
import shlex
import subprocess

AGENT = ["claude", "-p"]
VARIABLE = "MESSAGING_AGENT"


class AgentError(Exception):
    """The agent did not answer: it is missing, or it exited with a failure."""


def command(environ=None):
    """The agent's command line: `MESSAGING_AGENT` where it is set, else Claude Code run headless."""
    given = (os.environ if environ is None else environ).get(VARIABLE, "").strip()
    return shlex.split(given) if given else list(AGENT)


def answer(conversation, environ=None):
    """The agent's answer to `conversation`, the whole conversation as text."""
    line = command(environ)
    try:
        run = subprocess.run(line, input=conversation, capture_output=True, text=True)
    except OSError as error:
        raise AgentError("the agent %s did not start: %s" % (line[0], error)) from error
    if run.returncode != 0:
        raise AgentError("the agent %s exited %d: %s" % (line[0], run.returncode, run.stderr.strip()))
    return run.stdout.strip()
