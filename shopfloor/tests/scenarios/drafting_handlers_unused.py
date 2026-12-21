"""drafting's piece written into an item with a piece parameter it does not use (drafting r176, b510). Each a `local`
handler that takes a step of r176's scenario (`mine`) and returns False on any other: the piece p1 is a term of a pack,
the piece parameter p2 the title `--group` gives, which was dropped without a word (b505); the item, `shaped` with no
requirement lines, is written at the When, which runs `work line <item> --pack <pack> --term <entry> --group <title>`;
the Thens read the refusal, the item unchanged and nothing committed, and the option it names."""
import re
import sys

W, B = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world"))
local = W.local
OPERATION = "drafting.write piece"
PIECE = ("--pack", "household", "--term", "- **shelf** (kind): A place folders stand on.")
UNUSED = ("--group", "Shelves")


def mine(step):
    """True when the step is of drafting's scenario of r176."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return sys.modules["vocab"].origin(step.request.node) == "drafting" and found is not None and "r176" in found.tags


@local("GivenK")
def given_named(step):
    """a piece p1, a piece parameter p2: the term of a pack and the title above."""
    return None if mine(step) and step.kind in ("piece", "piece parameter") else False


@local("GivenDoesNot")
def given_unused(step):
    """the piece p1 does not use the piece parameter p2: a pack's term has no title."""
    return None if mine(step) and step.term == "use" else False


@local("WhenRuns")
def write(step):
    """`work line <item>` with the piece and the option."""
    if not mine(step) or getattr(step, "operation", None) != OPERATION:
        return False
    item = re.search(r"\bthe item (i\d+)", step.text).group(1)
    B.write_item(step, item, status="shaped")
    path = step.repo / step.context["items"][item]
    step.context["unused"] = (path, path.read_text())
    B.run_work(step, "line", B.ident(item), *PIECE, *UNUSED)
    return None


@local("ThenDoes")
def refused(step):
    """the drafting service refuses this request: an error exit that is no usage error, the item as it was and nothing
    committed; names the piece parameter p2: the refusal says the piece takes no such option."""
    if not mine(step):
        return False
    done = step.context["result"]
    if step.term == "refuse":
        path, before = step.context["unused"]
        assert done.returncode != 0 and "usage:" not in done.stderr, (done.stdout, done.stderr)
        assert path.read_text() == before, path.read_text()
        assert W.git(step.repo, "rev-parse", "HEAD").strip() == step.context["head"], "a commit was made"
        return None
    assert step.term == "name" and "takes no %s" % UNUSED[0] in done.stderr, (step.term, done.stdout, done.stderr)
    return None
