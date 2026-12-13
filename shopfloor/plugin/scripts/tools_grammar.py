"""The grammar tools: GF 3.12, the pinned pgf and clingo wheels and the RGL, installed and probed (design §11)."""
import hashlib
import json
import os
import pathlib
import platform
import re
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile

import tools_deb
import tools_pkg
from plumbing import plugin_home

# what platform.system() and platform.machine() say where GF 3.12 and the pinned wheels are installed
PLATFORMS = (("Linux", "x86_64"), ("Linux", "AMD64"), ("Darwin", "arm64"))

GF_VERSION = "3.12"
GF_URL = ("https://github.com/GrammaticalFramework/gf-core/releases/download/release-3.12/"
          "gf-3.12-ubuntu-24.04.deb")
GF_SHA256 = "17aa5452b713f1e00a0755a1bad998a926acbffb96eefde2c3800ca72536b4d8"
WHEELS = {"pgf": "1.1", "clingo": "5.8.2"}
RGL_RELEASE = "20250812"
RGL_URL = "https://github.com/GrammaticalFramework/gf-rgl/archive/refs/tags/%s.tar.gz" % RGL_RELEASE
RGL_SHA256 = "c361a3302d5c04cbb570fa07c2cf757be974cd798f1066fdca6933f4d4cd0791"
# English only (Setup.sh's modules of one language): src/<directory>/<module>Eng.gf
RGL_MODULES = ("english/AllEng", "english/SymbolEng", "english/CompatibilityEng", "api/TryEng", "api/SymbolicEng")
PARSE = "requirements cannot be parsed: `shop work request` and `shop spec check` refuse"
LOGIC = "requirements cannot be logic-checked: `shop spec logic` refuses"
WITHOUT = {"gf": PARSE, "pgf": PARSE, "clingo": LOGIC, "gf-rgl": "the grammar over GF's RGL cannot be compiled"}
BY_HAND = "build GF 3.12 by hand and set $SHOPSYSTEM_GF to its gf"
RGL_BY_HAND = "set $SHOPSYSTEM_GF_RGL_SRC to a gf-rgl %s source tree" % RGL_RELEASE
VERSIONS = ("import json, sys\nfrom importlib import metadata\nout = {}\n"
            "for name in sys.argv[1:]:\n    try:\n        out[name] = metadata.version(name)\n"
            "    except metadata.PackageNotFoundError:\n        out[name] = None\n"
            "out['virtualenv'] = sys.prefix != sys.base_prefix\nprint(json.dumps(out))\n")
WRAPPER = '#!/bin/sh\nLD_LIBRARY_PATH=%s${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH} exec %s "$@"\n'


VENV_COMMAND = "python3 -m venv .venv"


Refused = tools_deb.Refused


def install_command():
    """The command a session runs to install the toolchain: the plugin's `shop` by its own scripts path, which
    resolves in any repository (b1085)."""
    return "python3 %s tools install" % shlex.quote(str(plugin_home.script("shop")))


def gf_home(environ=None):
    """Where `tools install` puts GF: ${XDG_DATA_HOME:-~/.local/share}/shopsystem-bdd/gf-3.12."""
    environ = os.environ if environ is None else environ
    data = environ.get("XDG_DATA_HOME") or os.path.join(environ.get("HOME") or os.path.expanduser("~"),
                                                        ".local", "share")
    return pathlib.Path(data) / "shopsystem-bdd" / ("gf-" + GF_VERSION)


def rgl_home(environ=None):
    """Where `tools install` builds the RGL, beside GF: <the data directory>/shopsystem-bdd/gf-rgl-<release>."""
    return gf_home(environ).parent / ("gf-rgl-" + RGL_RELEASE)


def rgl_path(environ=None):
    """The built RGL, the directory GF is given as its library path ($GF_LIB_PATH), or None when it is not built."""
    home = rgl_home(environ)
    return str(home) if rgl_release(home) else None


def rgl_release(home):
    """The release of the RGL built at <home>, from the `release` file its build writes last, or None."""
    try:
        return (pathlib.Path(home) / "release").read_text().strip() or None
    except OSError:
        return None


