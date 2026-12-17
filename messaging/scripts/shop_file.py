"""The shop file of this bounded context: the `shop.toml` found up from the context's folder that lists it, a context
folder of its `[contexts]` being that folder; its `record` names the shop's record context, whose context folder is the
shop's repository when no repository is registered for the shop."""
import tomllib
from pathlib import Path

NAME = "shop.toml"


def _read(path):
    try:
        return tomllib.loads(path.read_text())
    except (OSError, tomllib.TOMLDecodeError):
        return None


def _folders(path, shop):
    contexts = shop.get("contexts")
    if not isinstance(contexts, dict):
        return {}
    return {name: (path.parent / folder).resolve() for name, folder in contexts.items() if isinstance(folder, str)}


def of(root):
    """The shop file that lists the bounded context in `root`, found in `root` or a folder above it; None when none
    does."""
    root = Path(root).resolve()
    for folder in (root, *root.parents):
        path = folder / NAME
        shop = _read(path) if path.is_file() else None
        if shop is not None and root in _folders(path, shop).values():
            return path
    return None


def record_folder(root):
    """The context folder of the record context of the shop file that lists the bounded context in `root`; None when
    no shop file lists it or its record context has no context folder."""
    path = of(root)
    if path is None:
        return None
    shop = _read(path)
    return _folders(path, shop).get(shop.get("record"))
