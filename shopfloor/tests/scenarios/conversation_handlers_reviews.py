"""The directive review told when a session starts (directives r15-r19, i1896), beside conversation_handlers_directives,
whose handlers write the directives and run the SessionStart hook. Each handler is a `local` of those scenarios alone,
told by their requirement tag (`mine`). Before the hook runs, the machine's cache is one of the scenario's own
(`XDG_CACHE_HOME`), holding a review notice of today where a Given says so, else one of yesterday; the session replies
to no conversation message, or to one of the person's words (`ASKS`, `OTHER`), as `work converse` tells its agents.
Where the scenario gives no directive (r18, r19), a review is due all the same: eleven are live and one is past the
directive age limit, so only the notice or the message keeps the session from being told."""
import datetime
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__spec__.origin).resolve().parent
D = sys.modules["shop_handlers_%s" % hashlib.sha256(str(HERE / "conversation_handlers_directives.py").encode())
                .hexdigest()[:12]]
C, W, local, talk = D.C, D.W, D.local, D.talk
IDS = {"r15", "r16", "r17", "r18", "r19"}
ASKS, OTHER = "Which of my directives still hold?", "Is anything running?"
GIVENS = re.compile(r"(?:a conversation message c\d+|the session s\d+ replies to .+|no review notice falls on today"
                    r"|a review notice r\d+|the review notice r\d+ falls on today"
                    r"|the conversation message c\d+ asks about the directive d\d+)")


def tags(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "directives":
        return set()
    return IDS & set(found.tags)


def mine(step):
    return bool(tags(step))


def today():
    return datetime.datetime.now(datetime.UTC).date()


def given(step):
    """Each Given of the notices and of the message is read at the When, off the scenario's texts (`started`)."""
    if not mine(step) or not GIVENS.fullmatch(step.text):
        return False
    return None


@local("WhenRuns")
def started(step):
    """The cache, the message and the directives of the scenario set; the hook is then run by the earlier handler."""
    if not mine(step):
        return False
    import directive_review
    texts = W.scenario_texts(step)
    patched = step.request.getfixturevalue("monkeypatch")
    cache = talk(step)["cache"] = step.request.getfixturevalue("tmp_path_factory").mktemp("cache")
    patched.setenv("XDG_CACHE_HOME", str(cache))
    patched.delenv(directive_review.MESSAGE, raising=False)
    if "a conversation message c1" in texts:     # r19's Given that names no message is of those that ask (its line)
        asks = "the conversation message c1 asks about the directive d1" in texts
        patched.setenv(directive_review.MESSAGE, ASKS if asks else OTHER)
    offered = "the review notice r1 falls on today" in texts[:texts.index(step.text)] or "r17" in tags(step)
    directive_review.keep(step.repo, today() - datetime.timedelta(days=0 if offered else 1))
    if not D.held(step):
        D.held(step).update({"d%d" % n: "live" for n in range(1, 12)})
        talk(step).setdefault("outlasts", set()).add("d1")
    return False


def reviews(done):
    assert (done.returncode, done.stderr) == (0, ""), done
    return [x for x in done.stdout.splitlines() if D.REVIEW in x]


@local("ThenPrints")
def told(step):
    """The session told the directive review: for a message that asks, with one directive live and today's notice kept
    before (r17); else once, a second session of the day told nothing of it (r15, r16)."""
    if not mine(step) or step.nps[0] != "the directive review":
        return False
    first = step.context["result"]
    assert reviews(first), first.stdout
    again = C.hook(step, "SessionStart", "directives", {"session_id": "s", "hook_event_name": "SessionStart"})
    step.context["result"] = first
    assert bool(reviews(again)) == ("r17" in tags(step)), again.stdout
    return None if "r17" in tags(step) else False     # why it is told: the earlier handler's


@local("ThenPrintsNot")
def not_told(step):
    if not mine(step):
        return False
    done = step.context["result"]
    assert not reviews(done) and "11 directives are live" in done.stdout, done.stdout
    return None


@local("ThenDoes")
def noticed(step):
    """The review notice r1 is kept and falls on today: the cache holds that one alone."""
    if not mine(step) or "the review notice r1" not in step.text:
        return False
    kept = [p.read_text().strip() for p in talk(step)["cache"].glob("shopsystem-bdd/directive-reviews/*")]
    assert kept == [today().isoformat()], kept
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot"):
    local(_template)(given)


def untaken(step):
    """The registry's key of `the review notice r1 falls on today`, which `features vocab --check` reads: what is left
    when `noticed` does not take the step."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)


sys.modules["vocab"].handler("ThenDoes", "fall")(untaken)
