"""Handlers of features/pages.feature (i1536): the shop of pages_testing, which holds one artifact of each kind, written
for every scenario, and `work open <artifact name> --json` run for each artifact name the scenario's Givens stand for:
with a text of any kind every one of HELD, with an artifact status those that have one, with a requirement the
requirements, with an artifact mention the item `i2` that holds the mentions, with a mention that stands for the name
opened every one of HELD, with a name of an item the item `i1` that holds a requirement or, with a kept change that
touches a Python file, each item of CHANGED that cites one, with a name of a Python file each of PASSAGES the Givens are
of, with a name of a capability the capability `kitchen`, and with a name of no text each of NOTHING. With a name of a
requirement, each requirement of `REQUIREMENTS` the Givens are of, and with a name that stands for the id a requirement
retires, the requirement it replaced (i1557). A Then is checked on every page so given."""
import json
import re
import sys

import pages_testing as P

W = sys.modules["shop_work_queue_world"]
local = W.local
four = sys.modules["shop_world_four"].four   # loaded before the handlers, by the glob of world_*.py


# {a Given of a scenario that opens a requirement: the requirements it is true of}
REQUIREMENTS = {"the capability c1 has the requirement r1": P.PROGRESS, "the item i1 holds the requirement r1": P.BROUGHT,
                "the scenario s1 refers to the requirement id r2": ("kitchen#r2",),
                "the requirement r1 retires the requirement id r2": P.REPLACED,
                "the capability c1 withdraws the requirement id r2": P.RETIRED}


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"


def asked(step):
    """The artifact names the scenario opens, each with what its page is to give (None: what is not asked)."""
    said = " / ".join(W.scenario_texts(step))
    if "artifact name a1 stands for the requirement id" in said:
        return {h.name: h for h in P.HELD if h.artifact in P.REPLACED.values()}
    if "artifact name a1 identifies the requirement r1" in said:
        of = next(names for words, names in REQUIREMENTS.items() if words in said)
        return {h.name: h for h in P.HELD if h.artifact in of}
    if " touches the Python file " in said:
        return {item: None for item, files in P.CHANGED.items() if files}
    if "artifact name a1 identifies the Python file p1" in said:
        cites = " cites the item " in said
        return {name: None for name, passages in P.PASSAGES.items() if any(bool(by) == cites for _, _, by in passages)}
    if "artifact name a1 identifies the item i1" in said:
        return {"i1": None}
    if "artifact name a1 identifies the capability c1" in said:
        return {h.name: h for h in P.HELD if h.kind == "capability"}
    if "an artifact mention a1" in said and " stands for " not in said:
        return {"i2": None}
    if "artifact name a1 identifies no text" in said:
        return dict.fromkeys(P.NOTHING)
    return {h.name: h for h in P.HELD if "an artifact status" not in said or h.status}


@local("GivenK")
@local("GivenK_A")
@local("GivenDoes")
@local("GivenDoesNot")
@local("GivenIs")
def given(step):
    """Each artifact, name, mention and relation of a Given is one the shop of pages_testing holds already."""
    return None if mine(step) else False


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    P.write(step.repo)
    W.init(step.repo)
    P.history(step.repo)
    step.context["head"] = W.head(step.repo)
    step.context["pages"] = [(name, held, step.run("work", "open", name, "--json"))
                             for name, held in asked(step).items()]
    return None


def pages(step):
    """(the name opened, what its page is to give, the page the run returned) of each run."""
    out = []
    for name, held, done in step.context["pages"]:
        assert done.gave("returned"), (step.text, name, done.stderr)
        out.append((name, held, json.loads(done.stdout)["content"]))
        assert out[-1][2]["search_box"] == {"holds": None}, (step.text, name)     # every page has one (U21)
        assert out[-1][2]["home"] == {"for": "front page"}, (step.text, name)     # and this link (U22)
    assert out, step.text
    return out


def linked(page):
    """{the mention: the artifact its link opens} of a page's links."""
    return {link["for"]: link["opens"] for link in page["links"]}


def marked(page):
    """{each requirement a capability's page links: its progress, as the page's unbuilt marks tell it}."""
    marks = [mark["for"] for mark in page["unbuilt_marks"]]
    assert set(marks) <= set(linked(page)), page
    return {name: "unbuilt" if name in marks else "built" for name in linked(page) if "#" in name}


