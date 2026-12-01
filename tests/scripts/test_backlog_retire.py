"""`work line --import`, `--retire-model` and `--retire-term` (b672): the item's `### imports` and `### retirements`
blocks kept and read back byte for byte, a second import or retirement of one thing refused; laid over the spec (the
import into spec/index.md, the element and the entries that mean it, the term)."""
import backlog_items
import backlog_lines
import backlog_section
from backlog_testing import work
from test_backlog_terms import modelled  # noqa: F401  (the fixture)
from upgrades import module_field


def _item(repo):
    return backlog_items.find(repo, "b1")


def _given(repo):
    for args in (["--import", "time"], ["--into", "notebook", "--retire-model", "object tag"],
                 ["--retire-term", "low"]):
        done = work(repo, "line", "b1", *args)
        assert done.returncode == 0, done.stderr


def test_the_blocks_are_kept_and_read_back(modelled):  # noqa: F811
    _given(modelled)
    blocks = backlog_section.read(_item(modelled), "b1")
    assert blocks.imports == ["time"]
    assert [tuple(r) for r in blocks.retirements] == [("model line", "object tag", "notes"),
                                                       ("term", "low → value note.priority low", "notes")]
    text = _item(modelled).sections["Requirements"]
    assert backlog_section.render(blocks) == text
    assert "### imports\n\n- pack `time`\n\n### retirements\n\n- model line `object tag` in notes" in text


def test_a_second_import_or_retirement_is_refused(modelled):  # noqa: F811
    _given(modelled)
    for args in (["--import", "time"], ["--retire-term", "low"]):
        done = work(modelled, "line", "b1", *args)
        assert done.returncode == 1 and "usage:" not in done.stderr, (args, done.stderr)


def test_the_import_of_a_pack_the_index_imports_is_kept(modelled):  # noqa: F811
    """drafting r73: `request`, which spec/index.md imports already, kept in the item and laid once."""
    _given(modelled)
    done = work(modelled, "line", "b1", "--import", "request")
    assert done.returncode == 0, done.stderr
    assert backlog_section.read(_item(modelled), "b1").imports == ["time", "request"]
    backlog_lines.lay_onto(modelled, _item(modelled), [])
    assert "imports: [request, time]" in (modelled / "spec/index.md").read_text()


def test_the_lay_takes_out(modelled):  # noqa: F811
    _given(modelled)
    files = []
    backlog_lines.lay_onto(modelled, _item(modelled), files)
    assert "imports: [request, time]" in (modelled / "spec/index.md").read_text()
    model = (modelled / "spec/modules/notes.md").read_text().split("\n")
    assert "object tag" not in model and "  relations: of → note (one)" not in model
    words = (modelled / "spec/vocabulary/notes.md").read_text()
    assert "- **tag** (noun)" not in words and "- **low**" not in words and "- **high**" in words


def test_a_module_retired_in_the_old_form_is_read_and_written_as_a_module(modelled):  # noqa: F811
    """f1 of batch-189: the old bullet (`upgrades.module_field.OLD`) is the retirement of a module, the item's next
    command writes it with `module`, and the two forms of one retirement are one thing there twice."""
    path = modelled / ".shop/backlog/b1.md"
    was = path.read_text()
    old, new = "- %s `laying`" % module_field.OLD, "- module `laying`"
    path.write_text(was.rstrip("\n") + "\n\n## Requirements\n\n### retirements\n\n%s\n" % old)
    assert [tuple(r) for r in backlog_section.read(_item(modelled), "b1").retirements] == [("module", "laying", "laying")]
    done = work(modelled, "line", "b1", "--retire-term", "low")
    assert done.returncode == 0, done.stderr
    assert "### retirements\n\n%s\n- term `low" % new in path.read_text() and old not in path.read_text()
    path.write_text(path.read_text().replace(new, "%s\n%s" % (new, old)))
    done = work(modelled, "line", "b1", "--import", "time")
    assert done.returncode == 1 and "the retirement of the module laying is there twice" in done.stderr, done.stderr
