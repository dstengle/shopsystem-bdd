"""The modules folder of a bounded context (decision 0155, b931): `spec/modules/`, which holds the domain model's module
files, a driven port's too, named here for every reader and writer. A repository not upgraded to 0.47.0 yet, with the
old folder `spec/model/` and no `spec/modules/`, is read and written in the folder it has, so that its batches run
before its upgrade moves the files (upgrades.migrate_upgrade_modules_folder); one with neither is written in
`spec/modules/`. It imports no other module of scripts/."""
import os
from pathlib import Path

NAME, OLD_NAME = "modules", "model"     # each a folder right under spec/
FOLDER, OLD = "spec/" + NAME, "spec/" + OLD_NAME
NAMES = (NAME, OLD_NAME)


def found(root):
    """The modules folder of the context at `root`, relative to it: `spec/modules`, or `spec/model` where only the old
    folder is there; None where neither is, a context with no domain model."""
    return next((rel for rel in (FOLDER, OLD) if os.path.isdir(os.path.join(str(root), rel))), None)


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
