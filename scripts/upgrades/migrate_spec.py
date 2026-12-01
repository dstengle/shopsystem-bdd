"""migrate's changes to spec/ and features/ (ids, Behaviour numbers, @holding), its rewrite of what names a moved
file or a renamed id (migration-tools r3, r4, r5, r10), and the kind of each file it leaves (upgrades r63)."""
import posixpath
import re
from pathlib import Path

from plumbing.migrate_layout import load_model, reid, tracked

from upgrades.migrate_upgrade_codified import without_tagged
from upgrades.migrate_upgrade_kinds import with_kind

FORMS = {"spec/decisions": "design-decision", "spec/capabilities": "capability"}     # a folder -> its files' form
BULLET_ID = re.compile(r"^- \[r(\d+)\]")


def number_behaviour(text, retired):
    """`text` with each Behaviour bullet that has no `[r<n>]` numbered, from one above the highest id ever used."""
    lines = text.split("\n")
    inside, bullets = False, []
    for i, line in enumerate(lines):
        if line.startswith("## "):
            inside = line[3:].strip().lower() == "behaviour"
        elif inside and line.startswith("- "):
            bullets.append(i)
    used = [int(m.group(1)) for i in bullets for m in [BULLET_ID.match(lines[i])] if m]
    highest = max(used + retired, default=0)
    for i in bullets:
        if not BULLET_ID.match(lines[i]):
            highest += 1
            lines[i] = "- [r%d] %s" % (highest, lines[i][2:])
    return "\n".join(lines)


def plan_capabilities(plan):
    model = load_model()
    for rel in tracked(plan.root):
        if rel.startswith("spec/capabilities/") and rel.endswith(".md"):
            text = plan.read(rel)
            data, _ = model.frontmatter(text)
            retired = [int(str(r).lstrip("r")) for r in model.as_list(data.get("retired"))]
            full = "capability/%s/%s" % (plan.context, Path(rel).stem)
            text = re.sub(r"^formulated_as:.*\n", "", text, count=1, flags=re.MULTILINE)      # model reads no formulated_as (r6)
            plan.texts[rel] = reid(plan, number_behaviour(text, retired), full)     # an id in another form follows (r9, r5)


def plan_holding(plan):
    """Delete each @holding scenario: `features deprecate` is removed and the generator owns the feature files
    (migration-tools r3@0.29, dropped)."""
    for rel in tracked(plan.root):
        if not (rel.startswith("features/") and rel.endswith(".feature")):
            continue
        text = plan.read(rel)
        kept = without_tagged(text, "@holding")
        if kept != text:
            plan.texts[rel] = kept


def plan_index(plan):
    if "spec/index.md" in tracked(plan.root):
        plan.texts["spec/index.md"] = reid(plan, plan.read("spec/index.md"), "bounded-context/" + plan.context)


LINK = re.compile(r"(\]\()([^)\s#]+)((?:#[^)\s]*)?\))")


def rewrite_text(plan, old_path, new_path, text):
    """`text`, the file at `old_path` that will be at `new_path`, with each reference to what moved or was renamed
    made to name its new place: a link (relative to the file), a repository path, an id in the frontmatter."""
    def link(m):
        target = m.group(2)
        if re.match(r"^([a-z][a-z0-9+.-]*:|/)", target):
            return m.group(0)
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(old_path), target))
        if resolved not in plan.moves:
            return m.group(0)
        relative = posixpath.relpath(plan.moves[resolved], posixpath.dirname(new_path) or ".")
        return m.group(1) + relative + m.group(3)
    text = LINK.sub(link, text)
    if plan.moves:
        paths = "|".join(re.escape(p) for p in sorted(plan.moves, key=len, reverse=True))
        text = re.sub(r"(?<![\w./-])(%s)(?![\w/-])" % paths, lambda m: plan.moves[m.group(1)], text)
    if text.startswith("---\n") and plan.renamed:
        end = text.find("\n---", 4)
        head = text[:end] if end > 0 else ""
        ids = "|".join(re.escape(i) for i in plan.renamed)
        if head:
            head = re.sub(r"(?<![\w./-])(%s)(?![\w-])" % ids, lambda m: plan.renamed[m.group(1)], head)
            text = head + text[end:]
    return text


def kinded(rel, text):
    """`text`, the file that will be at `rel`, with the kind of its file form where it is the index file, a
    design-decision or a capability (upgrades r63), as the upgrade step "kinds" writes it; else as it is."""
    folder, _, name = rel.rpartition("/")
    if rel == "spec/index.md":
        return with_kind(text, "index file")
    if folder in FORMS and name.endswith(".md") and not (folder == "spec/decisions" and name in ("index.md", "README.md")):
        return with_kind(text, FORMS[folder])
    return text


def plan_references(plan):
    """Rewrite what names a moved file or a renamed id, in every tracked text file, and give each its kind."""
    for old in tracked(plan.root):
        if old in plan.removes or plan.linked(old):     # a symbolic link is not the repository's text: never followed
            continue
        final = plan.moves.get(old, old)
        try:
            text = plan.texts.get(final) if final in plan.texts else plan.read(old)
        except UnicodeDecodeError:
            raw = (plan.root / old).read_bytes()
            named = [path for path in plan.moves if path.encode() in raw]
            if named:
                plan.failures.append("could not rewrite %s in %s: it is not UTF-8 text" % (", ".join(named), old))
            continue
        rewritten = kinded(final, rewrite_text(plan, old, final, text))
        if rewritten != text:
            plan.texts[final] = rewritten
    for path in plan.created:       # a file migrate wrote is tracked once the run has added it (r16): its references too
        if path in plan.texts:
            plan.texts[path] = rewrite_text(plan, path, path, plan.texts[path])
