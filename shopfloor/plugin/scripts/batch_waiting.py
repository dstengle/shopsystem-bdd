"""The reopened tasks of a batch (batches r559, r560, r569, i1834, i1842): a `done` task of an item that depends on an
amended item, set `running` again by `work batch amend`, which waits for the amended item's own task to be finished, or that item parked,
before it is finished again. What it waits for is kept on its own branch, in the amendment's commit there, as a
`Waits-For: <item>` trailer (`TRAILER`), so that it stands or falls with the amendment. A commit made on the branch after it, as a repair's, takes
the task out of its wait: an agent has the task then, and its own finish follows. A dependent's task still being built
when the amendment comes is no reopened task: its implementer's finish follows, so its commit has no such trailer."""
import batch_queries
from batch_git import git

TRAILER = "Waits-For"


def waits_for(root, batch, task):
    """The names of the items the reopened `task` waits for, the last amended first: those the amendments at its
    branch's head name, none where it is not running again."""
    if task.status != "running":
        return []
    out = git(root, "log", "--first-parent", "--format=%%H%%x09%%(trailers:key=%s,valueonly,separator=%%x2c)" % TRAILER,
              "%s..%s" % (batch.forked_from, task.branch)).stdout
    found = []
    for line in out.splitlines():
        named = line.partition("\t")[2].strip()
        if not named:
            break
        found += [n for n in named.split(",") if n not in found]
    return found


def ready(root, batch, item):
    """The reopened tasks that waited for `item`, its task now finished or itself parked, in plan order: each waits
    for it and for no other whose own task, of an item still `in-batch`, is not finished."""
    held = batch_queries.tasks(root, batch)
    unfinished = {t.item for t in held if t.status != "done"} - {item}
    waits = [(t, waits_for(root, batch, t)) for t in held if t.item != item]
    return [t for t, names in waits if item in names and not unfinished & set(names)]
