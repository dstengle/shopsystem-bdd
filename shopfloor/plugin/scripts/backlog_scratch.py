"""The scratch copy of an item being readied (items r246, i1359): what `work batch start` finds of an item at its
opening, found by `work ready` while the item is still being shaped. A detached worktree of the base's HEAD under the
temporary directory, the lines of the undelivered items it depends on and its own laid there (spec_apply's `lay`, their
ids in `unbuilt:`) and the features of its own capabilities written again, nothing of it built; there batch_laid runs
the scenarios of its new lines alone, as the opening does, and a line one of which passes is a reason not to ready the
item. The rest of the opening's apply (the corpus, the catalogues, the annotations) changes no scenario and is left out,
and each line's parse is the readiness bar's, kept (spec_parse_cache). It is no check of the readiness bar (decision
0112): `work ready` makes it last, once the bar is met. A scratch copy whose scenarios cannot be run refuses nothing: a
warning says so, and the opening, which keeps its own check, says it again."""
import contextlib
import re
import tempfile
from pathlib import Path

import batch_generator
import batch_laid
import readiness_prerequisites
import spec_apply
from batch_git import git, offset, remove_tree

COMMAND = "work ready"
REASON = "scenario succeeding in a scratch copy"


def names(reasons):
    """What the refusal for the `reasons` of batch_laid's `passing` names: each requirement and its scenario."""
    found = [re.match(r'(\S+): its scenario "(.*)" passes on the lay', reason).groups() for reason in reasons]
    return list(dict.fromkeys(name for rid, title in found for name in ("requirement:%s" % rid, "scenario:%s" % title)))


@contextlib.contextmanager
def made(root):
    """The context folder of a detached worktree of `root`'s HEAD, removed afterwards whatever happens."""
    with tempfile.TemporaryDirectory(prefix="scratch-copy-") as folder:
        top = Path(folder).resolve() / "tree"
        try:
            git(root, "worktree", "add", "-q", "--detach", str(top), "HEAD")
            yield top / offset(root)
        finally:
            remove_tree(root, top)


def held(reason, pairs):
    """`reason` naming its line by the id the item's file holds, `pairs` the (id held, id laid) of its renumbering."""
    laid, said, rest = reason.partition(": ")
    return {new: old for old, new in pairs}.get(laid, laid) + said + rest


def passing(root, item, pairs=()):
    """(a reason for each new line of the item, retiring nothing and of no graph declaration, a scenario of which
    passes in a scratch copy of the item, naming both, the line by the id it had before the renumbering `pairs`; the
    warnings of a run that could not be made)."""
    fresh = batch_laid.fresh(item)
    if not fresh:
        return [], []
    before, item = readiness_prerequisites.laid(root, item)
    with made(root) as tree:
        for one in [*before, item]:
            spec_apply.lay(tree, one)
        try:
            for capability in spec_apply.ids([item]):
                spec_apply.generated(tree, capability, COMMAND)
        except batch_generator.Unresponsive as err:
            return [], ["its scenarios could not be written in a scratch copy: %s" % err]
        if not batch_laid.titles(tree, fresh):      # a guarantees capability's lines have none
            return [], []
        warnings, taken = [], []
        found = batch_laid.passing(root, tree, [item], warnings, taken=taken)
    # a line of a graph declaration (`taken`) is built by the lay, which the opening says; a run that stopped has none
    return [held(reason, pairs) for reason in found[0][1]] if found else [], [] if taken else warnings
