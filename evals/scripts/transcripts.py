"""The transcripts of an attempt's agents, read from Claude Code's transcript store, which is evals' own to locate:
`projects/` of `$CLAUDE_CONFIG_DIR`, else of `~/.claude`, one `<session>.jsonl` a session, in a folder of its project.

`reached` tells each tool call of a session that names a folder the agent may not read, or another attempt's folder."""
import json
import os
import re
from pathlib import Path

import prepare


def store():
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects"


def rows(session):
    """(the transcript's file, a row of it) of the transcript of `session` and of its subagents', each row a JSON
    object."""
    found = []
    for path in sorted(store().glob("*/%s.jsonl" % session)) + sorted(store().glob("*/%s/**/*.jsonl" % session)):
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict):
                found.append((path, row))
    return found


def reached(session, denied, own):
    """Each tool call of `session` that names a denied folder or another attempt's, as `<the transcript>: <tool>: <the
    folder>`."""
    home, named = str(Path.home()), [str(d) for d in denied]
    named += [short + d[len(home):] for d in named if d.startswith(home + os.sep) for short in ("~", "$HOME")]
    outside = re.compile("|".join([re.escape(d) + r"(?![\w.-])" for d in named]
                                  + [prepare.PREFIX + r"(?!%s)\w+" % re.escape(own[len(prepare.PREFIX):])]))
    found = []
    for path, row in rows(session):
        content = (row.get("message") or {}).get("content") if isinstance(row.get("message"), dict) else None
        for block in content if isinstance(content, list) else []:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                found += ["%s: %s: %s" % (path, block.get("name"), m) for m in
                          outside.findall(json.dumps(block.get("input"), ensure_ascii=False))]
    return found
