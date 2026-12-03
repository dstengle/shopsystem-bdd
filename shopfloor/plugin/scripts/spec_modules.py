"""The modules folder of a bounded context (decision 0155, b931): `spec/modules/`, which holds the domain model's module
files, a driven port's too, named here for every reader and writer. A repository not upgraded to 0.47.0 holds its model
files in the old modules folder `spec/model/`: every reader of the model refuses it (`OldFolder`, b927, checking r183,
parsing r32), with `spec/modules/` beside it or not, until `shop migrate upgrade` moves the files
(upgrades.migrate_upgrade_modules_folder, which alone names the old folder beside this). The refusal names the folder
by its path from the top folder of the repository, so an adapter spec's and its parent's are told apart, and says the
move by hand where no upgrade step mends it (b994). An old folder that holds no model file is none."""
import os
from pathlib import Path

from plumbing import layout
from plumbing.shop_refused import Refused

NAME, OLD_NAME = "modules", "model"     # each a folder right under the spec folder
# as a context folder of the default layout holds them
FOLDER, OLD = ((layout.default().spec / name).as_posix() for name in (NAME, OLD_NAME))


class OldFolder(Refused):
    """The refusal of a specification whose model files are in the old modules folder, read by no reader."""

    def __init__(self, root):
        at, lay = _from_top(root), layout.located(root)
        new, old = (lay.relative(lay.spec / name) for name in (NAME, OLD_NAME))
        super().__init__("{names} is the modules folder of a release before 0.47.0: run shop "
                         "migrate upgrade; where no upgrade step is pending, or a model file is still there after it, "
                         "move the file to %s%s/ by hand, merging it into a file of its name there (paths from the top "
                         "folder)" % (at, new),
                         reason="old modules folder", names=["old modules folder:%s%s/" % (at, old)])


def _from_top(root):
    """The path of `root` from the top folder of its repository, its last slash with it; "" for the top folder, and
    where `root` is in no repository (a scratch copy)."""
    from plumbing.migrate_write import top_level
    root = Path(root).resolve()
    top = top_level(root)
    here = "." if top is None else Path(os.path.relpath(root, top)).as_posix()
    return "" if here == "." else here + "/"


def found(root):
    """The modules folder of the context at `root`, relative to it: `spec/modules`, or None where none is there, a
    context with no domain model; refused where the old modules folder holds a model file."""
    lay = layout.located(root)
    try:
        held = os.listdir(lay.spec / OLD_NAME)
    except OSError:     # no old modules folder
        held = []
    if any(name.endswith(".md") for name in held):
        raise OldFolder(root)
    return lay.relative(lay.spec / NAME) if (lay.spec / NAME).is_dir() else None


def rel_folder(root):
    """The modules folder of the context at `root`, relative to it, `spec/modules` where none is there."""
    return found(root) or layout.located(root).relative(layout.located(root).spec / NAME)


def folder(root):
    """The path of the modules folder of the context at `root`."""
    return Path(root) / rel_folder(root)


def exists(root):
    """Whether the context at `root` has a modules folder, so a domain model."""
    return found(root) is not None


def rel(root, module):
    """The path of the model file of `module` relative to `root`."""
    return "%s/%s.md" % (rel_folder(root), module)


def path(root, module):
    """The path of the model file of `module` under `root`, there or not."""
    return Path(root) / rel(root, module)


def files(root):
    """The paths of the model files of the context at `root`, sorted."""
    return sorted(folder(root).glob("*.md"))
