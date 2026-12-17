"""The subscriptions and notices kept on disk: the milestones of the work (a slice closed, a batch merged, a pull
request ready, a transaction answered or delivered) a participant follows, and a notice of each one announced.

A subscription is a file `subscriptions/<id>.txt` in the context's folder, and a notice a file `notices/<id>.txt`,
each a line `<name> <value>` for its participant, its milestone and, for a notice announced with one, its key. The
participant's mailbox (mailboxes) holds them: `subscriptions.txt` and `milestone-notices.txt` in its folder, the id of
each one a line, in the order kept. A milestone is named by the context that announces it; a participant follows the
milestones it subscribed to by that name. A notice announced with a key the mailbox holds a notice of already is
kept once."""
from pathlib import Path

import mailboxes

SUBSCRIPTIONS = "subscriptions"
NOTICES = "notices"
HELD = {SUBSCRIPTIONS: "subscriptions.txt", NOTICES: "milestone-notices.txt"}


def boxes():
    return mailboxes


def _home(root, kind):
    return Path(root) / kind


def _ids(root, kind):
    home = _home(root, kind)
    if not home.is_dir():
        return []
    return [str(n) for n in sorted(int(p.stem) for p in home.glob("*.txt") if p.stem.isdigit())]


def _fields(root, kind, id_):
    path = _home(root, kind) / ("%s.txt" % id_)
    if not str(id_).isdigit() or not path.is_file():
        raise ValueError("no %s %s is kept in %s" % (kind[:-1], id_, _home(root, kind)))
    return dict(tuple((line.split(" ", 1) + [""])[:2]) for line in path.read_text().splitlines() if line.strip())


def _held(root, participant, kind):
    path = mailboxes.mailbox(root, participant) / HELD[kind]
    return [line.strip() for line in path.read_text().splitlines() if line.strip()] if path.is_file() else []


def _keep(root, kind, participant, fields):
    """Keep a subscription or a notice with `fields` in the participant's mailbox; its id."""
    box = mailboxes.mailbox(root, participant)
    known = _ids(root, kind)
    id_ = str(int(known[-1]) + 1 if known else 1)
    _home(root, kind).mkdir(parents=True, exist_ok=True)
    kept = {"participant": participant, **fields}
    (_home(root, kind) / ("%s.txt" % id_)).write_text("".join("%s %s\n" % item for item in kept.items()))
    box.mkdir(parents=True, exist_ok=True)
    with (box / HELD[kind]).open("a") as lines:
        lines.write("%s\n" % id_)
    return id_


def _named(text, what):
    name = " ".join(str(text or "").split())
    if not name or " " in name:
        raise ValueError("a %s is named by one word, not %r" % (what, text))
    return name


def subscription(root, id_):
    """The subscription's participant and milestone, by name."""
    return _fields(root, SUBSCRIPTIONS, id_)


def subscriptions(root, participant):
    """The id of every subscription the participant's mailbox holds, in the order kept."""
    return _held(root, participant, SUBSCRIPTIONS)


def notice(root, id_):
    """The notice's participant, milestone and key (when it has one), by name."""
    return _fields(root, NOTICES, id_)


def notices(root):
    """The id of every notice kept, oldest first."""
    return _ids(root, NOTICES)


def held(root, participant):
    """The id of every notice the participant's mailbox holds, in the order kept."""
    return _held(root, participant, NOTICES)


def subscribe(root, participant, milestone):
    """Keep a subscription of the participant to the milestone in its mailbox; its id."""
    mailboxes.mailbox(root, participant)            # a participant is named as a mailbox is
    return _keep(root, SUBSCRIPTIONS, participant, {"milestone": _named(milestone, "milestone")})


def keep(root, participant, milestone, key=None):
    """Keep a notice of the milestone, with its key when one is given, in the participant's mailbox; its id."""
    return _keep(root, NOTICES, participant, {"milestone": milestone, **({"key": key} if key else {})})


def followers(root, milestone):
    """Every participant whose mailbox holds a subscription to the milestone, in the order first subscribed."""
    found = []
    for id_ in _ids(root, SUBSCRIPTIONS):
        kept = subscription(root, id_)
        if kept["milestone"] == milestone and kept["participant"] not in found \
                and id_ in subscriptions(root, kept["participant"]):
            found.append(kept["participant"])
    return found


def keyed(root, participant, key):
    """The notice the participant's mailbox holds that has the key, or None."""
    return next((n for n in held(root, participant) if notice(root, n).get("key") == key), None) if key else None


def announce(root, milestone, key=None):
    """A context announces the milestone: keep a notice of it in the mailbox of every participant that follows it,
    save one whose mailbox holds a notice with the key already; the ids of the notices kept."""
    milestone = _named(milestone, "milestone")
    key = _named(key, "key") if key is not None else None
    return [keep(root, participant, milestone, key) for participant in followers(root, milestone)
            if keyed(root, participant, key) is None]
