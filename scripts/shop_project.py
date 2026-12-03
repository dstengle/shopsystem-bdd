"""`work context keep <id> --project <folder>` (b1011, shop r21): a bounded context kept in the shop and founded in a
project folder of its own, a folder relative to the shop folder (the top level of the git repository of `--root`, the
root itself outside one). In one commit: the id kept in the shop's context configuration (shop_contexts), the shop
file `shop.toml` of the shop folder listing the project folder under the context's name (the last part of its id,
plumbing/shop_layout), and in the project folder, each one it does not hold already, the index file naming the id, the
layout file `context.toml` of the default layout, the shop directory holding the project's own context configuration
(its own id) and the pytest configuration `pytest.ini` (`founded`). A project folder the shop folder does not hold (one
that resolves outside it) is refused naming it, before anything is written (shop r22)."""
import os
from pathlib import Path

from plumbing import layout, shop_files, shop_layout
from plumbing.shop_refused import Refused

OUTSIDE = "project folder outside the shop folder"

INDEX = "---\nid: %s\nkind: bounded-context\nlanguage: codified-2\n---\n\n# %s\n"


def shop_folder(root):
    root = Path(root).resolve()
    return layout.top_level(root) or root


def layout_text():
    """The layout file of the default layout, each entry written out."""
    entries = ['%s = "%s"\n' % (key, layout.DEFAULT[key]) for key in layout.FOLDERS]
    return "".join(entries) + "code = [%s]\n" % ", ".join('"%s"' % c for c in layout.DEFAULT["code"])


def pytest_text():
    laid = layout.default()
    return "[pytest]\ntestpaths = %s\nbdd_features_base_dir = %s/\n" % (laid.tests.as_posix(), laid.features.as_posix())


def held(top, project):
    """The folder `project` of the shop folder `top`; refused, naming it, when the shop folder does not hold it."""
    folder = (top / project).resolve()
    if folder == top or not folder.is_relative_to(top):
        raise Refused("{names} is not a folder the shop folder %s holds: name a project folder inside it" % top,
                      reason=OUTSIDE, names=["project folder:%s" % project])
    return folder


def founded(root, ident, ids, project, render):
    """The id kept after `ids` (the configuration of `root`, written with `render`), listed in the shop file and
    founded in the folder `project`, all committed at once."""
    top = shop_folder(root)
    folder = held(top, project)
    rel = Path(os.path.relpath(folder, top)).as_posix()
    name = ident.rsplit("/", 1)[-1]
    data = shop_layout.read(top)
    entries = dict(data.get("contexts", {}), **{name: rel})
    laid = layout.default(folder)
    files = {Path(root).resolve() / layout.default().contexts_file: render(ids + [ident]),
             shop_layout.file(top): shop_layout.render(entries, data.get("record"))}
    new = {laid.index: INDEX % (ident, name), folder / layout.FILE: layout_text(), laid.contexts_file: render([ident]),
           folder / shop_layout.PYTEST: pytest_text()}
    files.update({path: text for path, text in new.items() if not path.exists()})

    def write():
        for path, text in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    rels = [Path(os.path.relpath(path, top)).as_posix() for path in files]
    shop_files.committed(top, rels, "work context keep: %s in %s" % (ident, rel), write)
    print("kept %s in %s" % (ident, rel))
    return 0
