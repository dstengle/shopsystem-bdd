"""items r84-r88 (b1094): an item linked to a report and unlinked from it. A report is an issue of the plugin's
repository in the stand-in gh (requests_world's issues file), `r<k>` its k-th; the item names it under `reports:`
(backlog_world's `write_item`), the report names the item by a comment whose mark says `linked` or `unlinked` and the
item's id, the last such comment of the item saying which holds. `work link report` and `work unlink` are run with
the stand-in gh; a name the Thens give the item or the report after the run (`i2`, `r2`) is the one the run kept."""
import re
import sys

F = sys.modules["shop_world_four"]
four, parts = F.four, F.parts
OWN = ("backlog",)
REPO = "dstengle/shopfloor"
MARK = re.compile(r"<!-- shop: (linked|unlinked) (item/\S+) -->")


B = sys.modules["shop_backlog_world"]


class _Lazy:
    """requests_world, loaded by requests_handlers after this module: looked up when a step first uses it."""
    def __getattr__(self, name):
        return getattr(sys.modules["shop_requests_world"], name)


R = _Lazy()


def _reports(step):
    return step.context.setdefault("reports", {})


def url_of(step, name):
    """The issue of the report `name`, opened in the stand-in gh the first time it is named."""
    found = _reports(step)
    if name not in found:
        found[name] = "https://github.com/%s/issues/%d" % (REPO, len(found) + 1)
        issues = R.issues(step)
        issues[found[name]] = {"title": "A report %s" % name, "body": "What the user saw.", "state": "OPEN",
                               "comments": []}
        R.write_issues(step, issues)
    return found[name]


def item_id(name):
    return "item/ex.com/prod/ctx/%s" % B.ident(name)


def names_item(step, report, item):
    """Whether the report's issue names the item: its last comment that marks the item says `linked`. The item is
    named by the id of its file, the one a run wrote (`i<n>`, b1097) once a Then bound it."""
    rel = B.item_rel(step.context, item)
    ident = "item/ex.com/prod/ctx/%s" % rel.rsplit("/", 1)[-1][:-3] if rel else item_id(item)
    said = [m.group(1) for c in R.issues(step)[url_of(step, report)]["comments"]
            for m in MARK.finditer(c.get("body") or "") if m.group(2) == ident]
    return bool(said) and said[-1] == "linked"


def item_reports(step, item):
    """The reports the item's file names under `reports:`."""
    return re.findall(r"https://\S+?(?=[,\]])", B.W().field(B.item_file(step, item), "reports") or "")


@four("GivenK", "report", *OWN)
def a_report(step):
    url_of(step, step.names[0])


@four("GivenDoes", "refer", *OWN)
@four("GivenDoesNot", "refer", *OWN)
def refers_given(step):
    """The item names the report (or does not), or the report names the item: written before the run."""
    (k1, n1), (_, n2) = parts(step)
    if step.template == "GivenDoesNot" or n2 is None:     # `the report r1 refers to no item` (b1093): none written
        url_of(step, n2 if k1 == "item" else n1)
        return
    if k1 == "item":
        had = step.context.get("item_fields", {}).get(n1, {}).get("reports", [])
        B.write_item(step, n1, reports=had + [url_of(step, n2)])
        return
    issues = R.issues(step)
    issues[url_of(step, n1)]["comments"].append(
        {"url": "%s#issuecomment-9%d" % (url_of(step, n1), len(issues)), "viewerDidAuthor": True,
         "body": "Linked to the backlog item %s.\n\n<!-- shop: linked %s -->" % (B.ident(n2), item_id(n2))})
    R.write_issues(step, issues)


@four("GivenDoesNot", "exist", *OWN)
def item_absent(step):
    """`the item i1 does not exist`: its file, if a Given wrote one, taken out, and none written before the run."""
    k, name = parts(step)[0]
    if k != "item":
        return False
    rel = step.context.setdefault("items", {}).setdefault(name, "%s/%s.md" % (B.BACKLOG, B.ident(name)))
    (step.repo / rel).unlink(missing_ok=True)


def _run(step, verb):
    item, report = re.search(r"\bthe item (i\d+)\b", step.text).group(1), re.search(r"\bthe report (r\d+)\b",
                                                                                     step.text).group(1)
    for text in B.W().scenario_texts(step):     # a name the Thens alone give: the one the run kept
        for later in re.findall(r"\bthe item (i\d+)\b", text):
            step.context.setdefault("items", {}).setdefault(later, "%s/%s.md" % (B.BACKLOG, B.ident(item)))
            step.context.setdefault("item_fields", {}).setdefault(later, step.context["item_fields"].get(item))
        for later in re.findall(r"\bthe report (r\d+)\b", text):
            _reports(step).setdefault(later, url_of(step, report))
    B.run_work(step, *verb, "--item", B.ident(item), "--report", url_of(step, report), env=R.env(step))


@four("WhenRuns", "`work link report`", *OWN)
def work_link_report(step):
    _run(step, ("link", "report"))


@four("WhenRuns", "`work unlink`", *OWN)
def work_unlink(step):
    _run(step, ("unlink",))


def _done(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    return done


@four("ThenDoes", "refer", *OWN)
@four("ThenDoesNot", "refer", *OWN)
def refers_then(step):
    """The item's file names the report under `reports:`, or the report's issue names the item (or not)."""
    (k1, n1), (_, n2) = parts(step)
    _done(step)
    held = url_of(step, n2) in item_reports(step, n1) if k1 == "item" else names_item(step, n1, n2)
    assert held == (step.template == "ThenDoes"), (step.text, R.issues(step) if k1 == "report" else
                                                   B.item_file(step, n1).read_text())


@four("ThenDoes", "write", *OWN)
def keeps_report(step):
    """`work` keeps the report: it posted on the report's issue, a comment that marks the item."""
    k, name = parts(step)[-1]
    if k != "report":
        return False
    _done(step)
    posted = [a for a in R.gh_calls(step) if a[:3] == ["issue", "comment", url_of(step, name)]]
    assert posted and MARK.search(posted[-1][posted[-1].index("--body") + 1]), (step.text, R.gh_calls(step))


@four("ThenPrints", "`work`", *OWN)
@four("ThenPrintsNot", "`work`", *OWN)
def shows_report(step):
    """`work show` printed the report's issue (or did not)."""
    k, name = F.kind(step.nps[0])
    if k != "report":
        return False
    out = _done(step).stdout
    assert (url_of(step, name) in out) == (step.template == "ThenPrints"), (step.text, out)


@four("ThenDoes", "name", *OWN)
def names_absent(step):
    """The refusal names the item no file holds, by its id."""
    k, name = parts(step)[-1]
    if k != "item" or (step.repo / B.item_rel(step.context, name)).exists():
        return False
    done = step.context["result"]
    assert re.search(r"\b%s\b" % B.ident(name), done.stdout + done.stderr), (step.text, done.stdout, done.stderr)
