"""analysis-tools' Thens (design §14.3), its steps in grammar 4: they read what `tools` printed and how it exited, what
the stand-in interpreter was asked to run and the coverage map it left; a Then "X has the Y y1" binds y1 to what X has
in the scenario's project (a commit, a version, a pip installation, a heading) for the Thens after it; "the number of Ks
..." is the count of the Ks in the scenario's project."""
import importlib.util
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE.parent) not in sys.path:
    sys.path.insert(0, str(HERE.parent))

from vocab import at_end, handler

four = sys.modules["shop_world_four"].four   # loaded before the handlers, by the glob of world_*.py

from plumbing import plugin_home

from scenarios import analysis_tools_handlers as h
from scenarios import analysis_tools_world as w

SCRIPTS = plugin_home.SCRIPTS
if str(SCRIPTS) not in sys.path:
    sys.path.append(str(SCRIPTS))

import tools_env

PACKAGES = {name: package for name, package, _, _ in tools_env.TOOLS}
LOG = "Probe: tools -> "

# The CLI pack's refuse and name of analysis-tools' steps (world_cli's), ahead of the registry's (world_refusal's).
if "shop_world_cli" not in sys.modules:      # requests_handlers' `shared` loads it under this name too
    _spec = importlib.util.spec_from_file_location("shop_world_cli", HERE / "world_cli.py")
    sys.modules["shop_world_cli"] = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(sys.modules["shop_world_cli"])
CLI = sys.modules["shop_world_cli"]


def refusal(step):
    """The refusal `tools` said on stderr: its lines from the first that opens `tools: `, the old name's notice apart."""
    lines = [n for n in step.context["result"].stderr.splitlines() if not n.endswith("goes in the next release")]
    return "\n".join(lines[next((k for k, n in enumerate(lines) if n.startswith("tools: ")), len(lines)):])


@four("ThenDoes", "refuse", "analysis-tools")
def refuses(step):
    """Refused; of a check, no failed one: a refusal is said on stderr, a finding on stdout (b942)."""
    CLI.refuses(step)
    if step.nps == ["`tools check`"]:
        assert refusal(step), ("no refusal", CLI.said(step))
        step.context["refused"] = True


@four("ThenDoes", "name", "analysis-tools")
def names(step):
    """What a refusal of a check names is in the refusal, not in what was printed beside it."""
    CLI.names(step)
    if step.context.get("refused"):
        for code in re.findall(r"`([^`]+)`", " ".join(step.nps)):
            assert code in refusal(step), (code, refusal(step))


def output(step, err=False):
    done = step.context["result"]
    return done.stdout + (done.stderr if err else "")


def interpreter(step, np):
    """The path an interpreter of the first-match rule is printed as, or None for another noun phrase."""
    main = step.context.get("main", pathlib.Path("/"))
    return {"`<main-checkout>/.venv/bin/python`": main / ".venv" / "bin" / "python",
            "`<main-checkout>/venv/bin/python`": main / "venv" / "bin" / "python",
            "`.venv/bin/python`": step.repo / ".venv" / "bin" / "python",
            "`venv/bin/python`": step.repo / "venv" / "bin" / "python",
            "`$VIRTUAL_ENV/bin/python`": step.context.get("env_dir", pathlib.Path("/")) / "bin" / "python"}.get(np)


def number(step, np):
    """The number of Ks a noun phrase "the number of Ks ..." counts in the scenario's project."""
    name = h.name_of(np)
    if np.startswith("the number of tests in"):
        return sum(text.count("def test_") for path, text in h.files(step).items() if path.startswith("tests/")) or 1
    if np.startswith("the number of tests that execute"):
        return len(tests_calling(step, "%s(" % h.named(step)[name]))
    if np.startswith("the number of references to"):
        return sum("refund" in line for line in h.USES.splitlines())
    raise AssertionError("no number known of: %s" % np)


def expected(step, np):
    """What one noun phrase of a Then names in the output, as a string or an int (a count)."""
    found = interpreter(step, np)
    if found is not None:
        return "python: %s" % found
    if np.startswith("the number of "):
        return number(step, np)
    name = h.name_of(np)
    if np.startswith("the analysis tool"):
        return h.tool_of(step, name)
    if name in h.named(step):
        return h.named(step)[name]
    return h.bare(name or np)


