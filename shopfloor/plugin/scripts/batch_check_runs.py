"""The runs of a review brief's checks, made beside the submit's whole test run (batches r511, i1736): `work batch
review` starts them as its tests start (`beside`) and keeps their results, once the tests held, as `head-runs.json` in the
batch's next review folder under the head they ran at, so `work batch brief` reads them (`kept`) in place of running
them again at that head. A submit refused keeps none of them (`thrown_away`). `section` writes the brief's `## Runs`."""
import json
import threading
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager

import batch_findings
from batch_git import git, trees_path
from plumbing.shop_files import Refused

KEPT, BASE = "head-runs.json", "base-runs.json"      # the runs at the head, and batch_brief's at the batch's base


def _path(root, batch):
    """The results kept for the batch's next review."""
    return batch_findings.scratch(root, batch.name, len(batch_findings.reviews(root, batch.name)) + 1) / KEPT


@contextmanager
def beside(root, tree, batch, runs):
    """The checks run by `runs(root, tree, batch, after=...)`, batch_brief's, while the block, the whole test run in
    `tree`, does; their results at the head kept once both end. A block that raises waits for them, so none runs in a
    workspace being put back, and keeps nothing. Checks that cannot be run refuse no submit: the brief runs them, and
    says why. `after` waits for the block's end, for a check that takes the verdicts of its tests (b1198), and raises
    when the block did, so that check is not run for nothing."""
    ended, held = threading.Event(), []

    def after():
        ended.wait()
        if not held:
            raise Refused("the tests run beside the checks did not hold")
    with ThreadPoolExecutor(max_workers=1) as pool:
        later = pool.submit(runs, root, tree, batch, after=after)
        try:
            yield
            held.append(True)
        finally:
            ended.set()
    try:
        here = later.result()[1]
    except (Refused, OSError, ValueError):
        return
    path = _path(root, batch)
    path.parent.mkdir(parents=True, exist_ok=True)
    head = git(tree, "rev-parse", "HEAD").stdout.strip()
    path.write_text(json.dumps({"head": head, "runs": here}, indent=1) + "\n", encoding="utf-8")


def kept(root, batch, head):
    """{command: [outcome or exit code, output]} of the checks run beside the submit at `head`; {} when none were."""
    path = _path(root, batch)
    try:
        found = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    except ValueError:
        return {}
    return found["runs"] if found.get("head") == head else {}


@contextmanager
def thrown_away(root, batch):
    """A submit of the batch: one that does not end done keeps no result of the checks run beside its tests, the
    batch's review folders put back as they were, so a refused one changes nothing there (U17)."""
    trees, k = trees_path(root), len(batch_findings.reviews(root, batch.name)) + 1
    files = [trees / ("%s-review-%d" % (batch.name, n)) / name for n, name in ((1, BASE), (k, KEPT))]
    before = {path: path.read_bytes() if path.is_file() else None for path in files}
    made = [path.parent for path in files if not path.parent.is_dir()]
    try:
        yield
    except BaseException:
        for path, held in before.items():
            if held is None:
                path.unlink(missing_ok=True)
            elif path.parent.is_dir():
                path.write_bytes(held)
        for folder in made:
            if folder.is_dir() and not any(folder.iterdir()):
                folder.rmdir()
        raise


def _indented(text):
    return "\n".join("    %s" % line if line.strip() else "" for line in text.splitlines()) or "    (no output)"


def _compared(here, base):
    """A check's outcome or exit code with the one it had at the base, which says its kind when that is the other
    (a base-runs.json of before b943 holds exits)."""
    other = "%s" if isinstance(here, str) == isinstance(base, str) else (
        "outcome %s" if isinstance(base, str) else "exit %s")
    return "%s: %s (base: %s)" % ("Outcome" if isinstance(here, str) else "Exit code", here, other % base)


def section(commands, here, base):
    """The brief's `## Runs`: each of `commands` with its outcome `here`, at the head, beside `base`'s, and its output."""
    return "\n\n".join("### `%s`\n\n%s\n\n%s" % (c, _compared(here[c][0], base[c]), _indented(here[c][1]))
                       for c in commands) or "none: [review] checks is empty"
