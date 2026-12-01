"""The modules folder of a bounded context (decision 0155, b931): `spec/modules/`, which holds the domain model's module
files, a driven port's too, named here for every reader and writer. A repository not upgraded to 0.47.0 holds its model
files in the old modules folder `spec/model/`: every reader of the model refuses it (`OldFolder`, b927, checking r183,
parsing r32), with `spec/modules/` beside it or not, until `shop migrate upgrade` moves the files
(upgrades.migrate_upgrade_modules_folder, which alone names the old folder beside this). An old folder that holds no
model file is none."""
import os
from pathlib import Path

from plumbing.shop_refused import Refused

NAME, OLD_NAME = "modules", "model"     # each a folder right under spec/
FOLDER, OLD = "spec/" + NAME, "spec/" + OLD_NAME


class OldFolder(Refused):
    """The refusal of a specification whose model files are in the old modules folder, read by no reader."""

    def __init__(self):
        super().__init__("{names} is the modules folder of a release before 0.47.0: run shop migrate upgrade",
                         reason="old modules folder", names=["old modules folder:%s/" % OLD])


def found(root):
    """The modules folder of the context at `root`, relative to it: `spec/modules`, or None where none is there, a
    context with no domain model; refused where the old modules folder holds a model file."""
    try:
        held = os.listdir(os.path.join(str(root), OLD))
    except OSError:     # no old modules folder
        held = []
    if any(name.endswith(".md") for name in held):
        raise OldFolder
    return FOLDER if os.path.isdir(os.path.join(str(root), FOLDER)) else None


def rel_folder(root):
    """The modules folder of the context at `root`, relative to it, `spec/modules` where none is there."""
    return found(root) or FOLDER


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
