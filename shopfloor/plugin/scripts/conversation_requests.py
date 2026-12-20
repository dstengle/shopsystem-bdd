"""The context requests and requirements a session is told of by name (items r113, r114, r116; b17): each live
request under the context's requests folder with its title (its file's `# <title>` heading) and status, the ones not
delivered, refused or withdrawn for the SessionStart names table (conversation_names), and the group title of a
requirement `<capability>#r<n>` read off its capability file's `### [g<n>] <title>` heading, for a message a session
displays (conversation_display). Standard library only, as the conversation's hooks are."""
import re

import request_text
from plumbing import layout
from plumbing.shop_files import read

CLOSED = ("delivered", "refused", "withdrawn")
HEADING = re.compile(r"(?m)^# (\S.*)$")
GROUP = re.compile(r"^###? \[([gr][1-9]\d*)\] (\S.*)$")
LINE = re.compile(r"^- \[(r[1-9]\d*)\] ")


def titled(root):
    """(name, title, status) of each live request of the context of `root`, by the number in its name."""
    out = []
    for name, status, _, _ in request_text.requests(root):
        found = HEADING.search(read(request_text.folder(root) / ("%s.md" % name), root))
        out.append((name, found.group(1).strip() if found else "", status or ""))
    return out


def open_rows(root):
    """(name, title, status) of each request not delivered, refused or withdrawn (items r114)."""
    return [row for row in titled(root) if row[2] not in CLOSED]


def titles(root):
    """{name: title} of every live request (items r116)."""
    return {name: title for name, title, _ in titled(root) if title}


def group_title(root, capability, requirement):
    """The title of the group of `<capability>#<requirement>`, or its own, in the context's capability file; None when the file or
    the requirement is not there."""
    path = layout.located(root).capability(capability)
    if not path.is_file():
        return None
    group = None
    for line in path.read_text(encoding="utf-8").splitlines():
        heading = GROUP.match(line)
        if heading:
            group = heading.group(2).strip()
            if heading.group(1) == requirement:     # in no group: its own title (i1760)
                return group
            continue
        held = LINE.match(line)
        if held and held.group(1) == requirement:
            return group
    return None
