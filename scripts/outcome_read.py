"""The outcome a command of `shop` said, read off the run of a command that may hold one (b943, decision 0156): each
whole line `outcome: <word>` of its stderr, which adapter_cli_respond writes there last.

A run holds (`holds`) when it exits 0 and left no refused, failed or broken outcome unread: `shop A && grep b` does not
hold when A is refused, and a check that expects a refusal reads its line, `shop A 2>&1 | grep -qx "outcome: refused"`.
Only stderr is read, so a check may print what it read. A run that says no outcome holds by its exit. It imports only
the standard library, since tutorial_hook imports it."""
import re

WORDS = ("done", "returned", "refused", "passed", "failed", "broken")
ERRING = ("refused", "failed", "broken")
LINE = re.compile(r"^outcome: (%s)[ \t\r]*$" % "|".join(WORDS), re.MULTILINE)


def of(stderr):
    """The outcome words said on `stderr`, in order."""
    return LINE.findall(stderr or "")


def _unread(done):
    """The last refused, failed or broken outcome the completed run `done` left on its stderr, else None."""
    found = [word for word in of(done.stderr) if word in ERRING]
    return found[-1] if found else None


def holds(done):
    """Whether the completed run `done` exited 0 and left no refused, failed or broken outcome unread."""
    return done.returncode == 0 and _unread(done) is None


def said(done):
    """The one outcome of the completed run `done`: an erring one it left unread, else its last, else None; None too
    when it exited other than 0 with no erring outcome, since something else in it failed."""
    words = of(done.stderr)
    return _unread(done) or (words[-1] if words and done.returncode == 0 else None)


def why(done):
    """Why the completed run `done` does not hold: its exit other than 0, the outcome it left unread, or both."""
    unread = _unread(done)
    return ", ".join((["exit %d" % done.returncode] if done.returncode else [])
                     + (["outcome %s" % unread] if unread else []))
