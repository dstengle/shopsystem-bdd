"""spec_coupling's words (checking r148, r149): a word one module's layer defines for another module's element couples
them as a word, and a word two modules each define for their own elements is a homonym of every two of them."""
import domain_model
import pytest
import spec_coupling
import spec_vocabulary


def _entry(term, layer, module):
    element = domain_model.Element("object", term, module)
    return spec_vocabulary.Entry(term, "noun", "object " + term, "", "spec/vocabulary/%s.md" % layer, layer, element)


def _found(monkeypatch, entries):
    monkeypatch.setattr(spec_vocabulary, "entries", lambda root: entries)
    found = {}
    spec_coupling._words("root", found)
    return found


def test_a_word_three_modules_define_for_their_own_is_a_homonym_of_every_two(monkeypatch):
    found = _found(monkeypatch, [_entry("note", x, x) for x in ("a", "b", "c")]
                   + [_entry("note", spec_vocabulary.SHARED, "a")])
    assert {k: (v["words"], v["homonyms"]) for k, v in found.items()} == {
        ("b", "a"): (set(), {"note"}), ("c", "a"): (set(), {"note"}), ("c", "b"): (set(), {"note"})}


def test_a_word_one_module_defines_twice_couples_nothing(monkeypatch):
    assert _found(monkeypatch, [_entry("note", "a", "a"), _entry("note", "a", "a")]) == {}


def test_a_word_meaning_another_modules_element_is_borrowed_not_a_homonym(monkeypatch):
    """b's `note` means a's element: a word of a's coupling by b, and no homonym of a's own `note`."""
    found = _found(monkeypatch, [_entry("note", "a", "a"), _entry("note", "b", "a")])
    assert {k: (v["words"], v["homonyms"]) for k, v in found.items()} == {("a", "b"): ({"note"}, set())}


def test_homonyms_rank_no_coupling(monkeypatch):
    """A coupling of homonyms only is listed with no word, after one of a word."""
    entries = [_entry("x", "a", "a"), _entry("x", "b", "b"), _entry("y", "c", "a")]
    monkeypatch.setattr(spec_vocabulary, "entries", lambda root: entries)
    for part in ("_elements", "_requirements", "_imports"):
        monkeypatch.setattr(spec_coupling, part, lambda root, found: None)
    monkeypatch.setattr(domain_model, "exists", lambda root: True)
    out = spec_coupling.couplings("root")
    assert [(c["module"], c["by"], c["words"], c["homonyms"]) for c in out] == [
        ("a", "c", ["y"], []), ("b", "a", [], ["x"])]
    assert "  homonym: x" in spec_coupling.text(out)


def _repo(tmp_path, files, modules):
    import subprocess
    for name, text in files.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text)
    (tmp_path / ".shop").mkdir()
    (tmp_path / ".shop" / "modules.toml").write_text(modules)
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "-A"], cwd=tmp_path, check=True)
    return tmp_path


def test_imports_between_modules_resolve_bare_dotted_and_from_names(tmp_path):
    """r147: a bare name of the importer's folder, a dotted name under the root and a from-import's module each
    name another module's file (`import store` names no file of b's folder nor of the root); an import within a module
    or of a module the repository does not hold couples nothing."""
    import spec_coupling_imports
    root = _repo(tmp_path, {
        "a/pkg/store.py": "", "a/pkg/__init__.py": "", "a/pkg/deep.py": "", "b/a_kept.py": "",
        "b/shelf.py": "import store\nimport a_kept\nimport os\nfrom a.pkg import deep\nimport b.other\n",
        "b/other.py": "", "b/x.py": "from . import other\n",
    }, '[a]\nfiles = ["a/**", "b/a_*.py"]\n\n[b]\nfiles = ["b/*.py"]\n')
    found = sorted(spec_coupling_imports.imports(root))
    assert found == [("a", "b", "b/shelf.py -> a/pkg/__init__.py"), ("a", "b", "b/shelf.py -> a/pkg/deep.py"),
                     ("a", "b", "b/shelf.py -> b/a_kept.py")]


def test_a_table_of_a_release_before_0_46_is_refused(tmp_path):
    """b927: `modules` without `files` names no file, and is not read as none: refused naming the table and `files`."""
    import spec_coupling_imports
    from plumbing.shop_refused import Refused
    root = _repo(tmp_path, {}, '[a]\nfiles = ["a/*.py"]\n\n[b]\nmodules = ["b/*.py"]\n')
    with pytest.raises(Refused) as why:
        spec_coupling_imports.groups(root)
    assert all(word in str(why.value) for word in (".shop/modules.toml", "[b]", "no files", "shop migrate upgrade"))


