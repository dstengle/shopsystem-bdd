"""Drift between the vocabulary and the rest of a context with a domain model (checking r227-r230, i1682, i1699), each
a warning naming what drifted, as (code, subject, message):

- `w_unnamed_object`: an object of the domain model that no vocabulary entry whose part of speech is noun or proper
  noun means and no noun of an imported pack names;
- `w_location_definition`: an entry whose definition (its gloss, before its fields) names a file or a folder and
  nothing of what the thing is, as "A file under `spec/decisions/`.";
- `w_unseen_id_form`: an entry whose definition names an id form (a letter and `<n>`, as `i<n>`) that no id of the
  context follows: no file or folder of its specification or shop folder is named by one, and no text of theirs
  holds one (the shop folder's worktrees left out);
- `w_unrevised_term`: a term a design-decision lists under `revises:` whose entry was last written (git blame) in a
  commit before the one that added the design-decision, or before the design-decision not yet committed.

Warnings, not violations: an entry of a live context may wait to be written again."""
import os
import re
import subprocess

import domain_model
import spec_packs
import spec_vocabulary
from model_parse import as_list, frontmatter
from plumbing import layout

UNNAMED, LOCATION, UNSEEN, UNREVISED = ("w_unnamed_object", "w_location_definition", "w_unseen_id_form",
                                       "w_unrevised_term")
FIELDS = re.compile(r"(?:^|\s)(?:Forms|Plural|Not|This|Redefines|Frame|Values(?: \([^)]*\))?):")
PATH = re.compile(r"`[^`]*(?:/|\.[a-z]{2,4})[^`]*`|\S*/\S*")
FILLER = {"a", "an", "the", "one", "each", "its", "their", "file", "files", "folder", "folders", "directory", "under",
          "in", "at", "of", "as", "kept", "lives", "written", "named", "by", "where", "which", "that", "is", "are",
          "it", "and", "or", "on", "to", "with", "stored", "saved", "held", "found", "n"}
ID_FORM = re.compile(r"(?<![A-Za-z0-9<>-])([a-z][a-z-]*)<n>")
TEXTS = (".md", ".toml", ".feature", ".json", ".jsonl", ".txt")
NEVER = "0" * 40


def definition(entry):
    """The gloss of an entry: its text after the element and before its first field."""
    return FIELDS.split(entry.text, 1)[0].strip()


def located_only(text):
    """True when `text` names a path and, the paths taken out, says nothing but where a thing is kept."""
    if not PATH.search(text):
        return False
    rest = PATH.sub(" ", re.sub(r"<[^>]*>", " ", text)).lower()
    return set(re.findall(r"[a-z]+", rest)) <= FILLER


def forms(text):
    """Each id form a definition names, as its prefix (`i` of `i<n>`), in order."""
    return list(dict.fromkeys(ID_FORM.findall(text)))


def _walk(lay):
    """(folder, names of its folders, names of its files) under the specification and the shop folder, the
    worktrees and `.git` pruned."""
    skip = {str(lay.worktrees)}
    for top in (lay.spec, lay.shop):
        for folder, dirs, files in os.walk(top):
            dirs[:] = sorted(d for d in dirs if d != ".git" and os.path.join(folder, d) not in skip)
            yield folder, dirs, sorted(files)


def _id(prefix):
    return re.compile(r"(?<![A-Za-z0-9-])%s\d+(?![A-Za-z0-9])" % re.escape(prefix))


def followed(root, prefixes):
    """The prefixes of `prefixes` some id of the context follows: a file's or folder's name first, then any text."""
    lay, pending = layout.located(root), {p: _id(p) for p in prefixes}
    for _, dirs, files in _walk(lay):
        for name in dirs + [os.path.splitext(f)[0] for f in files]:
            for p in [p for p, pattern in pending.items() if pattern.match(name)]:
                del pending[p]
    for folder, _, files in _walk(lay) if pending else ():
        for name in (f for f in files if f.endswith(TEXTS)):
            try:
                with open(os.path.join(folder, name), encoding="utf-8", errors="ignore") as handle:
                    text = handle.read()
            except OSError:
                continue
            for p in [p for p, pattern in pending.items() if pattern.search(text)]:
                del pending[p]
            if not pending:
                return set(prefixes)
    return set(prefixes) - set(pending)


