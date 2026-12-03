"""measure's record: one measurement as a record of kind `measurement`, its figures one JSON block in its body, a
batch's with its summary before it. Standard library only."""
import datetime
import json

from plumbing import layout, shop_files
from plumbing.transcripts import Refused


def today():
    return datetime.date.today().isoformat()


def directory(root):
    """The measurements' folder of the context at `root` (b1043)."""
    return layout.located(root).records / "measurements"


def path_of(root, name, date):
    return directory(root) / ("%s-%s.md" % (date, name))


def check_unwritten(root, name, date, replace):
    """The path of the measurement; refused when it exists and `replace` is not given."""
    path = path_of(root, name, date)
    if path.exists() and not replace:
        raise Refused("the measurement %s exists; --replace writes over it" % path.relative_to(root))
    return path


def text_of(root, name, date, figures, summary=""):
    try:
        context = shop_files.context_path(root)
    except shop_files.Refused as why:
        raise Refused(str(why)) from None
    head = ("---\nid: measurement/%s/%s-%s\nkind: measurement\nabout: bounded-context/%s\ndate: %s\n---\n\n"
            % (context, date, name, context, date))
    tables = "## Summary\n\n%s\n" % summary if summary else ""
    return "%s# Measurement of %s\n\n%s```json\n%s\n```\n" % (head, name, tables, json.dumps(figures, indent=2))


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
