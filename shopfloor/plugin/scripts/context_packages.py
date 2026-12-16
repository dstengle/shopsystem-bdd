"""Context packages (toolchain r47, batches r489, r490, i1656): the packages a context's program needs beyond the
plugin's own, as the dependency files of the context folder hold them (`requirements.txt`, `pyproject.toml`'s
`[project] dependencies`). `shop tools install` installs each one missing from the project's interpreter into it,
changing no dependency file (`install`); `work batch start` names each one missing with the installation of the
toolchain (`lacking`), so a batch's implementer never stops on a package its tests cannot import."""
import re
import subprocess
import tomllib
from pathlib import Path

REQUIREMENTS = "requirements.txt"
PYPROJECT = "pyproject.toml"
NAME = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?")


def held(root):
    """Each requirement the context folder's dependency files hold, as written there (`textual>=8.2`), once."""
    found = []
    requirements = Path(root, REQUIREMENTS)
    if requirements.is_file():
        for line in requirements.read_text(encoding="utf-8").splitlines():
            line = line.split(" #")[0].strip()
            if line and not line.startswith(("#", "-")) and NAME.match(line):
                found.append(line)
    pyproject = Path(root, PYPROJECT)
    if pyproject.is_file():
        try:
            project = tomllib.loads(pyproject.read_text(encoding="utf-8")).get("project", {})
        except tomllib.TOMLDecodeError:
            project = {}
        found += [r.strip() for r in project.get("dependencies", []) if isinstance(r, str) and NAME.match(r.strip())]
    return list(dict.fromkeys(found))


def name(requirement):
    """The package a requirement names: `textual` of `textual>=8.2`."""
    return NAME.match(requirement).group(0)


def missing(requirements, found):
    """The requirements whose package the probe (`tools_env.versions`) found no version of."""
    return [r for r in requirements if not found.get(name(r))]


def install(python, why, found, requirements):
    """Each requirement missing from `python` installed into it by its pip; none into an interpreter that is not a
    virtualenv. 1 when one is not installed, each said with what was tried."""
    wanted, failed = missing(requirements, found), {}
    for requirement in wanted:
        if not found["virtualenv"]:
            failed[requirement] = ("%s is not a virtualenv (%s): nothing is installed into it" % (python, why), "")
            continue
        command = [python, "-m", "pip", "install", requirement]
        done = subprocess.run(command, capture_output=True, text=True)
        if done.returncode:
            failed[requirement] = (" ".join(command), "\n".join(done.stderr.strip().splitlines()[-4:]))
        else:
            print("%s installed (a context package)" % name(requirement))
    for requirement, (command, error) in failed.items():
        print("%s is missing.\n  It is for: the context's program and its tests (%s).\n  Tried: %s\n  %s"
              % (name(requirement), requirement, command, error.replace("\n", "\n  ")))
    return 1 if failed else 0


def lacking(root):
    """The line naming each context package missing from the project's interpreter, with the installation of the
    toolchain that installs it; None when every one is installed or the context holds none."""
    import tools_env
    import tools_grammar
    requirements = held(root)
    if not requirements:
        return None
    python, _ = tools_env.project_python(str(root))
    try:
        found = tools_env.versions(python, [name(r) for r in requirements])
    except tools_env.Refused:
        found = {}
    absent = missing(requirements, found)
    if not absent:
        return None
    return ("context package missing from %s, which the tests run with: %s; install the toolchain before the batch "
            "is built: run `%s`" % (python, ", ".join(absent), tools_grammar.install_command()))
