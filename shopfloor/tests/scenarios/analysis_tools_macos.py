"""GF's macOS release stood in for, on a machine that is no Mac (toolchain r38): an installer package whose payload holds
usr/local/bin/gf, usr/local/lib and the Python binding under Library/, and a `pkgutil` that expands it as macOS's own
`--expand-full` does, into a folder that must not exist yet."""
import io
import sys
import tarfile

# the stand-in package is a tar of what pkgutil makes of the real one
PKGUTIL = """#!%s
import os, sys, tarfile
option, package, into = sys.argv[1:]
if option != "--expand-full" or os.path.exists(into):
    sys.exit("pkgutil: stand-in given %%r" %% sys.argv[1:])
try:
    with tarfile.open(package) as tar:
        tar.extractall(into)
except tarfile.TarError:
    sys.exit("Could not open package: " + package)
""" % sys.executable
GF = "Payload/usr/local/bin/gf"


def package(pkg, gf):
    """The installer package at <pkg>, its gf the script <gf>, or no gf with None."""
    files = {"PackageInfo": "<pkg-info/>\n", "Payload/usr/local/lib/libpgf.0.dylib": "",
             "Payload/Library/Python/pgf.py": "", **({GF: gf} if gf else {})}
    with tarfile.open(pkg, "w") as tar:
        for name, text in files.items():
            info = tarfile.TarInfo(name)
            info.size, info.mode = len(text.encode()), 0o755
            tar.addfile(info, io.BytesIO(text.encode()))
    return pkg


def pkgutil(folder):
    """The stand-in `pkgutil` in <folder>, a folder for PATH."""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "pkgutil").write_text(PKGUTIL)
    (folder / "pkgutil").chmod(0o755)
    return folder
