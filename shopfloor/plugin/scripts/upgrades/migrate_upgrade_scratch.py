"""The scratch copy an upgrade step reads a context of an earlier release through (b927): `laid`, a copy of the
context's `spec/` in the forms the plugin reads, the files of the old modules folder in `spec/modules/`, each model
file, vocabulary file and capability naming its module by `module:` and the index file's Composition table headed
`module`, the rest of the context's top folder linked beside it, so that every reader outside this package reads one
layout alone. A step reads the copy and writes its changes to the context's own paths. The three forms are the 0.46.0
step's (migrate_upgrade_modules), which writes them in the context; a file already in its form is kept as it is:
- a model file in the model form: its id `model/<context>/<x>` -> `module/<context>/<x>`, its old field out, its kind
  `module` (core, supporting, generic or none) or `port`, its `imports:` (`[]` when it had none) (`model`);
- a vocabulary file but the shared layer in the vocabulary form: the old field -> `module:`, else `module: <x>`
  (`vocabulary`);
- a capability in a module (its `module:` or old field, module_field's `module_of`, else its name naming a model file)
  in the capability form: `module:`, `specifies:` the service its module's model declares (else one of its name) or its
  guarantees when it had none, and no empty `## ` section but `## Behaviour` (`capability`); one in no module is left
  alone."""
import re
import shutil
import tempfile
from contextlib import contextmanager
from pathlib import Path

import backlog_model_module
import spec_modules
from plumbing import layout
from plumbing.frontmatter import frontmatter

from upgrades import module_field

SHARED = "shared"
HEAD = re.compile(r"(?s)\A---\n(.*?)\n---")
OLD_HEADER = re.compile(r"(?m)^\|[ \t]*%s[ \t]*\|(?=[ \t]*kind[ \t]*\|)" % module_field.OLD)


def _head(text):
    """(frontmatter lines, the rest after them) of `text`, or None without a frontmatter."""
    found = HEAD.match(text)
    return (found.group(1).split("\n"), text[found.end(1):]) if found else None


def _value(rows, key):
    return next((r.split(":", 1)[1].strip() for r in rows if r.startswith(key + ":")), None)


def _set(rows, key, value, after=()):
    """`rows` with `key: value` in place of the key's row, else after the last row of `after` that is there, else last."""
    row = "%s: %s" % (key, value)
    if _value(rows, key) is not None:
        return [row if r.startswith(key + ":") else r for r in rows]
    at = max([i + 1 for i, r in enumerate(rows) if any(r.startswith(a + ":") for a in after)] or [len(rows)])
    return rows[:at] + [row] + rows[at:]


def _drop(rows, key):
    return [r for r in rows if not r.startswith(key + ":")]


def model(text):
    """A model file's `text` in the model form, or `text` without a frontmatter."""
    split = _head(text)
    if split is None:
        return text
    rows, rest = split
    rows = [re.sub(r"^id:\s*model/", "id: module/", r) for r in _drop(rows, module_field.OLD)]
    rows = _set(rows, "kind", "port" if _value(rows, "kind") == "port" else "module", after=("id",))
    if _value(rows, "imports") is None:
        rows = _set(rows, "imports", "[]", after=("kind",))
    return "---\n" + "\n".join(rows) + rest


def vocabulary(text, name):
    """The vocabulary file `text` of the layer `name` in the vocabulary form; the shared layer's as it is."""
    split = _head(text)
    if split is None or name == SHARED:
        return text
    rows, rest = split
    module = _value(rows, "module") or _value(rows, module_field.OLD) or name
    return "---\n" + "\n".join(_set(_drop(rows, module_field.OLD), "module", module, after=("id",))) + rest


def _specifies(copy, rows, name, module):
    if _value(rows, "group") == "guarantees":
        return "the %s guarantees" % name
    return "service %s" % backlog_model_module.service(copy, module, name)


def _no_empty(text):
    """`text` without a `## ` section holding nothing but blank lines, its Behaviour aside: a capability whose every id
    is retired keeps it, as spec check asks of every capability."""
    kept = re.sub(r"(?ms)^## (?![ \t]*(?i:behaviour)[ \t]*\n)[^\n]*\n(?:[ \t]*\n)*(?=^## |\Z)", "", text)
    return text if kept == text else kept.rstrip("\n") + "\n"


def capability(copy, path):
    """The capability file at `path` in the capability form, its module and service read off the model of `copy`, or
    its text when it is in no module."""
    text = path.read_text()
    split, named = _head(text), module_field.module_of(frontmatter(text)[0])
    module = named or (path.stem if spec_modules.path(copy, path.stem).is_file() else None)
    if module is None or split is None:
        return text
    rows, rest = split
    rows = _set(_drop(rows, module_field.OLD), "module", module, after=("group", "narrator", "title", "id"))
    if _value(rows, "specifies") is None:
        rows = _set(rows, "specifies", _specifies(copy, rows, path.stem, module), after=("module",))
    return _no_empty("---\n" + "\n".join(rows) + rest)


def _rewrite(path, text):
    if text != path.read_text():
        path.write_text(text)


def _moved(copy):
    """The files of the copy's old modules folder put in its modules folder, one of the same name there kept."""
    old, new = copy / spec_modules.OLD, copy / spec_modules.FOLDER
    if not old.is_dir():
        return
    new.mkdir(exist_ok=True)
    for path in sorted(old.iterdir()):
        if not (new / path.name).exists():
            path.rename(new / path.name)
    shutil.rmtree(old)


def _formed(copy):
    """Each file of the copy's `spec/` in the form the plugin reads, the model files first: a capability's service is
    read off them."""
    _moved(copy)
    lay = layout.located(copy)
    for path in spec_modules.files(copy):
        _rewrite(path, model(path.read_text()))
    for path in sorted(lay.vocabulary.glob("*.md")):
        _rewrite(path, vocabulary(path.read_text(), path.stem))
    for path in sorted(lay.capabilities.glob("*.md")):
        _rewrite(path, capability(copy, path))
    index = lay.index
    if index.is_file():
        _rewrite(index, OLD_HEADER.sub("| module |", index.read_text()))


@contextmanager
def laid(root, texts=()):
    """The root of a scratch copy of the context at `root`, its `spec/` with `texts` ({path: text}) written in it and
    then in the forms the plugin reads; every other entry of the top folder linked."""
    root, texts = Path(root), dict(texts)
    with tempfile.TemporaryDirectory(prefix="upgrade-") as scratch:
        copy, lay = Path(scratch), layout.located(root)
        spec = lay.relative(lay.spec)
        if lay.spec.is_dir():
            shutil.copytree(lay.spec, copy / spec)
        for entry in root.iterdir():
            if entry.name != Path(spec).parts[0]:
                (copy / entry.name).symlink_to(entry.resolve(), target_is_directory=entry.is_dir())
        for rel, text in texts.items():
            if rel.startswith(spec + "/"):
                (copy / rel).parent.mkdir(parents=True, exist_ok=True)
                (copy / rel).write_text(text)
        _formed(copy)
        yield copy
