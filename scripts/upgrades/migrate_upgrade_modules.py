"""The 0.46.0 upgrade step "modules" (b920, upgrades r49; decision 0153): each part of the domain model is named a
module in its files, and a file already in its form is kept as it is.
- a model file `spec/model/<x>.md` written in the model form: its id `model/<context>/<x>` -> `module/<context>/<x>`,
  its `area:` line out, its kind `module` (core, supporting, generic or none) or `port`, its `imports:` (`[]` when
  it had none) (`model`);
- a vocabulary file `spec/vocabulary/<x>.md` but the shared layer written in the vocabulary form: `area:` ->
  `module:`, else `module: <x>` (`vocabulary`);
- a capability in a module (its `area:`, else its name naming a model file: spec_read's `module_of`) written in the
  capability form: `area:` -> `module:`, `specifies:` the service its module's model declares (else one of its name)
  or its guarantees when it had none, and no empty `## ` section but `## Behaviour` (`capability`); one in no module is left alone;
- `spec/index.md`'s `## Composition` written in the index form over the rewritten files (spec_composition, read on a
  copy of `spec/`: the header `| module | kind | capabilities |`, each kind its model file's);
- `.shop/modules.toml`'s key `modules = [...]` renamed `files = [...]` (decision 0151's table)."""
import re
import shutil
import tempfile
from pathlib import Path

import spec_composition
import spec_read

from upgrades.migrate_upgrade_ids import Changes

NAME = "modules"
SHARED = "shared"
HEAD = re.compile(r"(?s)\A---\n(.*?)\n---")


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
    rows = [re.sub(r"^id:\s*model/", "id: module/", r) for r in _drop(rows, "area")]
    rows = _set(rows, "kind", "port" if _value(rows, "kind") == "port" else "module", after=("id",))
    if _value(rows, "imports") is None:
        rows = _set(rows, "imports", "[]", after=("kind",))
    return "---\n" + "\n".join(rows) + rest


def vocabulary(text, name):
    """A module's vocabulary file `text` in the vocabulary form."""
    split = _head(text)
    if split is None:
        return text
    rows, rest = split
    module = _value(rows, "module") or _value(rows, "area") or name
    return "---\n" + "\n".join(_set(_drop(rows, "area"), "module", module, after=("id",))) + rest


def _specifies(root, rows, name, module):
    if _value(rows, "group") == "guarantees":
        return "the %s guarantees" % name
    import backlog_model_module
    return "service %s" % backlog_model_module.service(root, module, name)


def _no_empty(text):
    """`text` without a `## ` section holding nothing but blank lines, its Behaviour aside: a capability whose every id
    is retired keeps it, as spec check asks of every capability."""
    kept = re.sub(r"(?ms)^## (?![ \t]*(?i:behaviour)[ \t]*\n)[^\n]*\n(?:[ \t]*\n)*(?=^## |\Z)", "", text)
    return text if kept == text else kept.rstrip("\n") + "\n"


def capability(root, path):
    """The capability file at `path` in the capability form, or its text when it is in no module."""
    text = path.read_text()
    module, split = spec_read.module_of(root, path), _head(text)
    if module is None or split is None:
        return text
    rows, rest = split
    rows = _set(_drop(rows, "area"), "module", module, after=("group", "narrator", "title", "id"))
    if _value(rows, "specifies") is None:
        rows = _set(rows, "specifies", _specifies(root, rows, path.stem, module), after=("module",))
    return _no_empty("---\n" + "\n".join(rows) + rest)


def _composed(root, texts):
    """spec/index.md with its Composition in the index form over the spec as `texts` leave it, or None."""
    index = root / "spec" / "index.md"
    if not index.is_file():
        return None
    with tempfile.TemporaryDirectory() as scratch:
        copy = Path(scratch)
        shutil.copytree(root / "spec", copy / "spec")
        for rel, text in texts.items():
            if rel.startswith("spec/"):
                (copy / rel).write_text(text)
        return spec_composition.composed(copy, index.read_text())


def plan(root):
    root = Path(root)
    changes = Changes()
    changes.notes = []
    spec = root / "spec"
    for path in sorted((spec / "model").glob("*.md")):
        changes.texts["spec/model/%s" % path.name] = model(path.read_text())
    for path in sorted((spec / "vocabulary").glob("*.md")):
        if path.stem != SHARED:
            changes.texts["spec/vocabulary/%s" % path.name] = vocabulary(path.read_text(), path.stem)
    for path in sorted((spec / "capabilities").glob("*.md")):
        changes.texts["spec/capabilities/%s" % path.name] = capability(root, path)
    composed = _composed(root, changes.texts)
    if composed is not None:
        changes.texts["spec/index.md"] = composed
    toml = root / ".shop" / "modules.toml"
    if toml.is_file():
        changes.texts[".shop/modules.toml"] = re.sub(r"(?m)^modules(\s*=)", r"files\1", toml.read_text())
    for rel in list(changes.texts):
        if (root / rel).read_text() == changes.texts[rel]:
            del changes.texts[rel]
    return changes
