"""The code imports of `spec coupling` (b744, checking r147; decision 0151): each module's Python files declared in
`.shop/modules.toml` (a table `[<module>]` with `files`, path patterns relative to the repository's root, `**` across
folders; a file two tables match the first table's, a file none matches no module's: `module_of_file`), and each tracked Python
file (a `.py` file or one with a `python` shebang) of one module whose import or from-import statement, read by ast,
names a tracked Python file of another module (a bare name a file of the importer's folder, else a dotted name resolved
under the root, else under each folder that holds a module's file, a package's by the folder above its packages, as the
path a program or a test runs with, a name two of them hold naming none: `folders`, `imported`, b772, b785), the coupling of the imported file's module by the importer's holding `<importer> ->
<imported>` (`imports`)."""
import ast
import re
import subprocess
import tomllib
from pathlib import Path, PurePosixPath

from plumbing import layout
from plumbing.shop_refused import Refused


def _regex(pattern):
    """A path pattern as a regular expression: `**/` any folders, `**` anything, `*` and `?` within one name."""
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out, i = out + "(?:.*/)?", i + 3
        elif pattern.startswith("**", i):
            out, i = out + ".*", i + 2
        else:
            out += {"*": "[^/]*", "?": "[^/]"}.get(pattern[i], re.escape(pattern[i]))
            i += 1
    return re.compile(out + r"\Z")


def groups(root):
    """[(module, [regex, ...])] of `.shop/modules.toml` in its file order; none without the file. A table of a
    release before 0.46.0, its files under `modules` and not `files`, is refused naming it and its rename (b927, b994)."""
    lay = layout.located(root)
    path = lay.modules_table
    if not path.is_file():
        return []
    tables = [(m, t) for m, t in tomllib.loads(path.read_text()).items() if isinstance(t, dict)]
    for module, table in tables:
        if "modules" in table and "files" not in table:
            raise Refused("%s: the table [%s] has modules, which a release before 0.46.0 read, and no files: rename its "
                          "modules to files, which shop migrate upgrade does in a repository before 0.46.0"
                          % (lay.relative(path), module),
                          reason="module table with no files", names=["module:%s" % module])
    return [(module, [_regex(p) for p in table.get("files", [])]) for module, table in tables]


def module_of_file(declared, path):
    """The module of the first table whose patterns match `path`, else None."""
    return next((module for module, patterns in declared if any(p.match(path) for p in patterns)), None)


def tracked(root):
    """The tracked Python files of the repository at `root`, relative posix paths."""
    done = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, text=True)
    if done.returncode != 0:
        return []
    found = []
    for name in filter(None, done.stdout.split("\0")):
        path = Path(root) / name
        if path.is_file() and (name.endswith(".py") or _shebang(path)):
            found.append(name)
    return sorted(found)


def _shebang(path):
    try:
        with open(path, "rb") as f:
            first = f.readline(200)
    except OSError:
        return False
    return first.startswith(b"#!") and b"python" in first


def _names(tree):
    """(level, dotted module) of each module an import or from-import statement of `tree` names."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            yield from ((0, a.name) for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                yield node.level, node.module
            yield from ((node.level, ".".join(filter(None, (node.module, a.name)))) for a in node.names)


def folders(declared, files):
    """The sorted folders that hold a module's file among `files`, a file of a package by the folder above its
    packages (a folder holding an `__init__.py` of `files`): where an absolute import is looked up past the root."""
    found = set()
    for name in files:
        if module_of_file(declared, name) is None:
            continue
        folder = PurePosixPath(name).parent
        while str(folder) != "." and str(folder / "__init__.py") in files:
            folder = folder.parent
        found.add(str(folder))
    return sorted(found)


def imported(importer, level, module, files, extra=()):
    """The tracked Python file `module` names from `importer`, else None; an absolute name looked up in the
    importer's folder, the root, then `extra` (`folders`): a name that names a file under two or more of `extra`
    is ambiguous and names none of them (b785), so no coupling that may not be there is reported."""
    folder = PurePosixPath(importer).parent
    for _ in range(max(level - 1, 0)):
        folder = folder.parent
    parts = module.split(".")
    if level:
        return _under(folder, parts, files)
    found = _under(folder, parts, files) or _under(PurePosixPath("."), parts, files)
    if found:
        return found
    named = [n for n in (_under(PurePosixPath(base), parts, files) for base in extra) if n]
    return named[0] if len(named) == 1 else None


def _under(base, parts, files):
    """The tracked file the dotted `parts` name under `base`, a module's before a package's, else None."""
    for candidate in (base.joinpath(*parts[:-1], parts[-1] + ".py"), base.joinpath(*parts, "__init__.py")):
        if str(candidate) in files:
            return str(candidate)
    return None


def imports(root):
    """(module imported, module importing, `<importer> -> <imported>`) of each import between two modules' files."""
    declared = groups(root)
    if not declared:
        return
    files = set(tracked(root))
    extra = folders(declared, files)
    for importer in sorted(files):
        by = module_of_file(declared, importer)
        if by is None:
            continue
        try:
            tree = ast.parse((Path(root) / importer).read_text())
        except (SyntaxError, UnicodeDecodeError, ValueError):
            continue
        for level, name in sorted(set(_names(tree))):
            target = imported(importer, level, name, files, extra)
            owner = target and module_of_file(declared, target)
            if owner and owner != by:
                yield owner, by, "%s -> %s" % (importer, target)
