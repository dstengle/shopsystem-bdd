"""items' rank order (r111, b29): `the item i3 follows the item i1` (does not follow) read off the tables `work
backlog` printed: the item stands after the other in the same state's table (tracking's verb follow)."""
import sys

F = sys.modules["shop_world_four"]
four, parts = F.four, F.parts
B = sys.modules["shop_backlog_world"]

BOTH = ("backlog", "batches")


def _place(stdout, name):
    """(state, row number) of the item's row in what `work backlog` printed, or None."""
    line = B.row(stdout, name)
    if line is None:
        return None
    state = B.heading_of(stdout, line)
    rows = [each for each in stdout.splitlines() if B.heading_of(stdout, each) == state and each.startswith("| ")]
    return state, rows.index(line)


@four("ThenDoes", "follow", *BOTH)
@four("ThenDoesNot", "follow", *BOTH)
def follows(step):
    """The item stands after (does not stand after) the other in its state's table."""
    (k1, later), (k2, earlier) = parts(step)
    if (k1, k2) != ("item", "item"):
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    first, second = _place(done.stdout, earlier), _place(done.stdout, later)
    assert first is not None and second is not None, (step.text, done.stdout)
    after = first[0] == second[0] and second[1] > first[1]
    assert after == (step.template == "ThenDoes"), (step.text, done.stdout)
