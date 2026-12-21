"""backlog_uses (b510, drafting r176): every option of `work line` is in the one table of the options each kind of piece
uses, and an option given beside a piece that does not use it is refused naming it, the item left as it was."""
import argparse

import backlog_cli
import backlog_uses
import pytest
from backlog_testing import state, work, write_item

LINE = "When the person runs `work abandon`, `work` shall set the status of the initiative to `abandoned`."
TERM = "- **shelf** (kind): A place folders stand on."


def test_the_table_has_every_option_of_the_parser():
    """An option no kind uses and no kind is would be dropped without a word."""
    parser = argparse.ArgumentParser()
    backlog_cli.add_parsers(sub := parser.add_subparsers())
    options = {action.dest: action for action in sub.choices["line"]._actions if action.dest not in ("help", "name")}
    assert set(options) == set(backlog_uses.PARAMETERS)
    for dest, action in options.items():
        assert backlog_uses.spelled(dest) in (action.option_strings or [dest]), dest


@pytest.mark.parametrize("args, named", [
    (("--remove-model", "object shelf", "--remove-universal", "U1"), ["--remove-universal"]),
    (("--capability", "shelf", "--narrator", "n", "--replace-upstream", "x", "p"), ["--replace-upstream"]),
    (("--pack", "household", "--term", TERM, "--group", "Shelves"), ["--group"]),
    (("--expose", "work.abandon", "--remove-given", "work-queue#r5"), ["--remove-given"]),
    (("--serves", "work-queue#r1", "start-work", "--retires", "work-queue#r1", "--term", TERM),
     ["--term", "--retires"]),
    (("--serves", "work-queue#r1", "start-work", "--into", "work-queue"), ["--into"]),
    (("--graph", "work-queue#r1", "work.abandon", "--group", "Abandoning"), ["--group"]),
    (("--into", "work-queue", "--module", "shelving", "--port", LINE), ["--module", "--port"]),
    (("--into", "work-queue", "--narrator", "n", LINE), ["--narrator"]),
    (("--retirement-list", "pairs", "--narrator", "n"), ["--narrator"]),
    (("--remove", "work-queue#r5", LINE), ["text"]),
])
def test_an_option_the_piece_does_not_use_is_refused_naming_it(ready_repo, args, named):
    write_item(ready_repo, "b1", status="shaped")
    before = state(ready_repo)
    done = work(ready_repo, "line", "b1", *args)
    assert done.returncode == 1 and "takes no %s" % ", ".join(named) in done.stderr, (done.stdout, done.stderr)
    assert state(ready_repo) == before
