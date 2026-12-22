"""Handlers of features/specification-reading.feature (i1866), each taking only a step of a scenario of the
specification-reading capability (`mine`). The Givens are noted and written when the When runs: a file for each
capability, module, adapter contract, product, settings file and index file that exists, holding what the Givens say it
has or holds between neighbours that must not come with it. What the Givens say a file lacks is in none of it, but a
term, which another module holds, and a requirement a search phrase does not match, which the capability has. The When
runs the `shop spec read` form of the thing it names; a Then compares what was printed with the text written, whole."""
import re
import sys

import spec_modules
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
THING = re.compile(r"\bthe (session|capability|requirement|search phrase|adapter contract|contract table|settings file"
                   r"|index file|section|module|element|term|product) ([a-z]+\d+)\b")
PHRASE = "writer keeping"
SECTION = "Relations"
FORMS = {"capability": "capability", "module": "module", "adapter contract": "adapter-contract", "product": "product",
         "settings file": "settings", "index file": "index"}
OPTIONS = {"section": "--section", "search phrase": "--words", "element": "--element", "contract table": "--table"}


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "specification-reading"


def world(step):
    return step.context.setdefault("reading", {"kinds": {}, "held": set(), "absent": set(), "unmatched": set()})


def given(step):
    """`a capability c1`; `the capability c1 has the section s2`, `the module m1 holds the element e1`, `the search
    phrase s1 matches the requirement r1`, and each of them denied; `the capability c1 does not exist`."""
    if not mine(step):
        return False
    w = world(step)
    if step.template == "GivenK":
        w["kinds"][step.names[0]] = step.kind
        return None
    things = THING.findall(step.text)
    if " does not exist" in step.text:
        w["absent"].add(things[0][1])
    elif " does not match " in step.text:
        w["unmatched"].add(things[1][1])
    elif " does not " not in step.text and " matches " not in step.text:
        w["held"].add(things[1][1])
    return None


def requirement(w, name):
    said = "opens a page" if name in w["unmatched"] else "keeps the notes"
    return "### [%s] What is %s\nWhen the writer %s, the notes service shall complete the request.\n" % (
        name, name, said if name in w["unmatched"] else said + " of a day")


def section(name):
    return "## %s\nWhat %s says.\n\n- a line of it\n" % (SECTION, name)


def element(name):
    return "object %s kind of text\n  attributes: colour: red | blue\n  relations: has → title (many)\n" % name


def term(name):
    return "- **%s** (noun) → object %s. What %s is.\n  Plural: %ss.\n" % (name, name, name, name)


def table(name):
    return "[%s]\ncommand = \"notes\"\n\n[%s.parameters]\ntext = { option = \"--text\" }\n" % (name, name)


def texts(w, kind):
    """{name: text} of the things of `kind` the Givens say something holds, or that a requirement search tells apart."""
    make = {"section": section, "element": element, "term": term, "contract table": table,
            "requirement": lambda name: requirement(w, name)}[kind]
    return {name: make(name) for name, k in w["kinds"].items() if k == kind and name in w["held"]}


def written(w, kind, name):
    """The text of the file of the thing `name`."""
    def held(what):
        return "\n".join(texts(w, what).values())
    if kind == "capability":
        return ("---\nid: capability/ex.com/prod/ctx/%s\nkind: capability\nlanguage: codified-2\n---\n\n# %s\n\n"
                "## Purpose\nWhat %s is for.\n\n%s\n## Behaviour\n### [r8] Before\nWhen the writer keeps the notes, the "
                "notes service shall keep the notes.\n\n%s\n### [r9] After\nWhen the reader leaves, the notes service "
                "shall complete the request.\n" % (name, name, name, held("section"), held("requirement")))
    if kind == "module":
        return ("---\nid: module/ex.com/prod/ctx/%s\nkind: module\n---\n\n# %s\n\n## Purpose\nWhat %s is for.\n\n%s\n"
                "## Model\n\n```model\nobject title kind of text\n\n%s\nservice notes\n  operation add(title)  outcomes: "
                "done → the title\n```\n" % (name, name, name, held("section"), held("element")))
    if kind == "adapter contract":
        return "# The contract.\nadapter = \"%s\"\n\n[programs]\nnotes = \"notes\"\n\n%s\n[last]\nx = 1\n" % (
            name, held("contract table"))
    if kind == "product":
        return ("id = \"example.org/%s\"\npurpose = \"Notes kept\"\nactors = [\"the writer\"]\n\n[jobs.\"keep-notes\"]\n"
                "actors = [\"the writer\"]\nstatement = \"When a day ends, the writer wants its notes, so they can "
                "read them.\"\nneeds = []\n" % name)
    if kind == "settings file":
        return "# %s\nbase = \"main\"\n\n[batch]\npush = \"git\"\n" % name
    return "---\nid: bounded-context/ex.com/prod/ctx\nkind: bounded-context\n---\n\n# %s\n\n## Purpose\nNotes.\n" % name