def values(data):
    if isinstance(data, dict):
        for v in data.values():
            yield from values(v)
    elif isinstance(data, list):
        for v in data:
            yield from values(v)
    else:
        yield data


def dicts(data):
    if isinstance(data, dict):
        yield data
    for v in (data.values() if isinstance(data, dict) else data if isinstance(data, list) else ()):
        yield from dicts(v)


def printed(step, want):
    out = output(step, err=True)
    if isinstance(want, int):
        if step.context.get("json"):
            return want in values(json.loads(step.context["result"].stdout))
        return re.search(r"\b%d\b" % want, out) is not None
    if step.context.get("json") and re.fullmatch(r"\S+\.py:\d+", want):   # the envelope's content (design §5.4)
        path, line = want.split(":")
        return any(isinstance(d, dict) and d.get("path") == path and d.get("line") == int(line)
                   for d in dicts(json.loads(step.context["result"].stdout)["content"]))
    if step.context.get("json") and want.startswith("test_"):
        want = "::" + want
    return want in out


# A thing a Then names before the Then that says what it is ("`tools` prints the commit c2" before "the coverage map
# c1 has the commit c2", b268): what the output shows of its kind, the one it is kept for the Thens after it, or the
# several it may be (`ONE_OF`) until a Then says which.
SHOWN = {"the commit ": r'"commit": "([0-9a-f]+)"|made at ([0-9a-f]+)', "the heading ": r"(?m)^(== .+ ==)$",
         "the pip installation ":r"Tried: (.+ -m pip install \S+)", "the Python interpreter ": r"(?m)^(python: \S+)"}


def one_of(step):
    return step.context.setdefault("one_of", {})


def observe(step, np, found):
    """Bind the instance `np` names, named first here, to the things of its kind `found` lists; none is a failure."""
    name = h.name_of(np)
    if name is None or name in h.named(step) or name in one_of(step):
        return
    assert found, (np, "none in", output(step, err=True))
    one_of(step)[name] = sorted(set(found))
    if len(one_of(step)[name]) == 1:
        h.named(step)[name] = one_of(step)[name][0]


@at_end
def waiting(context):
    """A name an earlier Then left to one of several and no later Then said which: a failure at the scenario's end."""
    named = context.get("named", {})
    return ["%s is one of %s printed and no Then says which" % (name, ", ".join(found))
            for name, found in context.get("one_of", {}).items() if len(found) > 1 and name not in named]


def bind(step, name, value):
    """A Then that says what `name` is: the one, or one of those, an earlier Then found; else bound here."""
    if name in one_of(step):
        assert value in one_of(step)[name], (step.text, value, one_of(step)[name])
    elif name in h.named(step):
        assert h.named(step)[name] == value, (step.text, value, h.named(step)[name])
    h.named(step)[name] = value


@handler("ThenPrints", "`tools`")
def prints(step):
    for np in step.nps:
        if np.startswith("the revision of the coverage map "):     # the commit the map was made at (the reword)
            made = [next(g for g in m.groups() if g) for m in re.finditer(SHOWN["the commit "], output(step, True))]
            assert step.context.get("map_commit") in made, (np, made, step.context.get("map_commit"))
            continue
        owned = step.context.get("owned", {}).pop(h.name_of(np), None)
        if owned:     # a Given said whose it is: what its owner has (b416)
            bind(step, h.name_of(np), has(step, *owned))
        prefix = next((p for p in SHOWN if np.startswith(p)), None)
        if prefix:
            observe(step, np, [next(g for g in m.groups() if g) for m in re.finditer(SHOWN[prefix], output(step, True))])
            if h.name_of(np) not in h.named(step):     # several printed: a later Then says which
                continue
        if np.startswith("the log line") or np == "one log line":     # one, counted (b273)
            lines = [line for line in output(step).splitlines() if line.startswith(LOG)]
            assert len(lines) == 1 and all(name in lines[0] for name in w.NAMES), output(step, err=True)
            continue
        want = expected(step, np)
        assert printed(step, want), (np, want, output(step, err=True))


