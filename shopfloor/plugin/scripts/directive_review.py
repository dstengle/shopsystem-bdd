"""When a session that starts is told to offer the person the directive review (directives r15-r19, i1896): once a day at
most (`due`), whatever makes it due (directive's `review_lines`). That it was offered on a day is a review notice, a
file of the context folder holding the day, `${XDG_CACHE_HOME:-~/.cache}/shopsystem-bdd/directive-reviews/<sha of the
context folder>` (`notice`): no file of the repository is changed. A session that replies to a conversation message,
which `work converse` gives its agents in the environment (`MESSAGE`), is told of it only where the message asks about
the directives (`asks`), and then whatever was offered that day. Standard library only, as directive is."""
import datetime
import hashlib
import os
import re
from pathlib import Path

MESSAGE = "SHOPSYSTEM_CONVERSATION_MESSAGE"     # the conversation message the session replies to
REVIEW = "the directive review, the skill `shopfloor:reviewing-directives`"
ASKED = "The message asks about the directives: offer the person %s." % REVIEW


def notice(root):
    """The file of the review notice of the context folder `root`."""
    base = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "shopsystem-bdd" / "directive-reviews"
    return base / hashlib.sha256(os.fsencode(Path(root).resolve())).hexdigest()[:32]


def offered(root, day):
    """Whether the review notice of the context folder falls on the day; one that does not read falls on none."""
    try:
        return notice(root).read_text(encoding="utf-8").strip() == day.isoformat()
    except (OSError, ValueError):
        return False


def keep(root, day):
    """Keep a review notice of the day; a cache that cannot be written keeps none, and the review is offered again."""
    path = notice(root)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(day.isoformat() + "\n", encoding="utf-8")
    except OSError:
        pass


def asks(message):
    """Whether the person's words ask about the directives: they name them, or one of them."""
    return re.search(r"\bdirectives?\b|\bstanding directions?\b", message, re.IGNORECASE) is not None


def due(root, offers, today=None):
    """The lines of `offers`, those that make the review due, that the session starting now is told; the review notice
    of today kept when there is any."""
    today = today or datetime.datetime.now(datetime.UTC).date()
    message = os.environ.get(MESSAGE)
    if message is not None:
        told = (offers or [ASKED]) if asks(message) else []
    else:
        told = [] if offered(root, today) else offers
    if told:
        keep(root, today)
    return told
