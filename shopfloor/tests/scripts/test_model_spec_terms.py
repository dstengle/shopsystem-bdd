"""Unit tests of scripts/model_spec's term ids: a condition that shares its word with another entry is
keyed `<term> of <kind>`, so same-named entries are two terms and no v_t2 (a term with two entries)."""

import shop_run
from plumbing import plugin_home
from test_model_spec import INDEX, PATH, CodifiedTest

TWO = ("- **open** (adjective of work-item): A work-item is open when the work-item is not `green`.\n"
       "- **open** (adjective of initiative): An initiative is open when the initiative is not `done`.\n")


class TermIdTest(CodifiedTest):
    def test_same_named_conditions_with_glosses_are_two_terms(self):
        text = INDEX.replace(
            "- **open** (adjective of initiative): its status is not `done` and not `abandoned`.\n", TWO)
        self.write("spec/index.md", text)
        f = self.facts()
        self.assertIn(f'category("term/{PATH}/open-of-work-item", "condition").', f)
        self.assertIn(f'category("term/{PATH}/open-of-initiative", "condition").', f)
        found, _ = self.check()
        self.assertEqual(self.rows(found, "v_t2"), [])

    def test_a_condition_with_a_gloss_and_no_twin_is_keyed_by_its_word(self):
        text = INDEX.replace(
            "- **open** (adjective of initiative): its status is not `done` and not `abandoned`.\n",
            TWO.splitlines(True)[0])
        self.write("spec/index.md", text)
        self.assertIn(f'category("term/{PATH}/open", "condition").', self.facts())


def _model_check(root):
    model = plugin_home.script("spec")
    return shop_run.run(model, "check", cwd=root).stdout


def _codified_2(tmp_path):
    import pathlib
    import shutil
    shutil.copytree(pathlib.Path(__file__).resolve().parent / "fixtures" / "codified-2", tmp_path / "c2")
    return tmp_path / "c2"


def test_a_codified_2_index_has_no_v_t13_for_a_frame_naming_agent(tmp_path):
    """b199: a frame naming grammar 4's base kind `agent`, or an imported pack's kind, reads."""
    out = _model_check(_codified_2(tmp_path))
    assert "v_t13" not in out, out
    assert out.strip().splitlines()[-1].startswith("0 violations"), out


def test_a_codified_1_index_still_reads_agent_as_unknown(tmp_path):
    root = _codified_2(tmp_path)
    index = root / "spec" / "index.md"
    text = index.read_text().replace("language: codified-2", "language: codified-1").replace("imports: [cli]\n", "")
    index.write_text(text)
    out = _model_check(root)
    v_t13 = out.partition("v_t13 ")[2].split("\n\n")[0].splitlines()[1:]
    write = [row for row in v_t13 if row.strip().split(", ")[0].endswith("/write")]
    assert write and 'does not read at "agent"' in write[0], out


def test_two_senses_of_a_verb_beside_a_noun_of_its_word_are_no_v_t2(tmp_path):
    """b475: the verb file's senses (records.file design, plan, ...) beside the noun file are the senses of one
    verb, keyed `file event`, and the noun one term of its own: no term with two entries."""
    root = _codified_2(tmp_path)
    index = root / "spec" / "index.md"
    senses = ("- **file** (verb, action): an agent files a stage. Forms: files, filed. Frame: agent files stage.\n"
              "- **file** (verb, action): an agent files a line. Forms: files, filed. Frame: agent files line.\n")
    text = index.read_text()
    index.write_text(text.replace("- **stage** (noun)", senses + "- **stage** (noun)", 1))
    out = _model_check(root)
    assert "v_t2 " not in out, out


def test_two_entries_of_an_attribute_word_on_one_kind_are_v_t2(tmp_path):
    """b538: an attribute word's entries are senses only when each is of other kinds; two of one kind are a term
    with two entries."""
    root = _codified_2(tmp_path)
    index = root / "spec" / "index.md"
    twice = ("- **reach** (attribute of stage): how far a stage has come. Values (adjective): `near`, `far`.\n"
             "- **reach** (attribute of stage): how far a stage goes. Values (adjective): `short`, `long`.\n")
    text = index.read_text()
    index.write_text(text.replace("- **stage** (noun)", twice + "- **stage** (noun)", 1))
    out = _model_check(root)
    assert "v_t2 " in out, out


def test_two_overlapping_senses_of_a_verb_are_v_t15(tmp_path):
    """b538 f1: two senses of a verb whose frames take the same kinds (as the overlapping entries of
    design_model_check_handlers_conditions.SENSES, said in the fixture's kinds) still give v_t15 under spec check's
    facts beside the attribute senses."""
    root = _codified_2(tmp_path)
    index = root / "spec" / "index.md"
    senses = ("- **mark** (verb, action): a session marks a file. Frame: session marks file.\n"
              "- **mark** (verb, state): a session bears a file's mark. Frame: session marks file.\n")
    text = index.read_text()
    index.write_text(text.replace("- **stage** (noun)", senses + "- **stage** (noun)", 1))
    out = _model_check(root)
    assert "v_t15 " in out, out
