"""Handlers of checking's scenarios of the interface words of a requirement (r258-r260, i1803, i1837), each a
`work_queue_world.local` that takes only a step of its groups (`group`). The world is the domain-model fixture's spec
and features (the notes service) less its CLI contract, written at the When with the nouns `page`, `button` and `link`
of a pack the context imports, which spell no element of its model, the object `menu` of its own notes module (e1)
with its noun, and, by group:

- r258: notebook, which specifies the notes service, given the lines `notebook#r20` (r1), which returns a page (i1),
  and `notebook#r21`, which returns a menu (i2);
- r259: the item b1 (i2) holding those lines as its `notebook#r10` (r1) and `notebook#r11` (whose menu is i3);
- r260: the service `pages` and a capability `pages` (c1) that specifies it, three lines of it using a word of the pack
  (r1, r2, r3), one using the menu alone and one using no interface word.

The Givens say only what the world is; the When runs `spec check` (of r259 `spec check --item b1`, and `spec check`
too); the Thens read its exit (0: a warning completes the request) and the rows it printed under the group's rule."""
import shutil
import sys
from pathlib import Path

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
FENCE = "```model\n"
WORD, COUNT = "w_interface_word", "w_pages_interface_words"
RULES = {"r258": WORD, "r259": WORD, "r260": COUNT}
NAMES = {"r258": {"r1": "notebook#r20", "i1": "page", "i2": "menu"},
         "r259": {"r1": "notebook#r10", "i1": "page", "i3": "menu"}}
IMPORTS = "imports: [request%s]\n"
PACK = "---\nsource: ex.com/prod/up\n---\n# parts\n\n## Glossary\n\n" + "".join(
    "- **%s** (noun): a part of what a person sees. Plural: %ss.\n" % (n, n) for n in ("page", "button", "link"))
OBJECT = "object menu\n  attributes: name (text)\n\n"
SERVICE = "service pages\n  operation open(note)  outcomes: done\n\n"
TERM = "- **menu** (noun) → object menu. What a person may choose of a note. Plural: menus.\n"
OPENING = (
    "- **open** (verb, action) → operation pages.open. Forms: opens, opened. Frame: <actor> opens <note>.\n"
    "- **the pages service** (proper noun) → service pages.\n")
LINE = "[%s] A note filed gives a page\nWhen the person files a note, the notes service shall return a page.\n"
OWN = "[%s] A note archived gives a menu\nWhen the person archives a note, the notes service shall return a menu.\n"
PAGES = """---
id: capability/example.org/fixture/domain-model/pages
kind: capability
title: Pages
narrator: a person keeping notes
group: service
module: notes
specifies: service pages
language: codified-2
retired: []
unbuilt: []
---

# Pages

## Purpose
A person opens a note.

## Behaviour

### [r1] A note opened gives a page
When the person opens a note, the pages service shall return a page.

### [r2] A draft note opened gives a button
While a note is `draft`, when the person opens the note, the pages service shall return a button.

### [r3] A note that carries a tag gives a link
While a note carries a tag, when the person opens the note, the pages service shall return a link.

### [r4] Opening a note completes the request
When the person opens a note, the pages service shall complete the request.

### [r5] An active note opened gives a menu
While a note is `active`, when the person opens the note, the pages service shall return a menu.
"""
USING = ("pages#r1", "pages#r2", "pages#r3")
ITEM = """---
id: item/example.org/fixture/domain-model/b1
kind: item
status: ready
provenance: own
value: high-value
urgency: medium-urgency
size: small
depends_on: []
---

# Notes shown

## Notes

Notes shown.

## Requirements

### notebook

#### """ + LINE % "r10" + "\n#### " + OWN % "r11"


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next((t for t in found.tags if t in RULES), None)


def given(step):
    """Each Given of the groups: the world the When writes says it."""
    return None if group(step) else False


def add(path, text):
    path.write_text(path.read_text().rstrip("\n") + "\n" + text)


def replaced(path, old, new):
    text = path.read_text()
    assert old in text, text
    path.write_text(text.replace(old, new, 1))