def gf_version(binary):
    """The version `<binary> --version` gives, as '3.12.0', or None when it is no Grammatical Framework."""
    try:
        done = subprocess.run([str(binary), "--version"], stdin=subprocess.DEVNULL, capture_output=True,
                              text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    found = re.search(r"Grammatical Framework \(GF\) version (\S+)", done.stdout)
    return found.group(1) if found else None


def gf_binary(environ=None):
    """GF's binary: $SHOPSYSTEM_GF, the install path, then a `gf` on PATH that says it is Grammatical Framework.

    The PATH lookup runs no shell, so a shell's `gf` alias (git fetch) never answers."""
    environ = os.environ if environ is None else environ
    if environ.get("SHOPSYSTEM_GF"):
        return environ["SHOPSYSTEM_GF"]
    installed = gf_home(environ) / "bin" / "gf"
    if os.access(installed, os.X_OK):
        return str(installed)
    on_path = shutil.which("gf", path=environ.get("PATH", os.defpath))
    if on_path and gf_version(on_path):
        return on_path
    return None


def check_platform(system=None, machine=None):
    system = system or platform.system()
    machine = machine or platform.machine()
    if (system, machine) not in PLATFORMS:
        raise Refused("the grammar tools are not supported on %s %s: GF 3.12 and pgf 1.1 are installed for Linux "
                      "x86_64 and macOS on Apple silicon only; %s" % (system, machine, BY_HAND))


def versions(python):
    done = subprocess.run([python, "-c", VERSIONS, *WHEELS], capture_output=True, text=True)
    if done.returncode:
        raise Refused("%s does not run: %s" % (python, done.stderr.strip()[-300:]))
    return json.loads(done.stdout)


def probed(python=None, environ=None):
    """{"gf": version|None, "pgf": …, "clingo": …, "gf-rgl": release|None} for the interpreter running the scripts."""
    found = versions(python or sys.executable)
    binary = gf_binary(environ)
    grammar = {"gf": gf_version(binary) if binary else None}
    grammar.update((name, found[name]) for name in WHEELS)
    grammar["gf-rgl"] = rgl_release(rgl_home(environ))
    return grammar, binary


def probe_lines(grammar, binary):
    lines = ["grammar:"]
    for name, version in grammar.items():
        if version is None:
            lines.append("  %s missing: %s" % (name, WITHOUT[name]))
        else:
            where = {"gf": binary, "gf-rgl": rgl_home()}.get(name)
            lines.append("  %s %s" % (name, version) + (" (%s)" % where if where else ""))
    return lines


def install_wheels(python=None):
    """Each pinned wheel not at its pin, installed with pip (with --user outside a virtualenv)."""
    python = python or sys.executable
    found = versions(python)
    for name, pin in WHEELS.items():
        if found[name] == pin:
            print("%s %s already installed" % (name, pin))
            continue
        install_wheel(name, pin, python, found["virtualenv"])


def install_wheel(name, pin, python=None, virtualenv=None):
    """The wheel <name> at <pin> installed into <python> (the interpreter running tools) with pip, --user outside a
    virtualenv. Refused, naming the venv command and the install command, where pip says it is externally managed."""
    python = python or sys.executable
    if virtualenv is None:
        virtualenv = versions(python)["virtualenv"]
    command = [python, "-m", "pip", "install"] + ([] if virtualenv else ["--user"]) + ["%s==%s" % (name, pin)]
    done = subprocess.run(command, capture_output=True, text=True)
    if "externally-managed" in done.stderr or "externally managed" in done.stderr:
        raise Refused("pip refuses to install %s into %s: it is externally managed. The grammar wheels go into the "
                      "interpreter running tools (not --python): make the virtualenv with `%s`, then run `%s` again "
                      "with `.venv/bin/python` in place of `python3`" % (name, python, VENV_COMMAND, install_command()))
    if done.returncode:
        raise Refused("%s %s did not install: %s\n  %s" % (name, pin, " ".join(command),
                                                           "\n  ".join(done.stderr.strip().splitlines()[-4:])))
    print("%s %s installed" % (name, pin))


def download(url, into, what="GF", by_hand=BY_HAND):
    import urllib.request
    try:
        with urllib.request.urlopen(url, timeout=120) as response, open(into, "wb") as out:
            shutil.copyfileobj(response, out)
    except OSError as why:
        raise Refused("%s could not be downloaded from %s: %s; or %s" % (what, url, why, by_hand))


def install_gf(target=None, url=None, sha256=None, which=shutil.which, system=None):
    """GF at <target> (the install path): the release's package for <system> downloaded and its sha256 checked; unpacked
    by tools_deb, without dpkg-deb, or on macOS by tools_pkg; wrapped."""
    macos = (system or platform.system()) == "Darwin"
    release = (tools_pkg.URL, tools_pkg.SHA256) if macos else (GF_URL, GF_SHA256)
    url, sha256 = url or release[0], sha256 or release[1]
    target = pathlib.Path(target or gf_home())
    version = gf_version(target / "bin" / "gf")
    if version and version.startswith(GF_VERSION):
        print("gf %s already installed" % GF_VERSION)
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    work = pathlib.Path(tempfile.mkdtemp(prefix=".gf-", dir=target.parent))
    try:
        package = work / ("gf.pkg" if macos else "gf.deb")
        download(url, package)
        digest = hashlib.sha256(package.read_bytes()).hexdigest()
        if digest != sha256:
            raise Refused("the download from %s has sha256 %s, not %s: nothing is installed" % (url, digest, sha256))
        root = work / "gf"
        try:
            if macos:
                tools_pkg.unpack(package, root)
            else:
                tools_deb.unpack(package, root, install_wheel, which)
        except (OSError, tarfile.TarError, ValueError) as why:
            raise Refused("GF's package %s could not be unpacked: %s" % (url, why)) from None
        write_wrapper(root, tools_pkg.wrapper(target) if macos else linux_wrapper(root, target))
        if target.exists():
            shutil.rmtree(target)
        os.rename(root, target)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if not (gf_version(target / "bin" / "gf") or "").startswith(GF_VERSION):
        raise Refused("GF was unpacked to %s but its bin/gf does not say version %s" % (target, GF_VERSION))
    print("gf %s downloaded" % GF_VERSION)


def linux_wrapper(root, target):
    """<target>/usr/bin/gf run with its libraries on LD_LIBRARY_PATH (paths as they are once <root> is moved)."""
    libs = [target / "usr" / "lib"] + sorted(target / "usr" / "lib" / path.name
                                             for path in (root / "usr" / "lib").glob("*-ghc-*") if path.is_dir())
    return WRAPPER % (":".join(map(str, libs)), target / "usr" / "bin" / "gf")


def write_wrapper(root, text):
    (root / "bin").mkdir(exist_ok=True)
    (root / "bin" / "gf").write_text(text)
    (root / "bin" / "gf").chmod(0o755)


def install():
    """`tools install`'s grammar part: the platform checked, the wheels, GF and the RGL installed. Raises Refused."""
    check_platform()
    install_wheels()
    install_gf()
    install_rgl(source=os.environ.get("SHOPSYSTEM_GF_RGL_SRC"))


def install_rgl(target=None, gf=None, url=RGL_URL, sha256=RGL_SHA256, source=None):
    """The RGL at <target>: its release's sources (downloaded and checked by sha256, or the tree <source>) built
    with GF into prelude/, present/ and alltenses/ .gfo files, as gf-rgl's Setup.sh builds one language."""
    target = pathlib.Path(target or rgl_home())
    if rgl_release(target) == RGL_RELEASE:
        print("gf-rgl %s already installed" % RGL_RELEASE)
        return
    gf = gf or gf_binary()
    if not gf:
        raise Refused("gf-rgl is built with GF, and there is no gf")
    target.parent.mkdir(parents=True, exist_ok=True)
    work = pathlib.Path(tempfile.mkdtemp(prefix=".gf-rgl-", dir=target.parent))
    try:
        built = work / "rgl"
        build_rgl(gf, pathlib.Path(source) if source else fetch_rgl(work, url, sha256), built)
        (built / "release").write_text(RGL_RELEASE + "\n")
        if target.exists():
            shutil.rmtree(target)
        os.rename(built, target)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print("gf-rgl %s built" % RGL_RELEASE)


def fetch_rgl(work, url, sha256):
    """The release's source tree, downloaded into <work>, its sha256 checked, unpacked; its root returned."""
    archive = work / "gf-rgl.tar.gz"
    download(url, archive, "gf-rgl", RGL_BY_HAND)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    if digest != sha256:
        raise Refused("the download from %s has sha256 %s, not %s: nothing is installed" % (url, digest, sha256))
    with tarfile.open(archive) as tar:
        tar.extractall(work / "src", **({"filter": "data"} if hasattr(tarfile, "data_filter") else {}))
    roots = [path for path in (work / "src").iterdir() if path.is_dir()]
    if len(roots) != 1:
        raise Refused("the download from %s is not one gf-rgl source tree" % url)
    return roots[0]


def build_rgl(gf, source, into):
    """Setup.sh's build of English: the prelude, then each module for present (mkPresent) and alltenses."""
    for part in ("prelude", "present", "alltenses"):
        (into / part).mkdir(parents=True)
    batch = [gf, "--batch", "--quiet", "--gf-lib-path=" + str(into)]
    runs = [batch + ["--gfo-dir=" + str(into / "prelude")] + sorted(map(str, (source / "src" / "prelude").glob("*.gf")))]
    for module in RGL_MODULES:
        path = str(source / "src" / (module + ".gf"))
        runs.append(batch + ["--no-pmcfg", "--gfo-dir=" + str(into / "present"), "--preproc=mkPresent", path])
        runs.append(batch + ["--no-pmcfg", "--gfo-dir=" + str(into / "alltenses"), path])
    for command in runs:
        done = subprocess.run(command, cwd=source, stdin=subprocess.DEVNULL, capture_output=True, text=True)
        if done.returncode:
            raise Refused("gf-rgl did not build: %s\n  %s" % (" ".join(command[-2:]), "\n  ".join(
                (done.stdout + done.stderr).strip().splitlines()[-4:])))
    if not (into / "alltenses" / "AllEng.gfo").is_file():
        raise Refused("gf-rgl was built from %s but alltenses/AllEng.gfo is not there" % source)