def marking(page):
    """[(the first line, the last line, the items)] of each passage of a Python file's page a link marks, in order."""
    out = {}
    for link in page["links"]:
        if "marks" in link:
            out.setdefault((link["marks"]["first"], link["marks"]["last"]), []).append(link["opens"])
    return [(*lines, items) for lines, items in sorted(out.items())]


def linked_back(page):
    """The artifact each link back of a page is for, in order."""
    return [link["for"] for link in page["links_back"]]


@local("ThenChangesNothing")
def then_changes_nothing(step):
    if not mine(step):
        return False
    assert all(run["changed"] == [] for run in W.runs(step)), step.text
    assert W.head(step.repo) == step.context["head"] and W.git(step.repo, "status", "--porcelain") == "", step.text
    return None


@local("ThenPrints")
def then_returns(step):
    """`returns the page p1`, the artifact name, the artifact kind, the artifact title, or `the link l1` or
    `the link back l1`, whose Then that follows says what it is for."""
    if not mine(step):
        return False
    for name, held, page in pages(step):
        if " the artifact name " in step.text:
            assert page["name"] == name, (step.text, page["name"])
        elif " the artifact kind " in step.text:
            assert page["kind"] == held.kind, (step.text, name, page["kind"])
        elif " the artifact title " in step.text:
            assert page["title"] == held.title, (step.text, name, page["title"])
        elif " the number of requirements " in step.text:
            progress = list(P.PROGRESS.values())
            count, want = ("built", progress.count("built")) if "`built`" in step.text else (
                "requirements", len(progress))
            assert page[count] == want, (step.text, name, page)
        elif " the link back " in step.text:
            assert page["links_back"], (step.text, name)
        elif " the link " in step.text and " is for this work page" in " / ".join(W.scenario_texts(step)):
            assert page["work"] == {"for": "work page"}, (step.text, name, page.get("work"))
        elif " the link " in step.text:
            assert page["links"], (step.text, name)
        else:
            assert re.search(r" the page p[12]\b", step.text), step.text
            assert page["opens"] == (held.artifact if held else name), (step.text, name, page["opens"])
    return None


def of_requirement(step, held, page):
    """Whether the Then is of what the page of a requirement gives beside its capability and its links back (i1557), and
    so it is on `page`: the words of the requirement, its one scenario and the test module that binds it, the item that
    brought it, the batch that delivered the item and the Python files of its commits, the requirement it replaced, the
    one in its place; of one the capability retires too, whose page links no other requirement of the capability."""
    if held is None or held.kind != "requirement":
        return False
    opened, opens = page["opens"], [link["opens"] for link in page["links"]]
    if " holds the requirement " in step.text:
        got, want = held.words in page["text"], True
    elif " holds the scenario " in step.text:
        got, want = [[line.strip() for line in said.splitlines()][-3:] for said in page["scenarios"]], [P.SCENARIO]
    elif " is for the test module " in step.text:
        got, want = P.module(step.repo) in opens, True
    elif "the link l1 is for the item " in step.text:
        got, want = [name for name in opens if name in P.CHANGED], [P.BROUGHT[opened][0]]
    elif " is for the batch " in step.text:
        got, want = [name for name in opens if re.fullmatch(r"batch-\d+", name)], [P.BROUGHT[opened][1]]
    elif " is for the Python file " in step.text:
        got, want = [n for n in opens if n.startswith(("utensils/", "drawer/"))], P.CHANGED[P.BROUGHT[opened][0]]
    elif " is for the requirement id " in step.text:
        got, want = [n for n in opens if "#" in n], [P.REPLACED[opened]]
    elif " is for the requirement " in step.text:
        got, want = [n for n in opens if "#" in n], [new for new, old in P.REPLACED.items() if old == opened]
    else:
        return False
    assert got == want, (step.text, opened, got, want, page)
    return True


