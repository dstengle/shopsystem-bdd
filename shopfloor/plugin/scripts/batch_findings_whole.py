"""`work batch read-findings <batch> [--finding f<n>]` (reviews.read findings, review-guarantees r25-r31, i1792): the
open review findings of a batch, or the one named, open or not, each whole for the one who fixes it. A finding is in
the read object form (batch_read_form's `review_findings`), with its place (`- where:`), its finding text and the
excerpt of its place: the lines each `<path>:<line>` of it names with `AROUND` lines on each side, numbered, as the
batch's branch holds the file; None where the finding has no place, or its place no line the branch holds. A finding no
review of the batch holds is refused with the `review finding outside the batch` reason, naming it; a batch with no open
finding gives none. A reading only: nothing is changed."""
import backlog_items
import batch_git
import batch_place
import batch_plan
import batch_read_form
from plumbing.domain_envelope import Response
from plumbing.shop_files import Refused

OUTSIDE = "review finding outside the batch"
AROUND = 3


class Excerpts:
    """The excerpts of places in the files of `batch`'s branch."""

    def __init__(self, root, batch):
        self.root, self.branch = root, batch.branch
        self.change = batch_place.Change(root, batch, batch.branch)

    def lines(self, path):
        """The lines of the file `path` names on the branch; none of one it does not hold, or that is no text."""
        for told in self.change.told(path):
            try:
                return batch_git.git(self.root, "cat-file", "blob", "%s:%s" % (self.branch, told)).stdout.splitlines()
            except (batch_git.GitFailed, UnicodeDecodeError):
                continue
        return []

    def of(self, where):
        """The excerpt of the `- where:` value `where`, one part for each place in it; None when it has none."""
        parts = []
        for m in batch_place.PLACE.finditer(where or ""):
            lines, first = self.lines(m.group(1)), int(m.group(2))
            last = min(int(m.group(3) or first), len(lines))
            if not 1 <= first <= last:
                continue
            start, end = max(first - AROUND, 1), min(last + AROUND, len(lines))
            parts.append("%s on %s:\n%s" % (m.group(1), self.branch, "\n".join(
                "%*d: %s" % (len(str(end)), n, lines[n - 1]) for n in range(start, end + 1))))
        return "\n\n".join(parts) or None


def whole(root, batch, fid=None):
    """The findings of the batch's reviews that are `open`, or the one `fid` names, each with its excerpt."""
    found = batch_read_form.review_findings(root, batch)
    kept = [f for f in found if (f["status"] == "open" if fid is None else f["id"] == fid)]
    if fid is not None and not kept:
        raise Refused("%s: {names}: %s" % (batch.name, OUTSIDE), reason=OUTSIDE, names=["review finding:%s" % fid])
    excerpts = Excerpts(root, batch)
    return [dict(f, excerpt=excerpts.of(f["place"])) for f in kept]


def _item(root, name):
    try:
        return backlog_items.label(backlog_items.find(root, name))
    except Refused:
        return name


def said(root, finding):
    """The finding as text: its heading as its review's record has it, then its status, item, place and review, its
    text and its excerpt."""
    head = "### %s %s %s: %s\n- status: %s\n- item: %s\n- where: %s\n- review: %s" % (
        finding["id"], finding["grade"], finding["triage"], finding["title"], finding["status"],
        ", ".join(_item(root, i) for i in finding["cites"]) or "-", finding["place"] or "-", ", ".join(finding["in"]))
    text = "\n%s" % finding["finding text"] if finding["finding text"] else ""
    return head + text + ("\n\n%s" % finding["excerpt"] if finding["excerpt"] else "")


def cmd_read_findings(args):
    batch = batch_plan.find(args.root, args.batch)
    found = whole(args.root, batch, args.finding)
    print("\n\n".join(said(args.root, f) for f in found) or "%s has no open review finding" % batch.name)
    return Response("returned", {"batch": batch.name, "review findings": found})


def add_parser(cmds):
    s = cmds.add_parser("read-findings", help="read each open review finding of a batch, or one of its findings, whole: "
                                              "its item, place, text and the lines at its place on the batch's branch")
    s.add_argument("batch", help="the batch, as batch-<n>")
    s.add_argument("--finding", metavar="f<n>", help="the one review finding to read, open or not")
