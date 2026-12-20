"""`work line --capability` (b317): a new capability written as a block of an item, lines and terms going into it with
`--into`, laid over a copy of `spec/` as its file and Composition row, and through the readiness bar."""
import shutil

import backlog_items
import backlog_lines
import backlog_section
import readiness_bar
import spec_modules
from backlog_section import Block, Group
from backlog_testing import git, work, write_item

LINE = ("While an initiative is `started`, when the person runs `work abandon` on the initiative, `work` shall set the "
        "status of the initiative to `abandoned`.")
NEW = ("a person shelving things", "service", "Things kept on a shelf.")


def blocks(repo, name="b1"):
    return backlog_lines.read(backlog_items.find(repo, name), backlog_items.rel_of(repo, name))


def made(repo):
    write_item(repo, "b1", status="shaped")
    done = work(repo, "line", "b1", "--capability", "shelf", "--narrator", NEW[0], NEW[2])
    assert done.returncode == 0, done.stderr
    assert done.stdout == 'b1 "Fix the parser": a new capability shelf\n'


def test_it_writes_the_block_and_lines_go_into_it(ready_repo):
    made(ready_repo)
    assert git(ready_repo, "show", "--name-only", "--format=", "HEAD").split() == [".shop/backlog/b1.md"]
    done = work(ready_repo, "line", "b1", "--into", "shelf", LINE)
    assert done.returncode == 0 and done.stdout.endswith("shelf#r1 %s\n" % LINE), done.stderr
    assert blocks(ready_repo) == [Block("shelf", [], [Group("r1", "Fix the parser", [("r1", LINE)])], new=NEW)]
    text = (ready_repo / ".shop" / "backlog" / "b1.md").read_text()
    assert "### shelf\n\nnarrator: %s\ngroup: service\npurpose: %s\n\n#### [r1] Fix the parser\n%s\n" % (
        NEW[0], NEW[2], LINE) in text      # in no group (drafting r156, i1760)


def test_it_refuses_an_existing_capability_a_second_block_and_a_bad_group(ready_repo):
    write_item(ready_repo, "b1", status="shaped")
    done = work(ready_repo, "line", "b1", "--capability", "work-queue", "--narrator", "n", "p")
    assert done.returncode == 1 and "the capability work-queue exists" in done.stderr, done.stderr
    done = work(ready_repo, "line", "b1", "--capability", "shelf", "--narrator", "n", "--group", "other", "p")
    assert done.returncode == 1 and "neither service nor guarantees" in done.stderr, done.stderr
    assert work(ready_repo, "line", "b1", "--capability", "shelf", "--narrator", "n", "p").returncode == 0
    done = work(ready_repo, "line", "b1", "--capability", "shelf", "--narrator", "n", "p")
    assert done.returncode == 1 and "holds a block of the capability shelf" in done.stderr, done.stderr
    done = work(ready_repo, "line", "b1", "--capability", "shelf2", "p")
    assert done.returncode == 1 and "takes --narrator" in done.stderr, done.stderr


def test_lay_writes_the_file_and_row(ready_repo, tmp_path_factory):
    tmp_path = tmp_path_factory.mktemp("copy")
    made(ready_repo)
    assert work(ready_repo, "line", "b1", "--into", "shelf", LINE).returncode == 0
    item = backlog_items.find(ready_repo, "b1")
    shutil.copytree(ready_repo / "spec", tmp_path / "spec")
    files = []
    assert backlog_lines.lay_onto(tmp_path, item, files) == ["shelf"]
    assert files == ["spec/index.md"]
    text = (tmp_path / "spec" / "capabilities" / "shelf.md").read_text()
    assert text.startswith("---\nid: capability/ex.com/prod/ctx/shelf\nkind: capability\ntitle: Shelf\nnarrator: %s\ngroup: service\n"
                           "module: shelf\nspecifies: service shelf\nlanguage: codified-2\nretired: []\n---\n\n# Shelf\n\n"
                           "## Purpose\n%s\n\n## Behaviour\n" % (NEW[0], NEW[2]))
    assert "### [r1] Fix the parser\n%s\n" % LINE in text
    assert "## Terms" not in text
    laid = (tmp_path / "spec" / "index.md").read_text()
    assert laid.count("## Composition") == 1
    assert "| module | kind | capabilities |\n|---|---|---|\n| shelf | module | shelf |" in laid


