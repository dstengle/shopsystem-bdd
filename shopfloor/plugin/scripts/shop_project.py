"""`work context keep <id> --project <folder> [--purpose <context purpose>]` (b1011, shop r29, r30, r32, i1652): a
bounded context kept in the shop and founded in a project folder of its own, a folder relative to the shop folder (the
top level of the git repository of `--root`, the root itself outside one). In one commit: the id kept in the shop's
context configuration (shop_contexts), the shop file `shop.toml` of the shop folder listing the project folder under
the context's name (the last part of its id, plumbing/shop_layout), and in the project folder, each one it does not
hold already, the context scaffold `migrate init` writes (upgrades/migrate_init's `scaffold`: the index file with its
title, imports and context purpose, the universal conditions, the modules, vocabulary and capabilities folders, the
shop directory, the scenario conftest; `scaffolded`), the layout file `context.toml` of the default layout, the
project's own context configuration (its own id) and the pytest configuration `pytest.ini` (`founded`). An id kept
already is completed so in its project folder, an index file it holds given the title and imports it lacks
(`completed`) and the context purpose, given one, under its `## Purpose` when it holds none (`purposed`). A project
folder the shop folder does not hold (one that resolves outside it) is refused naming it, before anything
is written (shop r22)."""
import os
from pathlib import Path

from plumbing import layout, shop_files, shop_layout
from plumbing.shop_refused import Refused

OUTSIDE = "project folder outside the shop folder"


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


def scaffolded(ident, folder, purpose):
    """{path: text} of the context scaffold of `ident` in `folder` (migrate_init's, with its scenario conftest)."""
    from upgrades import migrate_init
    laid = layout.default(folder)
    files = {folder / rel: text for rel, text in migrate_init.scaffold(ident, purpose, laid).items()}
    files[laid.scenarios / "conftest.py"] = migrate_init.CONFTEST_TEXT
    files[laid.features / ".gitkeep"] = ""
    return files


def completed(text, name):
    """The text of an index file kept already, its front matter given the title and the imports it lacks (shop r32)."""
    head, sep, rest = text.partition("\n---\n")
    if not text.startswith("---\n") or not sep:
        return text
    lines = head.split("\n")
    lines += ["title: %s" % name] if not any(line.startswith("title:") for line in lines) else []
    lines += ["imports: [base, request]"] if not any(line.startswith("imports:") for line in lines) else []
    return "\n".join(lines) + sep + rest


def purposed(text, purpose):
    """The text of an index file kept already given the context purpose `purpose` under its `## Purpose`, the heading
    added where it has none, when it holds no purpose text yet (shop r30, i1652)."""
    said = purpose.strip() if purpose else ""
    lines = text.split("\n")
    if not said:
        return text
    if "## Purpose" not in lines:
        return text.rstrip("\n") + "\n\n## Purpose\n\n%s\n" % said
    at = lines.index("## Purpose")
    end = next((i for i in range(at + 1, len(lines)) if lines[i].startswith("#")), len(lines))
    if any(line.strip() for line in lines[at + 1:end]):
        return text
    return "\n".join(lines[:at + 1] + ["", said] + lines[end:])


def founded(root, ident, ids, project, render, purpose=None):
    """The id kept after `ids` (the configuration of `root`, written with `render`), listed in the shop file and
    founded in the folder `project` with the context scaffold, each file it does not hold already, all committed at
    once; an id kept already (shop r32) is completed there, the shop file listing its name under that folder."""
    top = shop_folder(root)
    folder = held(top, project)
    rel = Path(os.path.relpath(folder, top)).as_posix()
    name = ident.rsplit("/", 1)[-1]
    data = shop_layout.read(top)
    entries = dict(data.get("contexts", {}), **{name: rel})
    laid = layout.default(folder)
    files = {layout.of(root).contexts_file: render(ids if ident in ids else ids + [ident]),
             shop_layout.file(top): shop_layout.render(entries, data.get("record"))}
    new = {**scaffolded(ident, folder, purpose), folder / layout.FILE: layout_text(),
           laid.contexts_file: render([ident]), folder / shop_layout.PYTEST: pytest_text()}
    files.update({path: text for path, text in new.items() if not path.exists()})
    if laid.index.is_file():
        files[laid.index] = purposed(completed(laid.index.read_text(encoding="utf-8"), name), purpose)
    files = {path: text for path, text in files.items()
             if not path.is_file() or path.read_text(encoding="utf-8") != text}
    if not files:
        print("kept %s in %s already" % (ident, rel))
        return 0

    def write():
        for path, text in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    rels = [Path(os.path.relpath(path, top)).as_posix() for path in files]
    shop_files.committed(top, rels, "work context keep: %s in %s" % (ident, rel), write)
    print("kept %s in %s" % (ident, rel))
    return 0
