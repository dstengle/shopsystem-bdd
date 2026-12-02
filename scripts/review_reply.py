"""The reply of `pr-reviewer` read from its dispatch's transcript (b697, review-guarantees r13): the relay of a
dispatch's reply to the session that dispatched it escapes `<`, `>` and `&`, so a findings file that session saves is
not the reply as given; the transcript holds it as given. Its reply is the text of its last assistant row that holds
text (`reply`); the transcript is the one `--reply` names, else the newest pr-reviewer dispatch of the session's store
(Claude Code's project directory of the root, measure_batch_read's) whose prompt names the review's brief and that
follows it (`found`, b1005): started after the brief was written, its first row's time after the brief's, and finished,
its meta file saying `finished` or its last row an assistant row that ended its turn; a reviewer still running, or one
dispatched on an earlier brief written to the same path, has given no reply to it."""
import datetime
import json

from measure_batch_read import project_dir
from plumbing.shop_files import Refused
from plumbing.transcripts import json_rows, moment

AGENT = "pr-reviewer"


def _text(content):
    """The text of a message's content: a string, or its text blocks joined."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
    return ""


def _message(row):
    return row.get("message") if isinstance(row.get("message"), dict) else row


def reply(path, command):
    """The text of the last assistant row of the transcript `path` that holds text; refused, naming the file, when
    it has none or does not read."""
    try:
        rows = json_rows(path)
    except (OSError, Refused) as failed:
        raise Refused("%s: the transcript %s does not read: %s" % (command, path, failed)) from None
    texts = [t for t in (_text(_message(r).get("content")) for r in rows if r.get("type") == "assistant") if t.strip()]
    if not texts:
        raise Refused("%s: the transcript %s holds no reply" % (command, path))
    return texts[-1]


def _prompt(path):
    """The text of the transcript's first user row, '' when it has none or does not read."""
    try:
        rows = json_rows(path)
    except (OSError, Refused):
        return ""
    return next((_text(_message(r).get("content")) for r in rows if r.get("type") == "user"), "")


def _meta(meta):
    try:
        data = json.loads(meta.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _pr_reviewer(data):
    kind = data.get("agentType")
    return isinstance(kind, str) and kind.split(":")[-1] == AGENT


def follows(path, data, written):
    """Whether the dispatch of the transcript `path` (its meta `data`) started after `written` and has finished."""
    try:
        rows = json_rows(path)
        stamp = next((r["timestamp"] for r in rows if r.get("timestamp")), None)
        started = moment(stamp, path) if stamp else None
    except (OSError, Refused):
        return False
    if started is None or started <= written:
        return False
    last = _message(rows[-1]) if rows[-1].get("type") == "assistant" else {}
    return data.get("finished") is True or last.get("stop_reason") == "end_turn"


def found(root, brief):
    """The newest transcript of a pr-reviewer dispatch in the session's store whose prompt names `brief` and that
    follows it, else None."""
    names = {str(brief), str(brief.resolve())}
    where = project_dir(root)
    if not where.is_dir() or not brief.is_file():
        return None
    written = datetime.datetime.fromtimestamp(brief.stat().st_mtime, datetime.UTC)
    hits = []
    for meta in where.rglob("agent-*.meta.json"):
        path, data = meta.with_name(meta.name[:-len(".meta.json")] + ".jsonl"), _meta(meta)
        if path.is_file() and _pr_reviewer(data) and any(n in _prompt(path) for n in names) and follows(
                path, data, written):
            hits.append((path.stat().st_mtime, str(path), path))
    return max(hits)[2] if hits else None
