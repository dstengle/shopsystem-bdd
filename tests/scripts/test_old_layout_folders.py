"""model_facts.read_layout: a folder of the old layout (decisions, work, records) under the root is a file problem
naming scripts/migrate, unless the context's layout file names it as one of the layout's own folders or a folder in
one (b1059, r61)."""
import model_facts
from plumbing import layout


def _named(root):
    """The file problems the layout reading names, the old folder each names."""
    return [p for p in model_facts.Model(root).read().problems if "run scripts/migrate" in p]


def _old(root):
    """The old layout's folders under the root, by their name."""
    return {old.name: old for old, _ in layout.default(root).old_folders()}


def test_a_shop_folder_the_layout_file_names_is_no_old_folder(tmp_path):
    (tmp_path / layout.FILE).write_text('shop = "work"\n')
    layout.located(tmp_path).backlog.mkdir(parents=True)
    assert layout.located(tmp_path).shop == _old(tmp_path)["work"]
    assert _named(tmp_path) == []


def test_a_spec_and_shop_at_the_context_folder_hold_no_old_folder(tmp_path):
    (tmp_path / layout.FILE).write_text('spec = "."\nshop = "."\n')
    found = layout.located(tmp_path)
    for folder in (found.decisions, found.work, found.records):
        folder.mkdir(parents=True)
    assert _named(tmp_path) == []


def test_a_shop_folder_inside_an_old_folder_is_no_old_folder(tmp_path):
    (tmp_path / layout.FILE).write_text('shop = "work/kept"\n')
    layout.located(tmp_path).backlog.mkdir(parents=True)
    assert _named(tmp_path) == []


def test_an_old_folder_with_the_default_layout_is_still_named(tmp_path):
    old = _old(tmp_path)
    for name in ("work", "records", "decisions"):
        old[name].mkdir()
    named = _named(tmp_path)
    assert len(named) == 3 and all(any(p.startswith(n + "/:") for p in named) for n in old if old[n].is_dir()), named


def test_an_old_folder_the_moved_layout_does_not_name_is_still_named(tmp_path):
    (tmp_path / layout.FILE).write_text('shop = "work"\n')
    records = _old(tmp_path)["records"]
    records.mkdir()
    assert [p.split(":")[0] for p in _named(tmp_path)] == [records.name + "/"]
