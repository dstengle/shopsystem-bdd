"""The pull request review's findings (capability pr-review r8; workflow simplification plan 5, D9, D10, D13, D22):
the findings file (`pr-reviewer`'s reply, saved by the batch session), parsed in the findings form
(batch_findings_form) and refused once with every slip in it, and the record `.shop/batches/<n>/review-<k>.md` that
`work batch reviewed` renders from it.

A finding is `### <grade> <triage>: <title>` with `- item:` and `- where:` lines and free text; the record numbers it
`### f<m> ...`. A finding is open from its review on while it is `fix now`, until a later review says `fixed` or its
item leaves the batch. `parse(render(review), rel) == review`."""
import re
from dataclasses import dataclass, field
from pathlib import Path

import backlog_items
import batch_findings_form as form
import batch_git
import batch_plan
from batch_findings_form import GRADES, OUTSIDE, TRIAGES, Finding  # noqa: F401  (re-exported: read off this module)
from plumbing import layout, shop_files
from plumbing.shop_files import Refused

RESULTS = ("fix-now", "clean")


@dataclass
class Review:
    number: int
    batch: str
    ident: str
    pull_request: str
    head: str
    range: str
    result: str
    verdict: str
    findings: list = field(default_factory=list)
    earlier: dict = field(default_factory=dict)
    unnamed: list = field(default_factory=list, compare=False)   # (finding, the item it named outside the batch)


def _name(batch):
    return getattr(batch, "name", batch)


def quoted(subject):
    """A commit's subject in one pair of quotes, a `"` or `\\` in it escaped (review M4)."""
    return '"%s"' % subject.replace("\\", "\\\\").replace('"', '\\"')


def rel_of(root, batch_name, k):
    """The path of the batch's review `k`, as text from the context folder of `root`."""
    return layout.of(root).relative(batch_plan.folder_of(root, _name(batch_name)) / ("review-%d.md" % k))


def scratch(root, batch, k):
    """The review's scratch directory in the ignored worktrees directory: its brief, change and findings file."""
    return batch_git.trees_dir(root) / ("%s-review-%d" % (_name(batch), k))


def fixed(said):
    """Whether an earlier finding's status, as a review said it, is `fixed`, a status reason after it or not
    (review-guarantees r16): `fixed. Commit ... adds ...` is fixed, `not fixed: <why>` is not."""
    return re.match(r"fixed(?!\w)", said or "") is not None


def parse_findings(text, rel, items, in_batch, open_ids, unnamed=None, change=None):
    """(verdict, findings, earlier) of the agent's findings file (D9), checked against the batch's items, those still
    `in-batch`, the open findings it must answer and, given the batch's proposed `change` (batch_place's), the places
    it holds; refused once, as `<rel>: <every slip>` with the `reply outside the findings form` reason, naming each
    (review-guarantees r19-r21). Given the list `unnamed`, a finding not `fix now` that names an item outside the
    batch is kept with no item and (finding, item) appended to it (r14), not refused."""
    slip = form.Slips()
    sections = form.sections(text, slip)
    verdict = sections.get("Verdict", "").strip()
    if not verdict:
        slip("## Verdict is missing or empty")
    if "Findings" not in sections:
        slip("## Findings is missing (write `None.` under it when there are none)")
    findings = form.findings(sections.get("Findings", "None."), slip, numbered=False)
    earlier = form.earlier(sections.get("Earlier findings", ""), slip)
    for f in findings:
        if f.item is not None and f.item not in items and unnamed is not None and f.triage != "fix now":
            unnamed.append((f, f.item))
            f.item = None
        named = "review finding:%s" % f.title
        if f.item is not None and f.item not in items:
            slip("%s: - item: %s is not an item of the batch" % (f.title, f.item), named)
        elif f.triage == "fix now" and f.item not in in_batch:
            slip("%s: a fix now finding names - item: %s, not an item in-batch, whose branch its fix goes on" % (
                f.title, f.item or "-"), named)
        for place in change.unheld(f.where) if change and f.where else []:
            slip("%s: - where: %s is not a place the proposed change holds, a line in a hunk of its change to that "
                 "file (write `- where: -` of any other, and name the file in the finding's text)" % (f.title, place),
                 named, "place:%s" % place)
    for fid in sorted(set(earlier) - set(open_ids), key=lambda f: int(f[1:])):
        slip("## Earlier findings names %s, which is not an open finding of the brief" % fid)
    for fid in sorted(set(open_ids) - set(earlier), key=lambda f: int(f[1:])):
        slip("## Earlier findings does not answer %s (`- f<m>: fixed` or `- f<m>: not fixed: <why>`)" % fid)
    slip.refuse(rel)
    return verdict, findings, earlier