def build(step, which):
    """The fixture's spec and features with the pack's words, the context's own object, and the group's lines."""
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    shutil.copytree(FIXTURE.features, lay.features, dirs_exist_ok=True)
    (lay.adapter_contracts / "cli.toml").unlink()     # no program here: the adapter rules do not apply
    import spec_modules
    lay.packs.mkdir(exist_ok=True)
    (lay.packs / "parts.md").write_text(PACK)
    replaced(lay.index, IMPORTS % "", IMPORTS % ", parts")
    model = next(p for p in spec_modules.files(step.repo) if p.stem == "notes")
    service, opening = (SERVICE, OPENING) if which == "r260" else ("", "")
    replaced(model, FENCE, FENCE + OBJECT + service)
    add(lay.vocabulary / "notes.md", TERM + opening)
    if which == "r258":
        add(lay.capability("notebook"), "\n### " + LINE % "r20" + "\n### " + OWN % "r21")
    if which == "r259":
        lay.backlog.mkdir(parents=True, exist_ok=True)
        (lay.backlog / "b1.md").write_text(ITEM)
    if which == "r260":
        lay.capability("pages").write_text(PAGES)
        replaced(lay.index, "| notebook |", "| notebook, pages |")


def runs(step):
    which = group(step)
    if which is None or step.term != "`spec check`":
        return False
    build(step, which)
    done = step.run("features", "generate")
    assert done.returncode == 0, done.stdout + done.stderr
    step.context["without item"] = step.run("spec", "check")
    step.context["result"] = (step.run("spec", "check", "--item", "b1") if which == "r259"
                              else step.context["without item"])


def rows(out, code):
    """The rows `spec check` printed under the rule `code`: the lines indented below its heading."""
    found, inside = [], False
    for line in out.splitlines():
        if not line.startswith(" "):
            inside = line.removeprefix("warning ").split("  ")[0] == code
        elif inside:
            found.append(line.strip())
    return found


def ran(step):
    return group(step) is not None and "result" in step.context


def then_completes(step):
    """`the specification service completes this request`: `spec check` exits 0, the warning printed."""
    if not ran(step):
        return False
    done = step.context["result"]
    assert done.returncode == 0 and rows(done.stdout, RULES[group(step)]), (done.stdout, done.stderr)


def then_names(step):
    """`names the requirement r1`, `names the interface word i1`: the one row under the rule holds the requirement and
    the word; of r259 no row does without the item."""
    if not ran(step) or step.term not in ("name", "names"):
        return False
    done, names = step.context["result"], NAMES[group(step)]
    found = rows(done.stdout, WORD)
    assert step.names[-1] in ("r1", "i1"), step.names
    assert len(found) == 1, (done.stdout, done.stderr)
    assert found[0].endswith("%s, %s" % (names["r1"], names["i1"])), found
    if group(step) == "r259":
        assert not rows(step.context["without item"].stdout, WORD), step.context["without item"].stdout
    return None


def then_names_not(step):
    """`does not name the interface word i2`: no row under the rule holds the word the context's own model declares.
    `does not name the requirement r1` (r260): no line of the output names a requirement of pages that borrows an
    interface word."""
    if not ran(step) or step.term not in ("name", "names"):
        return False
    done, which = step.context["result"], group(step)
    assert done.returncode == 0, done.stdout + done.stderr
    if which == "r260":
        assert not any(name in done.stdout for name in USING), done.stdout
        return None
    word = NAMES[which][step.names[-1]]
    assert not any(row.endswith(", " + word) for row in rows(done.stdout, WORD)), (word, done.stdout)
    return None


def then_counts(step):
    """`returns the number of requirements of the capability c1 that borrow the interface word i4`: the one row under
    the count's rule gives the capability and the number of its lines that borrow an interface word, neither the line
    of the context's own word nor the line of none counted."""
    if not ran(step) or group(step) != "r260":
        return False
    done = step.context["result"]
    found = rows(done.stdout, COUNT)
    assert len(found) == 1, done.stdout + done.stderr
    assert found[0].endswith("/pages, %d" % len(USING)), found


for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsOk")(then_completes)
W.local("ThenDoes")(then_names)
W.local("ThenDoesNot")(then_names_not)
W.local("ThenPrints")(then_counts)
