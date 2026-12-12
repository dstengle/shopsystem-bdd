"""shop_inspect: every part of the shop's configuration that is missing or wrong named at once, each with the command
that mends it (b866, shop r8-r10, r12); a file out of its form named too, beside the rest (b990, r13); the remedy of the plugin
version file followed to a passing inspection, the spec unchanged; the notes example's shop passing (r11); an `[agents]` key that is no agent role
not named, an agent role's model out of form named (r23), and a node setting of an operation no plugin agent runs (r27)."""
import shutil
import subprocess

import pytest
import shop_contexts
import shop_inspect
import shop_run
from docs_testing import EXAMPLE
from plumbing import layout

VERSION_FILE = ".shop/plugin-version"
UNFORMED = "example.org/home/notes"


def _names(root):
    return [name for name, _ in shop_inspect.found(root)]


def _keep(root, text):
    (root / ".shop").mkdir(exist_ok=True)
    (root / shop_contexts.rel(root)).write_text(text)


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


def test_a_file_that_is_not_utf_8_is_named_beside_the_rest(tmp_path):
    (tmp_path / ".shop").mkdir()
    (tmp_path / shop_contexts.rel(tmp_path)).write_bytes(b"\xff")
    (tmp_path / VERSION_FILE).write_bytes(b"0.47.0 \xff\n")
    assert _names(tmp_path) == ["context configuration:.shop/contexts.toml", "plugin version file:.shop/plugin-version"]
    assert ".shop/contexts.toml is not UTF-8" in dict(shop_inspect.found(tmp_path))[_names(tmp_path)[0]]
    done = shop_run.run("work", "--root", tmp_path, "inspect")
    assert done.gave("failed") and len(done.stderr.splitlines()) == 2, done.stdout + done.stderr


def test_a_shop_folder_the_layout_moves_is_inspected_there(tmp_path):
    (tmp_path / "context.toml").write_text('shop = "work"\n')
    layout.default(tmp_path).shop.mkdir()
    (tmp_path / VERSION_FILE).write_text("0.47.0\n")
    [(name, message)] = shop_inspect.version(tmp_path)
    assert name == "repository:%s" % tmp_path.resolve() and "plugin version file work/plugin-version;" in message
    (tmp_path / "work").mkdir()
    (tmp_path / "work" / "plugin-version").write_text("\n")
    [(name, message)] = shop_inspect.version(tmp_path)
    assert name == "plugin version file:work/plugin-version", name
    assert message.startswith("the plugin version file work/plugin-version holds no version"), message
    (tmp_path / "work" / "plugin-version").write_text("0.47.0\n")
    assert shop_inspect.version(tmp_path) == []


def test_the_context_commands_refuse_a_context_configuration_that_is_not_utf_8(tmp_path):
    root = _example(tmp_path)
    (root / shop_contexts.rel(root)).write_bytes(b"\xff")
    for command in (["keep", "bounded-context/example.org/notes/other"], ["list"]):
        done = shop_run.run("work", "--root", root, "context", *command)
        assert done.gave("refused") and "is not UTF-8" in done.stderr, done.stdout + done.stderr


def _git(root, *args):
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *args], cwd=root, check=True,
                          capture_output=True, text=True).stdout


def _example(tmp_path):
    root = tmp_path / "notes"
    shutil.copytree(EXAMPLE, root)
    _git(root, "init", "-q", "-b", "main")
    for key, value in (("user.name", "t"), ("user.email", "t@example.org")):
        _git(root, "config", key, value)
    _git(root, "add", "-A", "-f")
    _git(root, "commit", "-q", "-m", "example")
    return root


@pytest.mark.parametrize("held", [None, b"", b"banana\n", b"\xff"])
def test_the_remedy_of_the_plugin_version_file_passes_the_inspection_the_spec_unchanged(tmp_path, held):
    root = _example(tmp_path)
    release = (root / VERSION_FILE).read_text()
    if held is None:
        _git(root, "rm", "-q", VERSION_FILE)
    else:
        (root / VERSION_FILE).write_bytes(held)
        _git(root, "add", "-f", VERSION_FILE)
    _git(root, "commit", "-q", "-m", "fault")
    [(_, message)] = shop_inspect.found(root)
    assert all(x in message for x in ("write the release the repository is on in it, one line", "commit the file",
                                      "then run `shop migrate upgrade`"))
    assert ("0.23.1" in message) == (held is None) and "and that" not in message
    (root / VERSION_FILE).write_text(release)
    done = shop_run.run("migrate", "upgrade", cwd=root)
    assert "uncommitted" in done.stderr, done.stdout + done.stderr
    _git(root, "add", "-f", VERSION_FILE)
    _git(root, "commit", "-q", "-m", "the release")
    done = shop_run.run("migrate", "upgrade", cwd=root)
    assert done.gave("done"), done.stdout + done.stderr
    assert shop_inspect.found(root) == []
    assert _git(root, "diff", "--stat", "HEAD~2", "--", "spec") == "" and _git(root, "status", "--porcelain") == ""


def test_migrate_says_a_plugin_version_file_that_is_not_utf_8_holds_no_version(tmp_path):
    root = _example(tmp_path)
    (root / VERSION_FILE).write_bytes(b"\xff")
    said = ".shop/plugin-version holds no version: it is not UTF-8"
    for command in (["status"], ["upgrade"]):
        done = shop_run.run("migrate", *command, cwd=root)
        assert done.gave("refused") and said in done.stderr, done.stdout + done.stderr
    hook = shop_run.run("migrate", "status", "--hook", cwd=root)
    assert hook.returncode == 0 and hook.stdout == "Tell the person that %s.\n" % said, hook.stdout + hook.stderr


def test_the_notes_example_s_shop_passes():
    assert shop_inspect.found(EXAMPLE) == []


def test_an_agents_key_that_is_no_agent_role_is_not_named_but_an_out_of_form_model_is(tmp_path):
    delivery = layout.located(tmp_path).delivery
    delivery.parent.mkdir(parents=True, exist_ok=True)
    delivery.write_text('[agents]\nplanner = "opus"\nimplementer = "gpt"\n')
    assert [name for name, _ in shop_inspect.agents(tmp_path)] == ["agent role:implementer"]


def test_a_node_setting_of_an_operation_bound_to_no_plugin_agent_is_named(tmp_path):
    """i1459: an operation with a script command's binding, one with none, and a table out of form; one in its form is
    not named, nor is any for its binding while the graph adapter contract cannot be read."""
    lay = layout.located(tmp_path)
    for folder in (lay.delivery.parent, lay.adapter_contracts):
        folder.mkdir(parents=True, exist_ok=True)
    contract = lay.adapter_contracts / "graph.toml"
    contract.write_text('[nodes."notes.add"]\nagent = "a"\n[nodes."notes.file"]\ncommand = "notes file"\n')
    lay.delivery.write_text("".join('nodes."notes.%s" = { effort = "%s" }\n' % x for x in (
        ("add", "low"), ("file", "low"), ("list", "low"))))
    found = dict(shop_inspect.nodes(tmp_path))
    assert list(found) == ["node setting:notes.file", "node setting:notes.list"]
    assert all("binds it to no plugin agent" in x and "shop work settings set" in x for x in found.values())
    contract.write_text("nodes = [")
    assert shop_inspect.nodes(tmp_path) == []
    lay.delivery.write_text("nodes = 3\n")
    assert [name for name, _ in shop_inspect.nodes(tmp_path)] == ["node setting:nodes"]