@handler("ThenPrintsNot", "`tools`")
def prints_not(step):
    for np in step.nps:
        want = expected(step, np)
        if interpreter(step, np) is not None:     # "python: <path> (<how it was found>)"
            assert not any(line.startswith(want + " ") for line in output(step).splitlines()), (np, output(step))
        else:     # a counter-example's test, Python file, function or reference (b273)
            assert not printed(step, want), (np, want, output(step, err=True))


@handler("ThenExitsOk", "`tools`")
def exits_ok(step):
    done = step.context["result"]
    assert done.returncode == 0, done.stdout + done.stderr
    assert "Traceback" not in done.stderr


@handler("ThenExitsErr", "`tools`")
def exits_err(step):
    done = step.context["result"]
    assert done.returncode == 1, done.stdout + done.stderr
    assert "Traceback" not in done.stderr
    for np in step.nps:
        assert printed(step, expected(step, np)), (np, output(step, err=True))


# --- what a thing has ---

def tests_calling(step, call):
    return [path for path, text in h.files(step).items() if path.startswith("tests/") and call in text] or (
        ["tests/test_cart.py"] if call == "total(" and not any(p.startswith("tests/") for p in h.files(step)) else [])


def has(step, owner, np):
    """What `owner` has, the thing `np` names, in the scenario's project."""
    ctx = step.context
    if np.startswith("the version"):
        return "%s==%s" % (h.bare(owner), tools_env.PINS[h.bare(owner)])
    if np.startswith("the pip installation"):
        return "%s -m pip install %s" % (ctx["python"], PACKAGES[h.tool_of(step, h.name_of(owner))])
    if np.startswith("the commit"):
        return (step.repo / (w.MAP + ".at")).read_text().strip()
    if np.startswith("the heading"):
        return "== %s ==" % h.tool_of(step, h.name_of(owner))
    raise AssertionError("nothing known of what %s has: %s" % (owner, np))


@four("ThenDoes", "has", "analysis-tools")
def then_has(step):
    bind(step, step.names[-1], has(step, step.subject, step.nps[0]))


@handler("ThenDoes", "pin")
def pins(step):
    """The plugin pins the version: `tools_env.PINS` holds it."""
    tool, version = h.named(step)[step.names[0]].split("==")
    assert tools_env.PINS.get(tool) == version, (tool, version, tools_env.PINS)


@handler("ThenDoes", "execute")
def executes(step):
    """The Python interpreter p1 executes `scripts/tools`: the one the scenario runs `tools` with, printed so."""
    bind(step, step.names[0], "python: %s" % sys.executable)


@handler("ThenDoes", "make")
def makes_map(step):
    at = step.repo / (w.MAP + ".at")
    assert (step.repo / w.MAP).is_file() and at.is_file(), output(step, err=True)
    assert at.read_text().strip() == step.context["head"]


@handler("ThenDoes", "replace")
def replaces_map(step):
    makes_map(step)
    assert step.context["head"] != step.context.get("first_map"), output(step, err=True)


@handler("ThenDoes", "install")
def installs(step):
    for np in step.nps:
        if np == "`gf-rgl`":
            rgl = pathlib.Path(step.context["env"]["XDG_DATA_HOME"]) / "shopsystem-bdd" / "gf-rgl-20250812"
            assert "gf-rgl 20250812 built" in output(step), output(step, err=True)
            assert (rgl / "alltenses" / "AllEng.gfo").is_file() and (rgl / "release").is_file(), output(step, True)
            continue
        if np.startswith("the version "):     # named first here: a pinned version pip was asked for
            observe(step, np, [c for c in w.pip_calls(step.context["python"]) if "==" in c])
        want = expected(step, np)
        assert PACKAGES.get(want, want) in w.pip_calls(step.context["python"]), (np, w.pip_calls(step.context["python"]))


@handler("ThenDoesNot", "install")
def installs_not(step):
    """A counter-example's tool (b273): one already installed, which `tools install` does not ask pip for."""
    for np in step.nps:
        want = expected(step, np)
        assert PACKAGES.get(want, want) not in w.pip_calls(step.context["python"]), (np, w.pip_calls(step.context["python"]))
