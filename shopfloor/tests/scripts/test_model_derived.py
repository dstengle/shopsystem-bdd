"""The requirements an aggregate's structure gives, in `spec check` and in the adapter contract (i1600), beyond checking's
r213 and r214: a reason neither a line nor a derived requirement states still fails, the contract's generated list
holds each derived requirement of its operation by its own name, checked both ways (v_a5, v_a6), and a feature without
the scenario of one is stale (i1607)."""
import shutil

import adapter_annotate
import adapter_cli
import features_generate
import model_check
import model_facts
import shop_run
import spec_modules
from plumbing import layout, plugin_home

FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
MODEL = "```model\naggregate tag\n  holds: note\nuse case notes.archive: removes note\n"
ARCHIVE, NAME = "operation archive(note)  outcomes: done", "tag/presence/notes.archive"


def _context(tmp_path, reasons=""):
    root = tmp_path / "ctx"
    shutil.copytree(FIXTURE.spec, layout.located(root).spec)
    shutil.copytree(FIXTURE.features, layout.located(root).features)
    path = next(p for p in spec_modules.files(root) if p.stem == "notes")
    text = path.read_text()
    assert ARCHIVE in text
    path.write_text(text.replace("```model\n", MODEL, 1).replace(ARCHIVE, ARCHIVE + reasons, 1))
    return root


def _found(root, *codes):
    found, _ = model_check.solve(model_facts.Model(root).read())
    return sorted((name,) + tuple(args) for name, args in found if name in codes)


def test_a_reason_no_requirement_states_still_fails(tmp_path):
    root = _context(tmp_path, " | refused: note outside the tag, shelf full")
    assert _found(root, "v_m4") == [("v_m4", "notes.archive", "shelf full")]


def test_a_feature_without_a_derived_requirement_s_scenario_is_stale(tmp_path):
    """Told as any stale feature is, by `features generate --check`; none is once it is generated, nor fails v_s1 (i1607)."""
    root = _context(tmp_path)
    stale = shop_run.run("features", "generate", "--check", "--root", root, "notebook")
    assert stale.returncode == 1 and "notebook.feature" in stale.stdout + stale.stderr, (stale.stdout, stale.stderr)
    feature = layout.located(root).feature("notebook")
    feature.write_text(features_generate.generate(root, layout.located(root).capability("notebook")))
    assert "@" + NAME in feature.read_text() and _found(root, "v_s1") == []
    assert shop_run.run("features", "generate", "--check", "--root", root, "notebook").returncode == 0


def test_the_adapter_contract_holds_a_derived_requirement_by_its_name(tmp_path):
    root = _context(tmp_path)
    assert ("v_a5", "notes.archive", NAME) in _found(root, "v_a5")
    adapter_annotate.annotate(root)
    assert adapter_cli.read(root).operations["notes.archive"].requirements[-1] == NAME
    assert adapter_annotate.stale(root) == [] and _found(root, "v_a5", "v_a6") == []
    path = next(p for p in spec_modules.files(root) if p.stem == "notes")
    path.write_text(path.read_text().replace("use case notes.archive: removes note\n", ""))
    assert _found(root, "v_a6") == [("v_a6", "notes.archive", NAME)]
