"""GF's macOS release on Apple silicon (i1552): its installer package and that package's sha256, the package unpacked by
macOS's own `pkgutil` without being installed, and the script that runs the GF in it."""
import os
import subprocess

import tools_deb

URL = "https://github.com/GrammaticalFramework/gf-core/releases/download/release-3.12/gf-3.12-macos-arm.pkg"
SHA256 = "661580906d71fda01c3b3614311de5273f512ca9c7fed8b3da9da82cc3eede2f"
# the release's gf links libpgf and libgu at /usr/local/lib, where nothing is installed
WRAPPER = '#!/bin/sh\nDYLD_LIBRARY_PATH=%s${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH} exec %s "$@"\n'


Refused = tools_deb.Refused


def unpack(pkg, root):
    """The installer package <pkg> expanded beside the folder <root>, its payload's usr/ tree moved to <root>/usr. Its
    Python binding, under Library/, is left out: pgf comes from its pinned wheel."""
    expanded = root.parent / "pkg"
    done = subprocess.run(["pkgutil", "--expand-full", str(pkg), str(expanded)], stdin=subprocess.DEVNULL,
                          capture_output=True, text=True)
    if done.returncode:
        raise Refused("GF's package %s could not be expanded by pkgutil: %s" % (pkg.name, done.stderr.strip()[-300:]))
    usr = expanded / "Payload" / "usr"
    if not (usr / "local" / "bin" / "gf").is_file():
        raise Refused("GF's package %s holds no usr/local/bin/gf" % pkg.name)
    root.mkdir(parents=True)
    os.rename(usr, root / "usr")


def wrapper(target):
    """The text of bin/gf: GF unpacked at <target>, run with its libraries on DYLD_LIBRARY_PATH."""
    local = target / "usr" / "local"
    return WRAPPER % (local / "lib", local / "bin" / "gf")
