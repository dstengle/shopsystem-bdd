"""plumbing/shop_layout (b1011): the context folders a shop file lists, the shop folder alone while it lists none, each
way a shop file is out of its form refused naming it, and the refusal of a shop folder that lists context folders
and holds no bounded context; the module of this checkout, loaded by its path."""
import importlib.util
from pathlib import Path

import pytest
import toolchain
from plumbing.shop_refused import Refused


def _own():
    spec = importlib.util.spec_from_file_location("shop_layout_here", Path(toolchain.SCRIPTS, "plumbing",
                                                                          "shop_layout.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


shop_layout = _own()


def test_the_context_folders_listed_are_returned_in_their_order(tmp_path):
    shop_layout.file(tmp_path).write_text(shop_layout.render({"b": "two", "a": "one/deep"}, record="b"))
    assert shop_layout.contexts(tmp_path) == [tmp_path / "two", tmp_path / "one/deep"]
    assert shop_layout.read(tmp_path)["record"] == "b"


@pytest.mark.parametrize("text", [None, "", "[contexts]\n"])
def test_a_shop_folder_listing_none_is_its_one_context_folder(tmp_path, text):
    if text is not None:
        shop_layout.file(tmp_path).write_text(text)
    assert shop_layout.contexts(tmp_path) == [tmp_path]


@pytest.mark.parametrize("data, why", [(b"\xff", "not UTF-8"), (b"contexts = [", "not TOML"),
                                       (b"other = 1\n", "no entry other"),
                                       (b"contexts = ['a']\n", "table of relative folders"),
                                       (b"[contexts]\na = '/abs'\n", "table of relative folders")])
def test_a_shop_file_out_of_its_form_is_refused_naming_it(tmp_path, data, why):
    shop_layout.file(tmp_path).write_bytes(data)
    with pytest.raises(Refused) as refused:
        shop_layout.listed(tmp_path)
    assert why in str(refused.value)
    assert refused.value.names == ["shop file:%s" % shop_layout.file(tmp_path)]


def test_a_shop_folder_that_lists_contexts_and_holds_none_is_refused(tmp_path):
    shop_layout.file(tmp_path).write_text(shop_layout.render({"a": "a"}))
    with pytest.raises(Refused) as refused:
        shop_layout.refuse_bare(tmp_path, lambda folder: False)
    assert refused.value.reason == shop_layout.BARE
    assert refused.value.names == ["shop file:%s" % shop_layout.file(tmp_path)]
    shop_layout.refuse_bare(tmp_path, lambda folder: True)
    shop_layout.file(tmp_path).write_text("[contexts]\n")
    shop_layout.refuse_bare(tmp_path, lambda folder: False)


def test_a_name_that_is_no_bare_key_is_quoted(tmp_path):
    shop_layout.file(tmp_path).write_text(shop_layout.render({"a b": "x", "c-d_e": "y"}))
    assert list(shop_layout.listed(tmp_path)) == ["a b", "c-d_e"]