def test_an_item_making_a_capability_passes_the_bar(ready_repo):
    made(ready_repo)
    assert work(ready_repo, "line", "b1", "--into", "shelf", LINE).returncode == 0
    reasons, _ = readiness_bar.check(ready_repo, backlog_items.find(ready_repo, "b1"))
    assert reasons == []


def test_a_new_capability_and_a_chore_exclude_each_other(ready_repo):
    """b316's chore and b317's capability block: each refused on an item holding the other."""
    made(ready_repo)
    done = work(ready_repo, "chore", "b1", "--file", "scripts/x.py", "--check", "true")
    assert done.returncode == 1 and "### shelf" in done.stderr, done.stderr
    write_item(ready_repo, "b2", status="shaped")
    assert work(ready_repo, "chore", "b2", "--file", "scripts/x.py", "--check", "true").returncode == 0
    done = work(ready_repo, "line", "b2", "--capability", "shelf", "--narrator", "n", "p")
    assert done.returncode == 1 and "a chore and requirement lines exclude each other" in done.stderr, done.stderr


def test_lay_names_the_capability_in_its_module_row(tmp_path):
    from backlog_capability import lay
    (tmp_path / "spec" / "capabilities").mkdir(parents=True)
    was = ("---\nid: bounded-context/ex.com/prod/ctx\n---\n\n## Composition\n\n| module | kind | capabilities |\n"
           "|---|---|---|\n| shelf | core | notes |\n| other | supporting | x |\n\n## Upstreams\n")
    (tmp_path / "spec" / "index.md").write_text(was)
    block = Block("shelf", [], [], new=NEW[:1] + ("guarantees",) + NEW[2:])
    files = []
    lay(tmp_path, block, files)
    laid = (tmp_path / "spec" / "index.md").read_text()
    assert "| shelf | core | notes, shelf |\n| other | supporting | x |" in laid, laid
    assert "specifies: the shelf guarantees" in (tmp_path / "spec" / "capabilities" / "shelf.md").read_text()


OLD = ("---\nid: bounded-context/ex.com/prod/ctx\n---\n\n## Composition\n\nThe capabilities by module.\n\n"
       "### shelf (core)\n\n| capability | narrator | group |\n|---|---|---|\n| `notes` | the person | service |\n\n"
       "### other (supporting)\n\n| capability | narrator | group |\n|---|---|---|\n| `x` | the person | service |\n"
       "| `y` | the person | guarantees |\n\n### Retired in 0.31.0\n\n| capability | narrator | group |\n|---|---|---|\n"
       "| `gone` | the person | service |\n\n## Upstreams\n")


def test_lay_writes_an_index_of_old_tables_in_the_index_form(tmp_path):
    """f1 of batch-51: an index whose Composition holds the old `| capability | narrator | group |` tables is written
    in the index form, each module's row from the capability files' `module:` and its kind from spec/modules/<module>.md, the
    new capability in its module's row."""
    from backlog_capability import lay
    caps = tmp_path / "spec" / "capabilities"
    caps.mkdir(parents=True)
    for name, where in (("notes", "shelf"), ("x", "other"), ("y", "other"), ("gone", None)):
        (caps / ("%s.md" % name)).write_text("---\nid: c/%s\n%s---\n" % (name, "module: %s\n" % where if where else ""))
    (tmp_path / "spec" / "modules").mkdir()
    spec_modules.path(tmp_path, "other").write_text("---\nkind: module\n---\n")
    (tmp_path / "spec" / "index.md").write_text(OLD)
    block = Block("shelf", [], [], new=NEW)
    files = []
    lay(tmp_path, block, files)
    laid = (tmp_path / "spec" / "index.md").read_text()
    assert laid == ("---\nid: bounded-context/ex.com/prod/ctx\n---\n\n## Composition\n\nThe capabilities by module.\n\n"
                    "| module | kind | capabilities |\n|---|---|---|\n| shelf | core | notes, shelf |\n"
                    "| other | module | x, y |\n\n### Retired in 0.31.0\n\n| capability | narrator | group |\n"
                    "|---|---|---|\n| `gone` | the person | service |\n\n## Upstreams\n"), laid