@local("ThenDoes")
def then_does(step):
    """The page holds the text or the artifact status; the link is for the capability, the requirement or the
    artifact mention; the links back are one for each other artifact that names the opened one or holds it, and no
    other; the request is refused, naming the artifact name."""
    if not mine(step):
        return False
    if step.term in ("refuse", "name"):
        for name, _, done in step.context["pages"]:
            assert done.gave("refused"), (step.text, name, done.stdout)
            if step.term == "name":
                assert json.loads(done.stdout)["errors"][0]["names"] == ["artifact name:%s" % name], done.stdout
                assert name in done.stderr, (step.text, done.stderr)
        return None
    for name, held, page in pages(step):
        if of_requirement(step, held, page):
            continue
        if " holds the text " in step.text:
            assert held.words in page["text"], (step.text, name, page["text"])
            files = [*step.repo.rglob("*.md"), *(step.repo / name for name in P.PASSAGES)]
            file = next((p for p in files if p.read_text() == page["text"]), None)
            assert held.kind == "requirement" or file, (step.text, name, "not the whole text of a file")
        elif " is for this work page" in step.text:
            assert page["work"] == {"for": "work page"}, (step.text, name, page.get("work"))
        elif " holds the artifact status " in step.text:
            assert page["status"] == held.status, (step.text, name, page["status"])
        elif re.search(r"the link back l1 is for the (text|item) ", step.text):
            assert sorted(linked_back(page)) == sorted(P.NAMED_BY[page["opens"]]), (step.text, name, page["links_back"])
        elif re.search(r"the link l1 is for the item ", step.text):
            assert {link["opens"] for link in page["links"]} == {i for _, _, by in P.PASSAGES[name] for i in by}, (
                step.text, name, page["links"])
        elif re.search(r" for the Python file ", step.text):
            files = [link["opens"] for link in page["links"] if link["opens"].startswith(("utensils/", "drawer/"))]
            assert files == P.CHANGED[name], (step.text, name, page["links"])
        elif re.search(r"the unbuilt mark u1 is for the requirement ", step.text):
            assert marked(page) == P.PROGRESS, (step.text, name, page)
        elif " has the unbuilt mark " in step.text:
            assert page["unbuilt_marks"], (step.text, name, page)
        elif " holds the job statement " in step.text:
            assert {job["name"]: job["statement"] for job in page["jobs"]} == P.JOBS, (step.text, name, page)
        elif re.search(r" for the requirement ", step.text) and page["kind"] == "capability":
            assert {m: to for m, to in linked(page).items() if "#" in m} == {r: r for r in P.PROGRESS}, (
                step.text, name, page["links"])
        elif re.search(r" for the requirement ", step.text):
            assert linked(page).get("kitchen#r2") == "kitchen#r2", (step.text, name, page["links"])
        elif re.search(r" for the capability ", step.text):
            assert linked(page).get("kitchen") == "kitchen", (step.text, name, page["links"])
        elif re.search(r" for the artifact mention ", step.text):
            assert {m: linked(page).get(m) for m in P.MENTIONS} == P.MENTIONS, (step.text, page["links"])
        else:
            return False
    return None


@four("ThenDoes", "mark", "pages")     # a chain of the key, which `features vocab` finds
def then_marks(step):
    """The links of a Python file's page mark each passage an item's commit wrote last, and no other."""
    if not mine(step):
        return False
    for name, _, page in pages(step):
        assert marking(page) == [p for p in P.PASSAGES[name] if p[2]], (step.text, name, page["links"])
    return None


@local("ThenPrintsNot")
def then_returns_no_link(step):
    """No link for a mention of nothing, on a page that has links for the others; no link that marks a passage no
    commit of an item wrote last, on a page that has every line of it; no unbuilt mark for a requirement that is built,
    on a page that links it and marks the one that is not."""
    if not mine(step):
        return False
    for name, _, page in pages(step):
        if page["kind"] == "Python file":
            assert len(page["text"].splitlines()) == P.PASSAGES[name][-1][1], (step.text, name, page["text"])
            assert marking(page) == [p for p in P.PASSAGES[name] if p[2]], (step.text, name, page["links"])
            continue
        if page["kind"] == "capability":
            assert marked(page) == P.PROGRESS, (step.text, name, page)
            continue
        assert all(m in page["text"] for m in P.NOTHING) and linked(page), step.text
        assert not set(P.NOTHING) & set(linked(page)), (step.text, page["links"])
    return None
