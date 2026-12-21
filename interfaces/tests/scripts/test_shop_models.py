"""shop_models: the domain model read from the facts the shop program prints, and each way it cannot be read."""
import pytest
from domain_models import Unreadable
from shop_models import ShopModels, model
from surfaces_world import CONTEXT, MODULE, World, plugin


@pytest.fixture
def world(tmp_path, monkeypatch):
    monkeypatch.setenv("CLAUDE_PLUGIN_ROOT", str(plugin()))
    return World(tmp_path)


def unreadable(world, context=CONTEXT):
    with pytest.raises(Unreadable) as why:
        ShopModels(world.root).read(context)
    return str(why.value)


def test_the_model_of_a_context_is_read(world):
    read = ShopModels(world.root).read(CONTEXT)
    assert read.objects == {"note"}
    assert read.attributes == {"note.status"}
    assert read.operations == {"notes.list", "notes.remove"}
    assert read.refusable == {"notes.remove"}


def test_an_attribute_of_two_objects_is_read_of_each():
    text = 'here("x").\nobj_module("a b", "m").\nlinearises("t", "attribute status (a b, c)").\noutcome: done\n'
    assert model(text).attributes == {"a b.status", "c.status"}


def test_a_context_the_shop_does_not_list_is_not_read(world):
    assert "lists no such context" in unreadable(world, "elsewhere")


@pytest.mark.parametrize("right, wrong", [("object note", "objekt note"), ("  attributes: status:", "  attributes status")])
def test_a_model_block_that_does_not_parse_is_not_read(world, right, wrong):
    world.write(world.spec / "modules" / "notes.md", MODULE.replace(right, wrong))
    assert "reads no bounded context" in unreadable(world)


def test_a_shop_with_no_program_is_not_read(world, monkeypatch):
    monkeypatch.delenv("CLAUDE_PLUGIN_ROOT")
    assert "no shop program" in unreadable(world)


def test_a_folder_in_no_shop_is_not_read(world):
    (world.shop / "shop.toml").unlink()
    assert "no shop.toml" in unreadable(world)
