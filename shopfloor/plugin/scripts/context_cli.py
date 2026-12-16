"""Whether a bounded context has a command line (i1668): the `cli:` field of its index file's frontmatter, written by
hand as `language:` and `imports:` are, `cli: absent` saying it has none (a web app, whose operations a browser
requests over HTTP); a context whose index file has no such field, or any other value, has one (`present`). A context
with no command line needs no operation table in a CLI adapter contract and no withholding (items r168), an apply
writes none (applying r78), and spec check's adapter rules v_a1-v_a4 do not apply to it (checking r225)."""
from plumbing import layout
from plumbing.frontmatter import frontmatter

ABSENT, PRESENT = "absent", "present"


def cli(root):
    """`absent` when the index file of the context at `root` says `cli: absent`, else `present`; the file read with no
    stat of it first, as the readiness bar's copy counts them (test_readiness_speed)."""
    try:
        text = layout.located(root).index.read_text(encoding="utf-8")
    except (FileNotFoundError, NotADirectoryError, IsADirectoryError):
        return PRESENT
    data, _ = frontmatter(text)
    return ABSENT if str(data.get("cli") or "").strip().lower() == ABSENT else PRESENT


def absent(root):
    """True when the context at `root` has no command line."""
    return cli(root) == ABSENT
