"""The writes of a shop one after another (items r247, universal U24; i1893): a request that writes the shop holds its
bounded context's lock of writes, which the batch commands that write items hold too (batch_git's `writing`, `locked`),
from before the reading its write rests on (the next number, the item as it stands) to its commit, so two of them under
way at once both keep what they wrote.

`alone` wraps a command's handler so: every command of `work` but those `free` names, which write nothing, or run for
long and take the lock themselves for each write (`batch`, `ready` once its bar has run, `converse`), and those of
`spec` and `migrate` that write the shop. `held` is the lock itself, for a write made outside such a handler (the product
file's, an item's by a run); a thread that holds it already goes on."""
import contextlib

import batch_git
from plumbing import shop_layout
from plumbing.shop_refused import Refused

FREE = {"show", "list", "listing", "backlog", "open", "names", "display", "directives", "inspect", "locate", "watch",
        "batch", "ready", "converse"}
READS = {"context": ("list", "paths"), "epic": ("show", "roadmap", "note", "flow", "clusters")}


@contextlib.contextmanager
def held(root):
    """The lock of writes of the bounded context `root` (of a shop folder, its record context's); none in a folder of no git
    repository, where the write itself is refused."""
    try:
        root = shop_layout.recorded(root)
        lock = batch_git.writing(root)
    except (Refused, OSError):
        lock = contextlib.nullcontext()
    with lock:
        yield


def free(args):
    """Whether the command of `work` parsed as `args` takes no lock: a hook, one of `FREE` or a reading subcommand."""
    return getattr(args, "hook", False) or args.cmd in FREE or \
        getattr(args, "%s_cmd" % args.cmd, None) in READS.get(args.cmd, ())


def alone(handler, root):
    """`handler`, run while the lock of the bounded context `root` is held."""
    def run(args):
        with held(root):
            return handler(args)
    return run
