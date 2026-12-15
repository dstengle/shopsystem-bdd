"""Handlers of the scenarios of features/pages.feature on an item's plain title and benefit (i1621, r72-r74): the shop of
pages_work_testing with the epics and product features of pages_upcoming_testing, each item given a plain title (r72)
or none (r73), and every page that links its items opened: the front page, the work page, each batch's, each epic's,
each product feature's and a requirement's. Each link for an item, and each entry of a page's lists that names an item
with a title, holds the item's plain title, else its title, and so does the requirement page's HTML. With a benefit
(r74), one item given one and its own page opened."""
import html
import json
import sys

import pages_upcoming_testing as U
import pages_work_testing as T
import spec_page_html
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
local = W.local
NAMED = ("for", "opens", "name", "id")     # the keys by which a page's entry names an artifact
OPENED = ["batch-14", "batch-15", "epic-20", "epic-21"]
GIVEN = "i40"       # the item given a benefit (r74)
HTML = ["kitchen#r2"]      # a requirement page i1 brought, its HTML checked as well as its JSON


def said(step):
    return " / ".join(W.scenario_texts(step))


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and any(words in said(step) for words in (" plain title ", " has the benefit ")))


def plain(name):
    return "Short <%s> & co" % name


def benefit(name):
    return "The soup of %s is <stirred> & kept warm." % name


def items(root):
    return sorted(path.stem for path in layout.default(root).backlog.glob("*.md"))


def given(root, name, key, text):
    """The item's file says `key: "text"` in its frontmatter."""
    path = layout.default(root).backlog / ("%s.md" % name)
    path.write_text(path.read_text().replace("\nkind: item\n", '\nkind: item\n%s: "%s"\n' % (key, text), 1))


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    T.write(step.repo, more=U.write)
    if " has the benefit " in said(step):
        given(step.repo, GIVEN, "benefit", benefit(GIVEN))
        asked = [("open", GIVEN, "--json")]
    else:
        for name in items(step.repo) if " has no plain title" not in said(step) else ():
            given(step.repo, name, "plain_title", plain(name))
        asked = [("open", "--json"), ("open", "--work", "--json"), *(("open", n, "--json") for n in OPENED),
                 *(("open", n, "--json") for n in HTML), *(("open", "--feature", f, "--json") for f in U.FEATURES)]
    for key, value in (("user.name", "someone"), ("user.email", "someone@example.com"), ("commit.gpgsign", "false")):
        W.git(step.repo, "config", key, value)     # the shop's history is written: its files changed since, committed
    W.init(step.repo)
    step.context["plain"] = [(args, step.run("work", *args)) for args in asked]
    return None


def pages(step):
    out = []
    for args, done in step.context["plain"]:
        assert done.gave("returned"), (step.text, args, done.stderr)
        out.append((args, json.loads(done.stdout)["content"]))
    return out


def entries(found):
    """Every object a page's JSON holds, at any depth."""
    if isinstance(found, dict):
        yield found
        found = list(found.values())
    for each in found if isinstance(found, list) else ():
        yield from entries(each)


@local("ThenPrints")
def then_returns(step):
    """`returns the page p2`: each page opened was returned."""
    if not mine(step):
        return False
    assert pages(step), step.text
    return None


@local("ThenDoes")
def then_does(step):
    """`the item i1 has the plain title p3` (the title t1, the benefit b2): what its file says; `the page p4 holds the
    plain title p3` (the title t1): every link and entry naming an item gives it; `holds the benefit b2`: the item's
    own page gives it."""
    if not mine(step):
        return False
    if step.text.startswith("the item "):     # the items the When gave a plain title or a benefit, or none, as the Givens say
        held = {name: (layout.default(step.repo).backlog / ("%s.md" % name)).read_text() for name in items(step.repo)}
        if " the benefit " in step.text:
            assert 'benefit: "%s"' % benefit(GIVEN) in held[GIVEN], (step.text, held[GIVEN])
        elif " the plain title " in step.text:
            assert all('plain_title: "%s"' % plain(n) in text for n, text in held.items()), step.text
        else:
            assert not any("plain_title:" in text for text in held.values()), step.text
        return None
    assert step.text.startswith("the page ") and " holds the " in step.text, step.text
    if " the benefit " in step.text:
        for args, page in pages(step):
            assert page["opens"] == GIVEN and page["benefit"] == benefit(GIVEN), (step.text, page)
        return None
    shown = {name: title(step.repo, name) if " has no plain title" in said(step) else plain(name)
             for name in items(step.repo)}
    checked = set()
    for args, page in pages(step):
        for entry in entries(page):
            name = next((entry[k] for k in NAMED if entry.get(k) in shown), None)
            if name is not None and ("title" in entry or "opens" in entry):     # a link for it, or an entry titled
                assert entry.get("title") == shown[name], (step.text, args, entry, shown[name])
                checked.add(args)
    linking = [args for args, _ in step.context["plain"] if args[1] != "--json"]     # each page but the front page
    assert set(linking) <= checked, (step.text, sorted(set(linking) - checked))
    for name in HTML:       # the HTML the person reads gives each item it links as its JSON does, never its long title
        page = spec_page_html.opened(step.repo, name)
        linked = {link["opens"] for link in page.links if link["opens"] in shown}
        assert linked, (step.text, name)
        for item in linked:
            assert html.escape(shown[item]) in page.html, (step.text, name, item, shown[item])
            assert shown[item] == title(step.repo, item) or html.escape(title(step.repo, item)) not in page.html, (
                step.text, name, item)
    return None


def title(root, name):
    """The title of the item `name`, its file's `# ` heading."""
    text = (layout.default(root).backlog / ("%s.md" % name)).read_text()
    return next(line[2:].strip() for line in text.splitlines() if line.startswith("# "))
