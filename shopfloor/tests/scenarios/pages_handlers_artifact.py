"""Handlers of the scenarios of features/pages.feature on the data of an artifact and the front end of an artifact's
page (i1859, r104-r108; i1846, r130): the shop of pages_artifact_testing, and its pages' server asked over HTTP, as the
front end and a browser ask, for each artifact name the scenario's Givens are true of: with an artifact field every one
the shop of pages_testing holds, with a status those that have one, with an origin the item `i20`, with a connection each
artifact of CONNECTED, with a name of no text each of NOTHING, with a front end each name of PAGES of the kind the
artifact name identifies. Tried before pages_handlers.py's, which take any step of the feature."""
import re
import sys
import tomllib
from urllib.parse import quote

import pages_artifact_testing as A
import pages_data_testing as T
import pages_testing as P
from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
local = W.local


def said(step):
    return " / ".join(W.scenario_texts(step))


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and ("reads the data of the artifact name" in said(step) or "this artifact page has the front end" in said(step)))


def names(step):
    text = said(step)
    if "identifies no text" in text:
        return P.NOTHING
    if "an origin " in text:
        return [A.ITEM]
    if "a connection " in text:
        return list(A.CONNECTED)
    return [held.name for held in P.HELD if held.status or "an artifact status" not in text]


def state(step):
    """What an answer that changes nothing leaves: the last commit, and every file outside git's own, as it was."""
    files = {str(p.relative_to(step.repo)): (p.read_bytes(), p.stat().st_mtime_ns) for p in step.repo.rglob("*")
             if p.is_file() and ".git" not in p.relative_to(step.repo).parts}
    return W.head(step.repo), files


@local("WhenRequests")
def when_read(step):
    if not mine(step):
        return False
    A.write(step.repo)
    step.context["before"] = state(step)
    step.context["answers"] = {name: A.read(step.repo, name) for name in names(step)}
    return None


sys.modules["vocab"].handler("WhenRequests", "pages.read artifact data")(when_read)     # claims `features vocab --check` sees


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    A.write(step.repo)
    kind = re.search(r"the artifact name a1 identifies the ([\w-]+) ", said(step)).group(1)
    step.context["pages"] = {name: T.asked(step.repo, "/" + quote(name)) for name in A.PAGES[kind]}
    return None


def data(step):
    """{a name asked for: the data object answered}."""
    answers = step.context["answers"]
    assert answers and all(status == 200 for status, _ in answers.values()), (step.text, answers)
    return {name: found for name, (_, found) in answers.items()}


def fields(text):
    """{a field: its values} of a file's frontmatter, read line by line, but for its kind, title and status."""
    rows = [line.partition(":") for line in text.partition("---\n")[2].partition("\n---")[0].splitlines()]
    return {key: [said.strip('" ') for said in value.strip().strip("[]").split(",") if said.strip('" ')]
            for key, _, value in rows if key not in ("kind", "title", "status")}


def of_fields(step, name, found):
    """Every field of the artifact and no other: a file's frontmatter, of a requirement whether it is built and its jobs."""
    given = {field["name"]: [value["said"] for value in field["values"]] for field in found["fields"]}
    if found["kind"] == "requirement":
        jobs = {"serves": list(P.JOBS)} if found["opens"] == "kitchen#r2" else {}
        assert given == {"progress": ["built" if jobs else "retired"], **jobs}, (step.text, name, given)
    else:
        assert given == (fields(found["text"]) if found["kind"] != "Python file" else {}), (step.text, name, given)


def of_connections(step, name, found):
    """Every connection of the artifact and no other, each with the kind, the title and the status of the thing."""
    assert A.connected(found) == A.CONNECTED[name], (step.text, name, A.connected(found))
    for each in found["connections"]:
        assert (each["kind"], each["title"], each["status"]) == A.THINGS[each["name"]], (step.text, name, each)


@local("ThenChangesNothing")
def then_changes_nothing(step):
    if not mine(step):
        return False
    data(step)
    assert state(step) == step.context["before"], step.text
    return None


@local("ThenPrints")
@local("ThenPrintsNot")
def then_returns(step):
    """What the data gives, whole, so that nothing it is not to give is there: its fields, its chain of origins, its
    connections, its status, or its text, name, kind and title."""
    if not mine(step):
        return False
    if " front end " in step.text:
        return front_end(step)
    for name, found in data(step).items():
        held = next((held for held in P.HELD if held.name == name), None)
        if " origin " in step.text:
            assert [each["name"] for each in found["origins"]] == A.CHAIN, (step.text, found["origins"])
            for each in found["origins"]:
                assert (each["kind"], each["title"], each["status"]) == A.THINGS[each["name"]], (step.text, each)
        elif "a connection c1" in said(step):
            of_connections(step, name, found)
        elif " the artifact field " in step.text:
            of_fields(step, name, found)
        elif " the artifact status " in step.text:
            assert found["status"] == held.status, (step.text, name, found["status"])
        elif " the text " in step.text:
            files = [*step.repo.rglob("*.md"), *(step.repo / path for path in P.PASSAGES)]
            whole = held.kind == "requirement" or any(path.read_text() == found["text"] for path in files)
            assert held.words in found["text"] and whole, (step.text, name, found["text"])
        else:
            assert re.search(r" the artifact (data object|name|kind|title) ", step.text), step.text
            assert (found["name"], found["opens"], found["kind"], found["title"]) == (
                name, held.artifact, held.kind, held.title), (step.text, found)
    return None


def front_end(step):
    """The front end the plugin holds, its HTML, answered for the page of each artifact of the scenario's kind."""
    held = (plugin_home.WEB / "index.html").read_text(encoding="utf-8")
    assert step.context["pages"], step.text
    for name, (status, kind, page) in step.context["pages"].items():
        assert (status, kind) == (200, "text/html; charset=utf-8"), (step.text, name, status, kind)
        assert page == held, (step.text, name, page[:200])


@local("ThenDoes")
def then_does(step):
    """Each data object conforms to the form the pages' contract states; each request is refused, naming the name."""
    if not mine(step):
        return False
    import spec_page_artifact_data  # imported when run, so an audit by an earlier plugin loads this file
    refused = step.term in ("refuse", "name")
    this = layout.located(sys.modules["vocab"].vocab4.requested.ROOT)       # this context, not the shop served
    contract = tomllib.loads((this.adapter_contracts / "pages.toml").read_text())
    answer = contract["paths"][spec_page_artifact_data.ADDRESS]["get"]["responses"]["404" if refused else "200"]
    assert refused or " conforms to " in step.text, step.text
    for name, (status, found) in step.context["answers"].items():
        assert status == (404 if refused else 200), (step.text, name, status)
        assert T.departures(found, answer["content"]["application/json"]["schema"], contract) == [], (step.text, name)
        assert not refused or found["name"] == name and name in found["refused"], (step.text, name, found)
    return None
