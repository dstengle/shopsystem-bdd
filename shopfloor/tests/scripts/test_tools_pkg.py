"""tools_pkg and install_gf on macOS (i1552), with the package and `pkgutil` stood in for (analysis_tools_macos): no test
here runs macOS."""
import hashlib
import os
import subprocess

import pytest

import tools_grammar
import tools_pkg
from scenarios import analysis_tools_macos as macos

# a gf that says the library path it is run with
GF = "#!/bin/sh\necho 'Grammatical Framework (GF) version 3.12.0'\necho \"$DYLD_LIBRARY_PATH\"\n"


@pytest.fixture
def mac(tmp_path, monkeypatch):
    monkeypatch.setenv("PATH", os.pathsep.join([str(macos.pkgutil(tmp_path / "path")), os.environ["PATH"]]))
    monkeypatch.delenv("DYLD_LIBRARY_PATH", raising=False)
    return tmp_path


def install(mac, gf=GF, **given):
    pkg = macos.package(mac / "release.pkg", gf)
    given = {"url": pkg.as_uri(), "sha256": hashlib.sha256(pkg.read_bytes()).hexdigest(), **given}
    tools_grammar.install_gf(target=mac / "data" / "gf-3.12", system="Darwin", **given)
    return mac / "data" / "gf-3.12"


def test_gf_is_unpacked_and_run_with_its_libraries(mac, capsys):
    target = install(mac)
    assert capsys.readouterr().out == "gf 3.12 downloaded\n"
    said = subprocess.run([str(target / "bin" / "gf")], capture_output=True, text=True).stdout.splitlines()
    assert said[1] == str(target / "usr" / "local" / "lib")


def test_only_the_usr_tree_of_the_package_is_kept(mac):
    target = install(mac)
    assert sorted(path.name for path in target.iterdir()) == ["bin", "usr"]
    assert [path.name for path in target.parent.iterdir()] == ["gf-3.12"]


def test_the_package_and_checksum_follow_the_system(mac, monkeypatch):
    asked = []

    def download(url, into, *_):
        asked.append(url)
        into.write_bytes(b"not a release")
    monkeypatch.setattr(tools_grammar, "download", download)
    for system, sha256 in (("Darwin", tools_pkg.SHA256), ("Linux", tools_grammar.GF_SHA256)):
        with pytest.raises(tools_grammar.Refused, match=sha256):
            tools_grammar.install_gf(target=mac / "gf", system=system)
    assert asked == [tools_pkg.URL, tools_grammar.GF_URL]
    assert asked[0].endswith("/gf-3.12-macos-arm.pkg")


def test_a_package_pkgutil_cannot_expand_is_refused(mac):
    bad = mac / "bad.pkg"
    bad.write_bytes(b"no package")
    with pytest.raises(tools_grammar.Refused, match="pkgutil: Could not open package"):
        install(mac, url=bad.as_uri(), sha256=hashlib.sha256(b"no package").hexdigest())
    assert list((mac / "data").iterdir()) == []


def test_a_package_with_no_gf_is_refused(mac):
    with pytest.raises(tools_grammar.Refused, match="holds no usr/local/bin/gf"):
        install(mac, gf=None)
    assert list((mac / "data").iterdir()) == []


def test_without_pkgutil_the_package_is_refused(mac, monkeypatch):
    monkeypatch.setenv("PATH", str(mac / "nothing"))
    with pytest.raises(tools_grammar.Refused, match="could not be unpacked"):
        install(mac)
