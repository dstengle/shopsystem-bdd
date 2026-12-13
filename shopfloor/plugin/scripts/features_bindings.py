"""scripts/features' reading of the tests that bind scenarios: bindings (with --unbound)."""
import ast
import json
import os
import re

from features_gherkin import Refused

_BINDS = re.compile(rb"\bscenarios?(?:\(|\s+as\s)")     # the source of a module that may bind a scenario
_PARSED = {}  # path -> (source bytes, its entry): a module parsed once while its bytes stay the same (b457)


def module_files(tests):
    """The path of every *.py under tests, in order."""
    return [os.path.join(root, name) for root, _, names in sorted(os.walk(tests))
            for name in sorted(names) if name.endswith(".py")]


def test_modules(tests):
    """Every *.py under tests, parsed: (path, source bytes, tree, the module's top-level string assignments)."""
    return [_parsed(path) for path in module_files(tests)]


def _parsed(path):
    with open(path, "rb") as handle:
        source = handle.read()
    kept = _PARSED.get(path)
    if kept is not None and kept[0] == source:
        return kept[1]
    try:
        tree = ast.parse(source, path)
    except SyntaxError as why:
        raise Refused("%s does not parse: %s" % (path, why))
    strings = {t.id: n.value.value for n in tree.body if isinstance(n, ast.Assign)
               and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str)
               for t in n.targets if isinstance(t, ast.Name)}
    _PARSED[path] = (source, (path, source, tree, strings))
    return _PARSED[path][1]


_ALIASES = {}  # id(tree) -> (tree, {alias: pytest_bdd name}): each module's imports read once, not once a call


def aliases(tree):
    """`from pytest_bdd import <name> as <alias>` of `tree`: {alias: name}, the first import of an alias winning."""
    if id(tree) not in _ALIASES:
        found = {}
        for n in ast.walk(tree):
            if isinstance(n, ast.ImportFrom) and n.module == "pytest_bdd":
                for a in n.names:
                    found.setdefault(a.asname, a.name)
        _ALIASES[id(tree)] = (tree, found)
    return _ALIASES[id(tree)][1]


def called_name(node, tree=None):
    """The name a call goes by; `from pytest_bdd import scenario as s` makes s(...) a call of scenario."""
    name = node.func.id if isinstance(node.func, ast.Name) else getattr(node.func, "attr", None)
    if tree is not None and isinstance(node.func, ast.Name) and name in aliases(tree):
        return aliases(tree)[name]
    return name


def binding_calls(tests, modules=None):
    """Every scenario(<feature>, "<title>") call under tests, or of the parsed `modules`: (path, source bytes, feature or
    None, title node)."""
    found = []
    for path, source, tree, names_ in test_modules(tests) if modules is None else modules:
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call) or len(node.args) < 2:
                continue
            title = node.args[1]
            if called_name(node, tree) != "scenario" or not isinstance(title, ast.Constant) or not isinstance(title.value, str):
                continue
            first = node.args[0]
            feature = first.value if isinstance(first, ast.Constant) else names_.get(getattr(first, "id", None))
            found.append((path, source, feature if isinstance(feature, str) else None, title))
    return found


def scenarios_calls(tests, modules=None):
    """Every scenarios(<path>, ...) call under tests, or of the parsed `modules`: (path, line, the feature files or
    directories it names)."""
    found = []
    for path, _, tree, names_ in test_modules(tests) if modules is None else modules:
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and called_name(node, tree) == "scenarios":
                named = [a.value if isinstance(a, ast.Constant) else names_.get(getattr(a, "id", None)) for a in node.args]
                found.append((path, node.lineno, [n for n in named if isinstance(n, str)]))
    return found


def calls_of(directory, tests, files, modules=None):
    """{(a feature file, a scenario's title): ["<module>:<line>", ...]} of each call under `tests`, or of the parsed
    `modules`, that binds a scenario of `files`, the feature files of `directory`."""
    calls = {}
    every = scenarios_calls(tests, modules)
    for path, f in files:
        real = os.path.realpath(path)
        for module, line, named in every:
            for name in named:
                folder = os.path.realpath(os.path.join(directory, name))
                if os.path.isdir(folder):
                    hit = real.startswith(folder + os.sep)
                else:
                    hit = os.path.basename(name) == os.path.basename(path)
                if hit:
                    for title in {sc.title for sc in f.scenarios}:
                        calls.setdefault((real, title), []).append("%s:%d" % (module, line))
    for module, _, feature, title in binding_calls(tests, modules):
        for path, f in files:
            if (feature is None or os.path.basename(feature) == os.path.basename(path)) \
                    and any(sc.title == title.value for sc in f.scenarios):
                calls.setdefault((os.path.realpath(path), title.value), []).append("%s:%d" % (module, title.lineno))
    return calls


def binding_modules(directory, tests, path, feature):
    """{a scenario's title: the test modules that bind it} of the feature file `path` of `directory`, read as `feature`.
    Only a module whose source holds a call or an alias of scenario or scenarios is parsed, and one that does not parse
    binds nothing."""
    modules = []
    for module in module_files(tests):
        with open(module, "rb") as handle:
            if not _BINDS.search(handle.read()):
                continue
        try:
            modules.append(_parsed(module))
        except Refused:
            continue
    return {title: sorted({call.rpartition(":")[0] for call in calls})
            for (_, title), calls in calls_of(directory, tests, [(path, feature)], modules).items()}


def unbound_report(args, files):
    """(feature path, title, the calls binding it) for each scenario of the files named after --unbound that no call binds, or several calls bind."""
    if args.unbound:
        wanted = {os.path.realpath(p) for p in args.unbound}
        for p in args.unbound:
            if not any(os.path.realpath(path) == os.path.realpath(p) for path, _ in files):
                raise Refused("%s is not a feature file under %s" % (p, args.dir))
    else:
        wanted = {os.path.realpath(path) for path, _ in files}
    calls = calls_of(args.dir, args.tests, files)
    out = []
    for path, f in files:
        real = os.path.realpath(path)
        if real not in wanted:
            continue
        for title in dict.fromkeys(sc.title for sc in f.scenarios):
            where = calls.get((real, title), [])
            if len(where) != 1:
                out.append((path, title, sorted(where)))
    return out


def unbound_line(path, title, where):
    return "%s: %s | bound by %s" % (path, title, ", ".join(where) if where else "no test")


def cmd_bindings(args, files):
    titles = {}
    for path, f in files:
        for sc in f.scenarios:
            titles.setdefault(sc.title, set()).add(os.path.basename(path))
    lost = []
    for path, _, feature, title in binding_calls(args.tests):
        have = titles.get(title.value, set())
        if not have or (feature and os.path.basename(feature) not in have):
            lost.append({"file": path, "line": title.lineno, "title": title.value, "feature": feature})
    unbound = unbound_report(args, files) if args.unbound is not None else []
    if args.json:
        print(json.dumps({"wrong": lost, "unbound": [{"file": p, "title": t, "bound_by": w} for p, t, w in unbound]}))
        return 1 if lost or unbound else 0
    for one in lost:
        print('%s:%d: no scenario titled "%s" in %s' % (one["file"], one["line"], one["title"], one["feature"] or "any feature file"))
    if not lost:
        print("every binding names a scenario")
    for one in unbound:
        print(unbound_line(*one))
    return 1 if lost or unbound else 0