def _finding_text(f):
    head = "### %s%s %s: %s\n- item: %s\n- where: %s" % (
        "%s " % f.fid if f.fid else "", f.grade, f.triage, f.title, f.item or "-", f.where or "-")
    return head + ("\n%s" % f.body if f.body else "")


def render(review):
    head = ["id: %s" % review.ident, "kind: review", "batch: %s" % review.batch,
            "pull_request: %s" % review.pull_request, "head: %s" % review.head, "range: %s" % review.range,
            "result: %s" % review.result]
    findings = "\n\n".join(_finding_text(f) for f in review.findings) or "None."
    text = "---\n%s\n---\n\n# %s review %d\n\n## Verdict\n\n%s\n\n## Findings\n\n%s\n" % (
        "\n".join(head), review.batch, review.number, review.verdict, findings)
    if review.earlier:
        text += "\n## Earlier findings\n%s\n" % "".join("- %s: %s\n" % e for e in review.earlier.items()).rstrip("\n")
    return text


def parse(text, rel):
    data, body = shop_files.frontmatter(text)
    ident = data.get("id")
    m = re.fullmatch(r"review/.+/(batch-[1-9]\d*)/review-([1-9]\d*)", ident or "") if isinstance(ident, str) else None
    if not m:
        raise Refused("%s: id %r is not review/<context path>/batch-<n>/review-<k>" % (rel, ident))
    if data.get("kind") != "review":
        raise Refused("%s: kind %r is not review" % (rel, data.get("kind")))
    if data.get("batch") != m.group(1):
        raise Refused("%s: batch %r is not %s" % (rel, data.get("batch"), m.group(1)))
    if data.get("result") not in RESULTS:
        raise Refused("%s: result %r is not one of %s" % (rel, data.get("result"), ", ".join(RESULTS)))
    for key in ("pull_request", "head", "range"):
        if not isinstance(data.get(key), str) or not data[key]:
            raise Refused("%s: %s is not given" % (rel, key))
    title = "# %s review %s" % (m.group(1), m.group(2))
    if body.split("\n", 1)[0].strip() != title:
        raise Refused("%s: title: the body does not start with %r" % (rel, title))
    slip = form.strict(rel)
    sections = form.sections(body, slip)
    return Review(number=int(m.group(2)), batch=m.group(1), ident=ident, pull_request=data["pull_request"],
                  head=data["head"], range=data["range"], result=data["result"],
                  verdict=sections.get("Verdict", "").strip(),
                  findings=form.findings(sections.get("Findings", "None."), slip, numbered=True),
                  earlier=form.earlier(sections.get("Earlier findings", ""), slip))


def reviews(root, batch):
    """The batch's recorded reviews, by number; a `review-*.md` not named `review-<k>.md` is refused."""
    folder = batch_plan.folder_of(root, _name(batch))
    found = []
    for path in folder.glob("review-*.md"):
        rel = layout.of(root).relative(path)
        if not re.fullmatch(r"review-[1-9]\d*\.md", path.name):
            raise Refused("%s: id: the file name is not review-<k>.md" % rel)
        found.append(parse(shop_files.read(path, root), rel))
    return sorted(found, key=lambda r: r.number)


def _still_in(root, item):
    try:
        return backlog_items.find(root, item).status == "in-batch"
    except Refused:
        return False


def open_findings(root, batch):
    """The `fix now` findings no later review said `fixed` of, whose item is still `in-batch` (D10, D22); none of a
    batch that is merged or abandoned (review M2)."""
    plan = Path(root) / batch_plan.rel_of(root, _name(batch))
    if plan.is_file() and batch_plan.find(root, _name(batch)).status not in batch_plan.OPEN:
        return []
    found = {}
    for review in reviews(root, batch):
        for fid, said in review.earlier.items():
            if fixed(said):
                found.pop(fid, None)
        found.update({f.fid: f for f in review.findings if f.triage == "fix now"})
    return [f for f in found.values() if f.item and _still_in(root, f.item)]


def next_fid(root, batch):
    return max((int(f.fid[1:]) for r in reviews(root, batch) for f in r.findings), default=0) + 1
