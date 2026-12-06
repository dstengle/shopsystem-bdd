"""An item's terms of the shared vocabulary (b398) laid over a spec that has no shared vocabulary yet: the file made
in the vocabulary form with no `module:`, the entry at the end of its `## Terms`."""
from types import SimpleNamespace

import backlog_model
import spec_vocabulary
from backlog_section import read
from plumbing import layout, shop_files

INDEX = "---\nid: bounded-context/ex.com/prod/ctx\nlanguage: codified-2\n---\n\n# Ctx\n"
ENTRY = "- **the person** (proper noun) → actor the person. The human at the terminal."


def test_a_shared_term_laid_makes_the_shared_vocabulary_of_no_module(tmp_path):
    lay = layout.located(tmp_path)
    lay.index.parent.mkdir(parents=True)
    lay.index.write_text(INDEX)
    blocks = read(SimpleNamespace(sections={"Requirements": "### shared model\n\n" + ENTRY}, name="b1"), "b1")
    files = []
    backlog_model.lay(tmp_path, blocks, files)
    path = lay.vocabulary / ("%s.md" % spec_vocabulary.SHARED)
    data, body = shop_files.frontmatter(path.read_text())
    assert files == [lay.relative(path)]
    assert data["kind"] == "vocabulary" and "module" not in data, data
    assert body.rstrip("\n").split("\n")[-1] == ENTRY and "# Shared words" in body, body
