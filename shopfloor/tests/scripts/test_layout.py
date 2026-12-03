"""plumbing/layout (b1021): the context folder found at or above where a request starts, the layout a layout file
gives with the default layout's entries for those it leaves out, and each way a layout file is out of its form refused
naming it; plumbing/plugin_home's parts in the plugin."""

import plugin_found
import pytest
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused

PLUGIN = plugin_found.PLUGIN


def test_the_context_folder_is_the_nearest_holding_a_layout_file_or_an_index_file(tmp_path):
    (tmp_path / "spec").mkdir()
    (tmp_path / "spec" / "index.md").write_text("---\nid: x\n---\n")
    deep = tmp_path / "a" / "b"
    deep.mkdir(parents=True)
    assert layout.context_folder(deep) == tmp_path.resolve()
    (tmp_path / "a" / "context.toml").write_text("")
    assert layout.context_folder(deep) == (tmp_path / "a").resolve()


def test_a_request_outside_any_context_folder_keeps_its_own_folder(tmp_path):
    assert layout.found(tmp_path) is None
    assert layout.context_folder(tmp_path) == tmp_path


def test_the_search_stops_at_the_top_level_of_the_git_repository(tmp_path):
    index = layout.located(tmp_path).index
    index.parent.mkdir()
    index.write_text("---\nid: x\n---\n")
    repo = tmp_path / "repo"
    (repo / ".git").mkdir(parents=True)
    (repo / "sub").mkdir()
    assert layout.found(repo / "sub") is None
    assert layout.context_folder(repo) == repo


def test_a_layout_file_gives_its_entries_and_the_default_layout_the_rest(tmp_path):
    (tmp_path / "context.toml").write_text('tests = "checks"\ncode = ["src", "lib"]\nshop = "work"\n')
    found = layout.located(tmp_path)
    assert (found.spec, found.features, found.tests) == (tmp_path / "spec", tmp_path / "features", tmp_path / "checks")
    assert found.code == (tmp_path / "src", tmp_path / "lib")
    assert (found.shop, found.backlog, found.index) == (tmp_path / "work", tmp_path / "work" / "backlog",
                                                       tmp_path / "spec" / "index.md")


@pytest.mark.parametrize("text", ['spec = "', 'spec = 3', 'spec = "/abs"', 'code = "scripts"', 'code = []',
                                  'code = ["/x"]', 'other = "x"'])
def test_a_layout_file_out_of_its_form_is_refused_naming_it(tmp_path, text):
    (tmp_path / "context.toml").write_text(text + "\n")
    with pytest.raises(Refused) as why:
        layout.located(tmp_path)
    assert why.value.names == ["layout file:%s" % (tmp_path / "context.toml")]
    assert why.value.reason == layout.REASON


def test_the_plugin_home_holds_the_plugins_parts():
    assert plugin_home.HOME == PLUGIN
    spec = plugin_home.script("spec")
    assert spec.parent == plugin_found.SCRIPTS and spec.name == "spec"
    assert (plugin_home.GRAMMAR / "check.lp").is_file() and plugin_home.PACKS.is_dir()
    assert (plugin_home.DOCS / "tutorial-steps.json").is_file()



def test_a_layout_names_each_part_of_its_folders_and_a_path_from_the_context_folder(tmp_path):
    (tmp_path / layout.FILE).write_text('spec = "specification"\nfeatures = "behaviour"\nshop = "work"\n')
    found = layout.located(tmp_path)
    named = [found.capability("notes"), found.feature("notes"), found.universal, found.moves, found.vocabulary,
             found.adapter_contracts, found.product, found.quotes, found.contracts, found.modules_table]
    assert [found.relative(p) for p in named] == [
        "specification/capabilities/notes.md", "behaviour/notes.feature", "specification/universal.md",
        "specification/moves.json", "specification/vocabulary", "specification/adapters", "work/product/product.toml",
        "work/quotes", "work/contracts", "work/modules.toml"]
    assert layout.default().index == layout.default(tmp_path).index.relative_to(tmp_path)


def test_the_adapter_specs_are_the_folders_of_the_adapters_folder_that_hold_an_index_file(tmp_path):
    held = layout.default(tmp_path).adapters
    for name in ("b", "a", "none"):
        (held / name).mkdir(parents=True)
    for name in ("b", "a"):
        index = layout.default(held / name).index
        index.parent.mkdir()
        index.write_text("---\nid: x\n---\n")
    assert [s.folder.name for s in layout.located(tmp_path).adapter_specs()] == ["a", "b"]
    assert layout.located(held / "none").adapter_specs() == []


def test_a_path_of_the_plugin_is_named_from_its_home():
    for path in (plugin_home.RULES, plugin_home.CONSTRUCTS, plugin_home.CATALOGUE_ENTRIES):
        assert path.exists() and plugin_home.HOME / plugin_home.relative(path) == path


def test_the_corpus_is_kept_beside_the_plugin_and_a_tree_holds_each_part_at_its_place(tmp_path):
    """The context the plugin is developed in keeps the grammar's corpus beside the plugin, never installed (b1020); a
    tree with a folder of the plugin holds its parts there, any other tree at its top."""
    assert plugin_home.SPEC_CORPUS.is_dir() and plugin_home.HOME not in plugin_home.SPEC_CORPUS.parents
    assert plugin_home.PLACE / plugin_home.in_context(plugin_home.SPEC_CORPUS) == plugin_home.SPEC_CORPUS
    assert plugin_home.in_tree(plugin_home.PLACE, plugin_home.RULES) == plugin_home.RULES
    assert plugin_home.in_tree(tmp_path, plugin_home.RULES) == tmp_path / plugin_home.relative(plugin_home.RULES)
    assert plugin_home.in_tree(tmp_path, plugin_home.SPEC_CORPUS) == tmp_path / plugin_home.in_context(
        plugin_home.SPEC_CORPUS)


def test_a_layout_names_the_tracking_and_execution_paths(tmp_path):
    (tmp_path / layout.FILE).write_text('tests = "checks"\nshop = "work"\n')
    found = layout.located(tmp_path)
    named = [found.delivery, found.contexts_file, found.scratch, found.worktrees, found.script_tests,
             found.scenario_test("pr-review")]
    assert [found.relative(p) for p in named] == [
        "work/delivery.toml", "work/contexts.toml", "work/scratch", "work/worktrees", "checks/scripts",
        "checks/scenarios/test_pr_review.py"]


def test_a_spec_is_copied_at_its_place_with_its_layout_file(tmp_path):
    source, into = tmp_path / "source", tmp_path / "into"
    (source / "specification").mkdir(parents=True)
    (source / layout.FILE).write_text('spec = "specification"\n')
    (source / "specification" / "index.md").write_text("---\nid: x\n---\n")
    into.mkdir()
    layout.located(source).copy_spec(into)
    assert layout.located(into).index.read_text() == "---\nid: x\n---\n"


def test_a_folder_outside_the_context_folder_is_given_relative_to_it(tmp_path):
    (tmp_path / "ctx").mkdir()
    (tmp_path / "ctx" / "context.toml").write_text('shop = "../x"\n')
    found = layout.located(tmp_path / "ctx")
    assert found.relative(found.plugin_version) == "../x/plugin-version"
    assert found.relative(found.plugin_version.resolve()) == "../x/plugin-version"
    assert found.relative(found.index) == layout.default().index.as_posix()
