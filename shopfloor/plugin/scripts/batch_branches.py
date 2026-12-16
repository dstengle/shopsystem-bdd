"""The branch of a batch and of each of its tasks (decision 0165, b1027, batches r485-r488). Batch numbers are a
context's own, while branches and the remote's refs are the repository's: in a shop whose shop file lists at least two
bounded contexts, a batch's branch carries the context name it is opened in, `<context name>/batch-<n>`, and each
task's branch `<context name>/batch-<n>-<item>`, so two contexts' batches of one number never meet; a shop of one
context keeps `batch-<n>` and `batch-<n>-<item>`. The context name is the one the shop file at the top level of the
repository lists the context folder by (plumbing/shop_layout)."""
from pathlib import Path

from plumbing import layout, shop_layout


def context_name(root):
    """The name the shop file at the top level of the repository of the context folder `root` lists it by, when it
    lists at least two bounded contexts; else None."""
    top = layout.top_level(root)
    held = shop_layout.listed(top) if top is not None else {}
    if len(held) < 2:
        return None
    here = Path(root).resolve()
    return next((name for name, folder in held.items() if folder.resolve() == here), None)


def branch(root, name):
    """The branch of the batch `name` opened in the context folder `root`."""
    context = context_name(root)
    return "%s/%s" % (context, name) if context else name


def task_branch(batch_branch, item):
    """The branch of the task of `item` of the batch whose branch is `batch_branch`."""
    return "%s-%s" % (batch_branch, item.name)
