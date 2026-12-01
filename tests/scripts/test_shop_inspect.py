"""shop_inspect: every part of the shop's configuration that is missing or wrong named at once, each with the command
that mends it (b866, shop r8-r10, r12); a context configuration that cannot be read named too, beside the rest; the
notes example's shop passing (r11)."""
import shop_contexts
import shop_inspect
import shop_run
from docs_testing import EXAMPLE

UNFORMED = "example.org/home/notes"


def _names(root):
    return [name for name, _ in shop_inspect.found(root)]


def _keep(root, text):
    (root / ".shop").mkdir(exist_ok=True)
    (root / shop_contexts.REL).write_text(text)


def test_every_part_is_named_at_once_with_what_mends_it(tmp_path):
    other = "example.org/away/notes"
    _keep(tmp_path, shop_contexts.render([UNFORMED, "bounded-context/example.org/home/notes", other]))
    done = shop_run.run("work", "--root", tmp_path, "inspect")
    assert done.gave("failed") and done.stdout == ""
    ids, version = done.stderr.splitlines()[:2], done.stderr.splitlines()[2:]
    assert [UNFORMED in ids[0], other in ids[1], len(version)] == [True, True, 1]
    assert all(".shop/contexts.toml" in x and "shop work context keep" in x for x in ids)
    assert all(x in version[0] for x in (str(tmp_path.resolve()), ".shop/plugin-version", "shop migrate upgrade"))


def test_a_context_configuration_that_cannot_be_read_is_named_beside_the_rest(tmp_path):
    for text in ("contexts = [", "contexts = 1\n"):
        _keep(tmp_path, text)
        assert _names(tmp_path) == ["context configuration:.shop/contexts.toml", "repository:%s" % tmp_path.resolve()]


def test_an_empty_context_configuration_and_an_empty_version_file_are_named(tmp_path):
    _keep(tmp_path, shop_contexts.render([]))
    (tmp_path / ".shop" / "plugin-version").write_text("\n")
    assert _names(tmp_path) == ["context configuration:.shop/contexts.toml", "plugin version file:.shop/plugin-version"]


def test_the_notes_example_s_shop_passes():
    assert shop_inspect.found(EXAMPLE) == []
