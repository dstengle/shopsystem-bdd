"""GF's Debian package unpacked without dpkg-deb (b1085): the package's ar members read, its data archive
(`data.tar.zst`, `.xz`, `.gz` or plain) extracted with tarfile. A zstd archive, as GF 3.12's is, is decompressed by
Python's own `compression.zstd` (3.14 on), else the `zstd` program on PATH, else the `zstandard` wheel at its pin in the
interpreter running tools, installed there first when it lacks it (decision 0035)."""
import shutil
import subprocess
import sys
import tarfile

from plumbing import shop_refused

ZSTANDARD = "0.25.0"
DECOMPRESS = ("import sys, zstandard\nwith open(sys.argv[1], 'rb') as i, open(sys.argv[2], 'wb') as o:\n"
              "    zstandard.ZstdDecompressor().copy_stream(i, o)\n")


class Refused(shop_refused.Refused):
    pass


def members(deb):
    """(name, bytes) of each member of the ar archive <deb>."""
    with open(deb, "rb") as f:
        if f.read(8) != b"!<arch>\n":
            raise Refused("%s is not a Debian package" % deb)
        while True:
            header = f.read(60)
            if len(header) < 60:
                return
            size = int(header[48:58].decode().strip())
            yield header[:16].decode().strip().rstrip("/"), f.read(size)
            if size % 2:
                f.read(1)


def unpack(deb, root, install_wheel, which=shutil.which):
    """The files of <deb>'s data archive extracted into the folder <root>, beside which the archive is written while
    it is read. `install_wheel(name, pin)` installs a wheel into the interpreter running tools."""
    found = next(((name, blob) for name, blob in members(deb) if name.startswith("data.tar")), None)
    if found is None:
        raise Refused("%s holds no data archive" % deb)
    name, blob = found
    tar = root.parent / "data.tar"
    if name.endswith(".zst"):
        packed = root.parent / name
        packed.write_bytes(blob)
        unzstd(packed, tar, install_wheel, which)
        packed.unlink()
    else:
        tar.write_bytes(blob)
    with tarfile.open(tar) as archive:
        archive.extractall(root, **({"filter": "data"} if hasattr(tarfile, "data_filter") else {}))
    tar.unlink()


def unzstd(packed, into, install_wheel, which=shutil.which):
    """The zstd file <packed> decompressed into <into>."""
    try:
        from compression import zstd
    except ImportError:
        zstd = None
    if zstd is not None:
        with zstd.open(packed) as source, open(into, "wb") as out:
            shutil.copyfileobj(source, out)
        return
    if which("zstd"):
        run(["zstd", "-d", "-q", "-f", "-o", str(into), str(packed)], packed)
        return
    if subprocess.run([sys.executable, "-c", "import zstandard"], capture_output=True).returncode:
        install_wheel("zstandard", ZSTANDARD)
    run([sys.executable, "-c", DECOMPRESS, str(packed), str(into)], packed)


def run(command, packed):
    done = subprocess.run(command, capture_output=True, text=True)
    if done.returncode:
        raise Refused("%s could not be decompressed: %s" % (packed.name, done.stderr.strip()[-300:]))