REPO = ("---\nid: bounded-context/ex.com/prod/ctx\n---\n\n## Composition\n\nPlugin 0.38.0: the domain contract.\n\n"
        "### specification (core)\n\n| capability | narrator | group |\n|---|---|---|\n| `decisions` | the person | service |\n"
        "\n### upgrades (generic)\n\n| capability | narrator | group |\n|---|---|---|\n| `upgrades` | the person | service |\n"
        "\n### Retired in 0.38.0\n\nEvery line moved with a new id: `backlog`, `intake`.\n\n### Retired in 0.31.0\n\n"
        "| capability | narrator | group |\n|---|---|---|\n| `supervision` | the person who started `work run` | service |\n"
        "\n## Testing\n\n- The suite.\n")


def test_lay_keeps_the_retired_subsections_of_an_index_shaped_as_this_repositorys(tmp_path):
    """f1 of batch-51: of an index shaped as this repository's spec/index.md, the module subsections become the index
    form's table (a module's kind from its `### <module> (<kind>)` heading where no model file gives one) and every other
    subsection (the Retired lists) is kept verbatim after it."""
    from backlog_capability import lay
    caps = tmp_path / "spec" / "capabilities"
    caps.mkdir(parents=True)
    for name, where in (("decisions", "specification"), ("upgrades", "upgrades"), ("supervision", None)):
        (caps / ("%s.md" % name)).write_text("---\nid: c/%s\n%s---\n" % (name, "module: %s\n" % where if where else ""))
    (tmp_path / "spec" / "index.md").write_text(REPO)
    block = Block("shelf", [], [], new=NEW)
    files = []
    lay(tmp_path, block, files)
    laid = (tmp_path / "spec" / "index.md").read_text()
    assert laid == ("---\nid: bounded-context/ex.com/prod/ctx\n---\n\n## Composition\n\nPlugin 0.38.0: the domain "
                    "contract.\n\n| module | kind | capabilities |\n|---|---|---|\n| specification | core | decisions |\n"
                    "| upgrades | generic | upgrades |\n| shelf | module | shelf |\n\n### Retired in 0.38.0\n\nEvery line moved with a new id: "
                    "`backlog`, `intake`.\n\n### Retired in 0.31.0\n\n| capability | narrator | group |\n|---|---|---|\n"
                    "| `supervision` | the person who started `work run` | service |\n\n## Testing\n\n- The suite.\n"), laid


def test_a_new_capability_in_the_old_form_is_read_and_written_with_module(ready_repo):
    """f1 of batch-189: the item file's old field of the module (`backlog_section.OLD`) is read as `module:`, the
    item's next command writes `module:` alone, and the old field and `module:` in one block are refused."""
    path = write_item(ready_repo, "b1", status="shaped")
    head = path.read_text() + "\n## Requirements\n\n### shelf\n\nnarrator: %s\ngroup: service\npurpose: %s\n" % (NEW[0], NEW[2])
    old = "%s: stock\n" % backlog_section.OLD
    path.write_text(head + old + "kind: port\n")
    assert blocks(ready_repo) == [Block("shelf", [], [], new=NEW + ("stock", "port"))]
    done = work(ready_repo, "line", "b1", "--into", "shelf", LINE)
    assert done.returncode == 0, done.stderr
    text = path.read_text()
    assert "purpose: %s\nmodule: stock\nkind: port\n\n#### [r1]" % NEW[2] in text and old not in text
    path.write_text(head + old + "module: stock\n")
    done = work(ready_repo, "line", "b1", "--into", "shelf", LINE)
    assert done.returncode == 1 and "a `module:` line that is not in the order" in done.stderr, done.stderr
    path.write_text(head + old)
    git(ready_repo, "commit", "-aqm", "an item of an earlier release")
    done = work(ready_repo, "line", "b1", "--remove", "shelf")
    assert done.returncode == 0 and "### shelf" not in path.read_text(), done.stderr
