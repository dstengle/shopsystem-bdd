"""What a shop's repository gives the agent that answers for the shop: its skills, a folder each under
`.claude/skills/` holding a `SKILL.md`, as Claude Code finds a project's skills, and the person's directives, a file
each under `.shop/directives/`, `<n>.md`, as the shop's `work directive` writes them: a frontmatter whose `status` is
`live`, `promoted` or `dropped`, a title `# directive-<n>` and the person's words as `>` lines."""
from pathlib import Path

SKILLS = (".claude", "skills")
DIRECTIVES = (".shop", "directives")


def skills(repository):
    """The name of every skill of the shop whose repository is `repository`, by name."""
    folder = Path(repository).joinpath(*SKILLS)
    if not folder.is_dir():
        return []
    return sorted(p.name for p in folder.iterdir() if (p / "SKILL.md").is_file())


def _directive(path):
    """The (name, status, words) of the directive file at `path`, or None when it is not one."""
    text = path.read_text()
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        return None
    head, body = text[4:].split("\n---\n", 1)
    fields = dict(line.split(":", 1) for line in head.splitlines() if ":" in line)
    status = fields.get("status", "").strip()
    words = [line[2:] if line.startswith("> ") else line[1:] for line in body.splitlines() if line.startswith(">")]
    return "directive-%s" % path.stem, status, "\n".join(words).strip()


def live_directives(repository):
    """The (name, words) of every directive of the shop whose status is `live`, by number."""
    folder = Path(repository).joinpath(*DIRECTIVES)
    files = sorted((p for p in folder.glob("*.md") if p.stem.isdigit()), key=lambda p: int(p.stem)) \
        if folder.is_dir() else []
    found = [_directive(p) for p in files]
    return [(name, words) for name, status, words in filter(None, found) if status == "live"]
