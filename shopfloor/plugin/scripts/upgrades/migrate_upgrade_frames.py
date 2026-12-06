"""The 0.32.0 upgrade step "verb frames" (migration-tools g25; design 2026-11-07-verb-frames, call 6). `plan` computes
every change and writes none:
- each term entry of `spec/index.md`'s `## Glossary` and of each capability's `## Terms` whose category is one of
  plugin 0.31's has it written as its part of speech, by `spec_lexicon.relabel` (`kind` -> `noun`, `event` -> `verb`,
  `condition of stage` -> `adjective of stage`); nothing else in a file changes;
- `notes`, read off the relabelled spec laid on a scratch copy (migrate_upgrade_scratch): each verb that needs a `Frame:` (v_t11) or whose
  `Frame:` does not read (v_t13) and each relational condition (v_t12), by file. It rewords no line: a session writes
  the frames. The lines that do not parse are the upgrade step "the controlled language 4"'s to report, in the one
  grammar there is."""
import re
from pathlib import Path

import spec_lexicon
import spec_rgl_vocab
from plumbing import layout

from upgrades import migrate_upgrade_scratch
from upgrades.migrate_upgrade_ids import Changes

NAME = "verb frames"
LABEL = re.compile(r"^(- \*\*.+?\*\*\s*\()([^)]*)(\)\s*:)", re.DOTALL)


def _entries(text, heading):
    """`text` in chunks, each a bullet of its `## <heading>` section with its indented continuation lines (as
    spec_lexicon._bullets joins them) or one other line, with whether it is such a bullet."""
    out, inside = [], False
    for line in text.splitlines(True):
        if line.startswith("## "):
            inside = line[3:].strip() == heading
        if inside and out and out[-1][1] and line[:1].isspace() and line.strip():
            out[-1][0] += line
        else:
            out.append([line, inside and line.startswith("- ")])
    return out


def relabelled(text, heading):
    """`text` with each entry of its `## <heading>` section given its part of speech, its label on the bullet's line
    or on a continuation line; other lines as they were."""
    out = []
    for chunk, bullet in _entries(text, heading):
        found = LABEL.match(chunk) if bullet else None
        label = found and spec_lexicon.relabel(found.group(2))
        out.append(chunk[:found.start(2)] + label + chunk[found.end(2):] if label else chunk)
    return "".join(out)


def sources(root):
    """(path relative to root, heading) of each file holding term entries."""
    lay = layout.located(root)
    out = [(lay.relative(lay.index), "Glossary")] if lay.index.is_file() else []
    return out + [(lay.relative(p), "Terms") for p in sorted(lay.capabilities.glob("*.md"))]


def frames(lexicon, outer=frozenset()):
    """Each verb with no frame (v_t11), each whose frame does not read (v_t13) and each relational condition (v_t12):
    the message names its file."""
    return ["%s: %s %s, %s" % (NAME, code, term, message) for code, term, message in spec_lexicon.problems(lexicon, outer)
            if code in ("v_t11", "v_t12", "v_t13")]


def plan(root):
    root = Path(root)
    changes = Changes()
    for rel, heading in sources(root):
        text = (root / rel).read_text()
        if relabelled(text, heading) != text:
            changes.texts[rel] = relabelled(text, heading)
    if not layout.located(root).spec.is_dir():
        return changes
    with migrate_upgrade_scratch.laid(root, changes.texts) as copy:
        changes.notes = frames(spec_lexicon.read(copy), spec_rgl_vocab.outer(copy))
    return changes
