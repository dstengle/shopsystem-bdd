"""The world of an item that depends on undelivered items (b1099: items r185-r189, parsing r60-r62), `local` handlers
that take only a step of those scenarios (`mine`). The Givens are kept as the scenario says them (`given`); the When
writes the world they say (`build`) and runs `shop work ready` or `shop spec parse --item` on it. The backlog item `i<n>`
is the file `b<n>`, the prerequisite `p<n>` `b<60 + n>`, each with the dependencies and the status the Givens give it.

The spec is readiness_world's codified fixture; the term t1 is the noun `shelf`, which only the item the Givens say
holds it brings, and each requirement that uses it names a shelf. An item that meets the readiness bar holds a line of
its own trigger; a prerequisite that does not meet it holds one that does not parse. In r186 the spec is
readiness_handlers_port's, the core line the prerequisite's and the port line the item's. In r188 it is the domain-model
fixture's, with readiness_handlers_precedence's lines: r1 a live If line over r2, the prerequisite's line; the item's own
line uses a word only the prerequisite brings, so the item passes only with the prerequisite laid."""
import hashlib
import re
import shutil
import sys

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
B = sys.modules["shop_backlog_world"]
R = sys.modules["shop_readiness_world"]
IDS = {"items": ("r185", "r186", "r187", "r188", "r189"), "parsing": ("r60", "r61", "r62")}
STATE = "prerequisites"
SHELF = "- **shelf** (noun): a place an initiative is kept. Plural: shelves."
LINE = "When the person runs `work %s` on a shelf, `work` shall exit successfully."
PLAIN = "When the person runs `work %s` on an initiative, `work` shall exit successfully."
SCRAP = "- **scrap** (noun) → object scrap. A torn piece of a note. Plural: scraps."
SCRAP_MODEL = "object scrap"


def handlers(file):
    """A handler module vocab's glob loaded already, by the name it gave it."""
    path = (layout.located(plugin_home.PLACE).scenarios / file).resolve()
    return sys.modules["shop_handlers_%s" % hashlib.sha256(str(path).encode()).hexdigest()[:12]]