def _git(root, *args):
    done = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else None


def _line(root, entry):
    """The line number of an entry in its vocabulary file, or None."""
    lines = (root / entry.where).read_text(encoding="utf-8").splitlines()
    head = "- **%s**" % entry.term
    return next((n for n, line in enumerate(lines, 1) if line.startswith(head)), None)


def _written(root, entry):
    """The commit that last wrote an entry's line, NEVER when it is not committed, None outside git."""
    n = _line(root, entry)
    out = _git(root, "blame", "--porcelain", "-L", "%d,%d" % (n, n), "--", entry.where) if n else None
    return out.split(" ", 1)[0] if out else None


def predates(root, entry, decision):
    """True when the entry was last written in a commit before the one that added the design-decision's file (any
    commit, the file not yet committed)."""
    written = _written(root, entry)
    if written in (None, NEVER):
        return False
    added = (_git(root, "log", "--diff-filter=A", "--format=%H", "-1", "--", str(decision)) or "").strip()
    if not added:
        return True
    return written != added and _git(root, "merge-base", "--is-ancestor", written, added) is not None


def _unnamed(model, found, packed=()):
    """Each object of the model that no noun or proper noun entry means and no noun of an imported pack (its kinds,
    `packed`, or a function giving them, called only when an object no entry means is left: the packs are read only
    then, so a readiness bar's copy stats `spec/index.md` no more often, b430) names (checking r230)."""
    named = {(e.element.module, e.element.id) for e in found if e.element and e.element.kind == "object"
             and spec_vocabulary.part(e.label) in ("noun", "proper noun")}
    left = [(name, obj) for name, obj in sorted(model.objects.items()) if (obj.module, name) not in named]
    packed = set(packed()) if left and callable(packed) else packed
    for name, obj in left:
        if name not in packed:
            yield (UNNAMED, name, "%s: the object %s of the domain model has no noun or proper noun entry in the "
                   "vocabulary and no imported pack's noun names it (write `- **<word>** (noun) → object %s.`)" % (
                       obj.where.rpartition(":")[0] or obj.where, name, name))


def _unseen(root, found):
    named = {e: forms(definition(e)) for e in found}
    seen = followed(root, {p for ps in named.values() for p in ps})
    for e, prefixes in named.items():
        for p in prefixes:
            if p not in seen:
                yield (UNSEEN, e.term, "%s: the definition of %s names the id form %s<n>, which no id follows" % (
                    e.where, e.term, p))


def _unrevised(root, found):
    lay = layout.located(root)
    for path in sorted(lay.decisions.glob("*.md")) if lay.decisions.is_dir() else ():
        for word in as_list(frontmatter(path.read_text(encoding="utf-8"))[0].get("revises")):
            for e in (e for e in found if e.term == str(word)):
                if predates(root, e, lay.relative(path)):
                    yield (UNREVISED, e.term, "%s: the entry of %s predates the design-decision %s, which revises "
                           "it (write the entry again)" % (e.where, e.term, path.stem))


def problems(root):
    """The four warnings of the context at `root`, sorted; none with no domain model."""
    if not domain_model.exists(root):
        return []
    root = layout.located(root).folder
    found = spec_vocabulary.entries(root)
    out = list(_unnamed(domain_model.load(root), found, lambda: spec_packs.kinds(root)))
    out += [(LOCATION, e.term, "%s: the definition of %s says only where a file lives, nothing of what %s is" % (
        e.where, e.term, e.term)) for e in found if located_only(definition(e))]
    out += list(_unseen(root, found)) + list(_unrevised(root, found))
    return sorted(set(out))
