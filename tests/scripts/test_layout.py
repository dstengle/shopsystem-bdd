"""plumbing/layout (b1021): the context folder found at or above where a request starts, the layout a layout file
gives with the default layout's entries for those it leaves out, and each way a layout file is out of its form refused
naming it; plumbing/plugin_home's parts in the plugin."""
from pathlib import Path

import pytest
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused

PLUGIN = Path(__file__).resolve().parents[2]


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
    assert plugin_home.script("spec") == PLUGIN / "scripts" / "spec"
    assert (plugin_home.GRAMMAR / "check.lp").is_file() and plugin_home.PACKS.is_dir()
    assert (plugin_home.DOCS / "tutorial-steps.json").is_file()