def mine(step):
    """The requirement id of the scenario the step is of, when it is one of this module's, else None."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    if found is None:
        return None
    return next((t for t in found.tags if t in IDS.get(requested.capability(step.request.node), ())), None)


def world(step):
    return step.context.setdefault(STATE, {"status": {}, "on": {}, "has": {}, "holds": {}, "uses": {}, "fails": set(),
                                           "said": []})


def given(step):
    """A Given kept: a status, a dependency and whose it is, what an item holds, the term a requirement uses."""
    if not mine(step):
        return False
    said, text = world(step), step.text
    status = re.fullmatch(r"the status of the (?:item|prerequisite) (\w+) is (not )?`(\w+)`", text)
    if status:
        said["status"][status[1]] = "shaped" if status[2] else status[3]
    elif re.fullmatch(r"the dependency \w+ is on the (?:item|prerequisite) \w+", text):
        said["on"][step.names[0]] = step.names[1]
    elif re.fullmatch(r"the (?:item|prerequisite) \w+ has the dependency \w+", text):
        said["has"].setdefault(step.names[0], []).append(step.names[1])
    elif re.fullmatch(r"the (?:item|prerequisite) \w+ holds the [a-z ]+ \w+", text):
        said["holds"].setdefault(step.names[0], []).append(step.names[1])
    elif re.fullmatch(r"the requirement \w+ uses the term \w+", text):
        said["uses"][step.names[0]] = step.names[1]
    elif re.fullmatch(r"the prerequisite \w+ does not meet this readiness bar", text):
        said["fails"].add(step.names[0])
    else:
        said["said"].append(text)       # a thing named, or what the lines of the world are by themselves
    return None


def ident(name):
    return "b%d" % (int(name[1:]) + (60 if name[0] == "p" else 0))


def write(step, name, requirements):
    """The backlog item `name` with the status and the dependencies the Givens give it."""
    said = world(step)
    title = "Title of %s" % name
    path = layout.located(step.repo).backlog / ("%s.md" % ident(name))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("---\nid: item/ex.com/prod/ctx/%s\nkind: item\nstatus: %s\nprovenance: own\nvalue: medium-value\n"
                    "urgency: medium-urgency\nsize: medium\ndepends_on: [%s]\n---\n\n# %s\n\n## Notes\n\nA note.\n\n"
                    "## Requirements\n\n%s\n" % (ident(name), said["status"].get(name, "shaped"), ", ".join(
                        ident(said["on"][d]) for d in said["has"].get(name, ())), title, requirements))
    step.context.setdefault("items", {})[name] = layout.located(step.repo).relative(path)
    step.context.setdefault("item_fields", {})[name] = {"status": said["status"].get(name, "shaped")}
    step.context.setdefault("says", {})[name] = '%s "%s"' % (ident(name), title)


def shelved(step, names):
    """Each item its own line: one that uses the term when it holds the term or a requirement that uses it, and in r185
    the last too, which passes only with the item at the end of the dependencies laid before the one that uses its term."""
    R.codify(step)
    said = world(step)
    for name, command in zip(names, R.TRIGGERS):
        held = said["holds"].get(name, ())
        uses = "t1" in held or any(h in said["uses"] for h in held) or mine(step) == "r185"
        line = R.FAILING if name in said["fails"] else (LINE if uses else PLAIN) % command
        write(step, name, R.block("The line of %s" % name, line, [SHELF] if "t1" in held else ()))


def ported(step, names):
    """The core line c1 the prerequisite's, `notebook#r10`; the port line the item's, which supports it."""
    port = handlers("readiness_handlers_port.py")
    port._spec(step)
    held = {"c1": port.CORE.replace("[r1]", "[r10]"), "p2": port.PORT + "\nRelied on by: notebook#r10"}
    for name in names:
        write(step, name, "\n\n".join(held[h] for h in world(step)["holds"][name]))


def overridden(step, names):
    """r1 live over the prerequisite's r2; the item's line uses the object the prerequisite's model and term bring."""
    precedence = handlers("readiness_handlers_precedence.py")
    lay = layout.located(step.repo)
    shutil.copytree(precedence.FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    path = lay.capability(precedence.CAPABILITY)
    path.write_text("%s\n\n### [r21] The line r1 of the scenario\n%s\n" % (
        path.read_text().rstrip("\n"), precedence.OVERRIDING["r1"]))
    model = "### notes model\n\n```model\n%s\n```\n\n%s" % (SCRAP_MODEL, SCRAP)
    write(step, "p1", "### notebook\n\n#### [r32] The line r2 of the scenario\n%s\n\n%s" % (
        precedence.OVERRIDING["r2"], model))
    write(step, "i1", "### notebook\n\n#### [r45] The item's own line\nWhile a scrap exists, when the person "
          "labels a note with a tag, the notes service shall keep the note.")
    step.context["says"].update(r1="notebook#r21", r2="notebook#r32")


def build(step):
    said = world(step)
    names = list(dict.fromkeys([*said["on"].values(), *said["has"], *said["holds"], *said["status"]]))
    {"r186": ported, "r188": overridden}.get(mine(step), shelved)(step, names)


def readies(step):
    if not mine(step):
        return False
    build(step)
    step.context["head"] = W.init(step.repo)
    step.context["result"] = step.run("work", "ready", ident(step.names[-1]), **R.NO_INPUT)
    return None


def previews(step):
    if not mine(step):
        return False
    build(step)
    form = ["--form"] if any("--form" in str(o) for o in getattr(step, "options", None) or ()) else []
    item = next(n for n in step.names if n.startswith("i"))
    step.context["result"] = step.run("spec", "parse", *form, "--item", ident(item), LINE % "abandon")
    return None


def then(step):
    """refuses and names; sets the status of the item; returns one logical form; completes the request."""
    if not mine(step):
        return False
    done, said = step.context["result"], step.context["result"].stdout + step.context["result"].stderr
    if step.term == "refuse":
        assert done.gave("refused"), said
    elif step.term == "name":
        assert step.context["says"][step.names[-1]] in said, said
    elif step.term == "set":
        assert done.returncode == 0, said
        path = layout.located(step.repo).backlog / ("%s.md" % ident(step.names[0]))
        assert W.field(path, "status") == step.values[0].strip("`"), said
    elif step.nps and step.nps[0].startswith("one logical form"):
        assert len(re.findall(r"^(?:\S+: )?(?:shall|may) \[", done.stdout, re.MULTILINE)) == 1, said
    else:
        assert done.gave("done") and "has no" not in said, said
    return None


def then_not(step):
    """`the backlog service does not name the requirement r2`, the item readied with its prerequisite laid."""
    if not mine(step) or step.term != "name":
        return False
    done = step.context["result"]
    said = done.stdout + done.stderr
    assert done.returncode == 0 and step.context["says"][step.names[-1]] not in said, said
    return None


for _template in ("GivenK", "GivenK_A", "GivenR", "GivenDoes", "GivenDoesNot", "GivenCode", "GivenK_C"):
    W.local(_template)(given)
    for _kind in ("item", "prerequisite", "dependency", "term", "requirement"):
        W.local(_template, _kind)(given)
W.local("WhenRuns")(lambda step: readies(step) if "ready" in step.term else previews(step))
for _template in ("ThenDoes", "ThenPrints", "ThenExitsErr", "ThenExits"):
    W.local(_template)(then)
W.local("ThenDoesNot")(then_not)
