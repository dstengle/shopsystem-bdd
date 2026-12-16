"""context_packages (i1656) where the scenarios do not reach: the requirements a dependency file holds, read from
`requirements.txt` (comments, blank lines and pip's options left out) and `pyproject.toml`'s `[project] dependencies`,
each once; the package a requirement names; none where the context holds no dependency file, and no probe then."""
import context_packages


def test_requirements_txt_holds_each_requirement_but_comments_and_options(tmp_path):
    (tmp_path / "requirements.txt").write_text(
        "# the program's\ntextual>=8.2  # the screen\n\n-r other.txt\n--index-url https://x\nPyYAML==6.0.1\n")
    assert context_packages.held(tmp_path) == ["textual>=8.2", "PyYAML==6.0.1"]


def test_pyproject_dependencies_are_held_too_each_once(tmp_path):
    (tmp_path / "requirements.txt").write_text("textual>=8.2\n")
    (tmp_path / "pyproject.toml").write_text('[project]\nname = "x"\ndependencies = ["textual>=8.2", "rich"]\n')
    assert context_packages.held(tmp_path) == ["textual>=8.2", "rich"]


def test_a_pyproject_that_does_not_parse_holds_none(tmp_path):
    (tmp_path / "pyproject.toml").write_text("[project\n")
    assert context_packages.held(tmp_path) == []


def test_the_package_a_requirement_names():
    written = ("textual>=8.2", "zope.interface", "a-b[extra]~=1", "x; python_version>'3'")
    assert [context_packages.name(r) for r in written] == ["textual", "zope.interface", "a-b", "x"]


def test_missing_are_the_requirements_the_probe_found_no_version_of():
    found = {"textual": None, "rich": "13.0", "virtualenv": True}
    assert context_packages.missing(["textual>=8.2", "rich"], found) == ["textual>=8.2"]


def test_a_context_that_holds_no_dependency_file_lacks_nothing(tmp_path, monkeypatch):
    import tools_env
    def probed(*_):
        raise AssertionError("probed")

    monkeypatch.setattr(tools_env, "versions", probed)
    assert context_packages.lacking(tmp_path) is None