def file_of(step, kind, name):
    lay = layout.located(step.repo)
    return {"capability": lay.capability(name), "module": spec_modules.path(step.repo, name),
            "adapter contract": lay.adapter_contracts / (name + ".toml"), "product": lay.product,
            "settings file": lay.delivery, "index file": lay.index}[kind]


def keep(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def reads(step):
    """The files the Givens say, then `spec read <form>` of the thing the When names, with each part it names."""
    if not mine(step):
        return False
    w = world(step)
    lay = layout.located(step.repo)
    if "index file" not in w["kinds"].values():
        keep(lay.index, written(w, "index file", "ctx"))
    for name, kind in w["kinds"].items():
        if kind in FORMS and name not in w["absent"]:
            keep(file_of(step, kind, name), written(w, kind, name))
            if kind == "module":
                keep(lay.vocabulary / (name + ".md"), "---\nkind: vocabulary\nmodule: %s\n---\n\n## Terms\n\n%s" % (
                    name, "".join(texts(w, "term").values())))
    keep(lay.vocabulary / "elsewhere.md", "---\nkind: vocabulary\nmodule: elsewhere\n---\n\n## Terms\n\n%s" % "".join(
        term(name) for name, kind in w["kinds"].items() if kind == "term" and name not in w["held"]))
    asked = next(text for text in W.scenario_texts(step) if re.match(r"the session \w+ reads ", text))
    things = [(kind, name) for kind, name in THING.findall(asked) if kind != "session"]
    whole = next((kind, name) for kind, name in things if kind in FORMS)
    words = ["read", "terms" if " reads the terms of " in asked else FORMS[whole[0]]]
    if whole[0] in ("capability", "module", "adapter contract"):
        words.append(whole[1])
    for kind, name in things:
        if kind in OPTIONS:
            words += [OPTIONS[kind], {"section": SECTION, "search phrase": PHRASE}.get(kind, name)]
    step.context["result"] = step.run("spec", *words)
    return None


def expected(step, kind, name):
    w = world(step)
    if kind in FORMS:
        return file_of(step, kind, name).read_text(encoding="utf-8")
    if kind == "requirement":
        return requirement(w, name)
    return {"section": section, "element": element, "term": term, "contract table": table}[kind](name)


def returned(step):
    """The thing printed as it is written: alone, but a term and a requirement, printed among those of their file."""
    if not mine(step):
        return False
    done, (kind, name) = step.context["result"], THING.findall(step.text)[-1]
    want = expected(step, kind, name)
    assert done.outcome == "returned", (done.stdout, done.stderr)
    if kind in ("term", "requirement"):
        assert want in done.stdout, (want, done.stdout)
        assert "### [r9]" not in done.stdout and "## Behaviour" not in done.stdout, done.stdout
    else:
        assert done.stdout == want, (want, done.stdout)
    return None


def left_out(step):
    """The thing not printed, by its name, while what is asked for is: a requirement that matches."""
    if not mine(step):
        return False
    done, (kind, name) = step.context["result"], THING.findall(step.text)[-1]
    assert done.outcome == "returned", (done.stdout, done.stderr)
    assert not re.search(r"\b%s\b" % name, done.stdout), done.stdout
    assert kind != "requirement" or "### [r8]" in done.stdout, done.stdout
    return None


def refused(step):
    """The request refused with nothing printed; or, of the step that names a thing, the thing in what is said."""
    if not mine(step):
        return False
    done = step.context["result"]
    assert done.outcome == "refused" and "usage:" not in done.stderr and not done.stdout, (done.stdout, done.stderr)
    if step.term == "name":
        kind, name = THING.findall(step.text)[-1]
        said = SECTION if kind == "section" else name
        if kind in ("product", "settings file"):
            said = layout.located(step.repo).relative(file_of(step, kind, name))
        assert re.search(r"%s\b.* (does not exist|has no |holds no )|(has|holds) no .*%s\b" % ((re.escape(said),) * 2),
                         done.stderr), done.stderr
    return None


for _template in ("GivenK", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRuns")(reads)
W.local("ThenPrints")(returned)
W.local("ThenPrintsNot")(left_out)
W.local("ThenDoes")(refused)