def test_a_table_with_modules_is_renamed_by_hand(tmp_path):
    """b994: the refusal says what mends it where no upgrade step is pending, and is read once it is done."""
    import spec_coupling_imports
    from plumbing.shop_refused import Refused
    root = _repo(tmp_path, {}, '[b]\nmodules = ["b/*.py"]\n')
    with pytest.raises(Refused) as why:
        spec_coupling_imports.groups(root)
    assert str(why.value) == (
        ".shop/modules.toml: the table [b] has modules, which a release before 0.46.0 read, and no files: rename its "
        "modules to files, which shop migrate upgrade does in a repository before 0.46.0")
    (root / ".shop/modules.toml").write_text('[b]\nfiles = ["b/*.py"]\n')
    declared = spec_coupling_imports.groups(root)
    assert spec_coupling_imports.module_of_file(declared, "b/x.py") == "b"


def test_a_file_two_tables_match_is_the_first_tables(tmp_path):
    import spec_coupling_imports
    declared = spec_coupling_imports.groups(_repo(
        tmp_path, {}, '[one]\nfiles = ["src/**/*.py"]\n\n[two]\nfiles = ["src/x_*.py"]\n'))
    assert spec_coupling_imports.module_of_file(declared, "src/x_y.py") == "one"
    assert spec_coupling_imports.module_of_file(declared, "src/deep/x_y.py") == "one"
    assert spec_coupling_imports.module_of_file(declared, "other/x_y.py") is None


def test_an_import_resolves_through_a_module_folder(tmp_path):
    """b772: after the importer's folder and the root, a name resolves under each folder that holds a module's file,
    a package's file by the folder above its packages: a test's bare name, a module of `src/` and a dotted name
    through a package (`plumbing.store`), the package's own file in no module, each name a module's file."""
    import spec_coupling_imports
    root = _repo(tmp_path, {
        "src/a_one.py": "", "src/plumbing/__init__.py": "", "src/plumbing/store.py": "",
        "src/kit/__init__.py": "", "src/kit/b_deep.py": "import a_one\nfrom plumbing.store import x\n",
        "src/b_two.py": "import kit.b_deep\n", "tests/b_test.py": "import a_one\n",
    }, '[a]\nfiles = ["src/a_*.py", "src/plumbing/store.py"]\n\n[b]\nfiles = ["src/b_*.py", "src/kit/b_*.py",'
       ' "tests/b_*.py"]\n')
    found = sorted(spec_coupling_imports.imports(root))
    assert found == [("a", "b", "src/kit/b_deep.py -> src/a_one.py"),
                     ("a", "b", "src/kit/b_deep.py -> src/plumbing/store.py"),
                     ("a", "b", "tests/b_test.py -> src/a_one.py")]
    files = set(spec_coupling_imports.tracked(root))
    assert spec_coupling_imports.folders(spec_coupling_imports.groups(root), files) == ["src", "tests"]


def test_a_name_of_one_stem_in_two_module_folders_is_a_same_stem_clash(tmp_path):
    """b785: `import store` from b names `a/store.py` and `c/store.py` alike past b's folder and the root, so it is
    ambiguous and couples nothing; a name one module folder holds still couples."""
    import spec_coupling_imports
    root = _repo(tmp_path, {
        "a/store.py": "", "c/store.py": "", "c/shelf_c.py": "",
        "b/shelf.py": "import store\nimport shelf_c\n",
    }, '[a]\nfiles = ["a/*.py"]\n\n[b]\nfiles = ["b/*.py"]\n\n[c]\nfiles = ["c/*.py"]\n')
    assert sorted(spec_coupling_imports.imports(root)) == [("c", "b", "b/shelf.py -> c/shelf_c.py")]


def test_the_handoff_files_are_the_tracking_modules():
    """The handoffs capability is tracking's (spec/index.md), so its files are in tracking's table (b1191 f2)."""
    import spec_coupling_imports
    from plumbing import plugin_home
    declared = spec_coupling_imports.groups(plugin_home.PLACE)
    for name in ("handoff.py", "handoff_cli.py", "handoff_gather.py"):
        path = plugin_home.relative(plugin_home.SCRIPTS / name)
        assert spec_coupling_imports.module_of_file(declared, path) == "tracking", path
