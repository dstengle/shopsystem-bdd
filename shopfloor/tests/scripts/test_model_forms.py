"""`model forms` (design-model-check r55): each file form with its path and what writes it; each command it names
exists, and each item it names is in the plugin's backlog."""
import json
import re
import subprocess
import tomllib

import model_forms
import pytest
import shop_run
import spec_modules
from backlog_testing import REPO, SCRIPTS, git, write_item
from plumbing import layout, plugin_home
from plumbing.frontmatter import frontmatter


def run(*args):
    return shop_run.run(*args, timeout=60)


@pytest.mark.parametrize("command", sorted({tuple(f.command) for f in model_forms.FORMS if f.command}))
def test_each_command_it_names_exists(command):
    script, *words = [w for w in command if not w.startswith("--")]
    done = run(SCRIPTS / script, *words, "--help")
    assert done.returncode == 0, (command, done.stderr)
    for flag in (w for w in command if w.startswith("--")):
        assert flag in done.stdout, (command, done.stdout)


def test_each_form_without_a_command_names_an_item_or_the_hand():
    for form in model_forms.FORMS:
        if form.command:
            continue
        found = re.fullmatch(r"plugin item (b\d+) \(no command yet\)", form.writer)
        assert found or form.writer == "by hand (no command yet)", form
        assert not found or (REPO / ".shop" / "backlog" / ("%s.md" % found.group(1))).is_file(), form


def base_branch(lay):
    """The base branch: the `base` of the delivery settings, else `main`."""
    named = tomllib.loads(lay.delivery.read_text()).get("base") if lay.delivery.is_file() else None
    return named if isinstance(named, str) and named else "main"


def in_the_batch_of_the_branch(lay, item):
    """Whether the checkout of `lay` is on a batch's branch, or a task's, whose plan on the base branch (through the
    shared refs) names `item` in its tasks (b1171)."""
    branch = subprocess.run(["git", "branch", "--show-current"], cwd=lay.folder, capture_output=True, text=True)
    batch = re.fullmatch(r"batch-(\d+)(?:-b\d+)?", branch.stdout.strip())
    if not batch:
        return False
    rel = lay.relative(lay.batches / batch.group(1) / "plan.md")
    plan = subprocess.run(["git", "show", "%s:./%s" % (base_branch(lay), rel)], cwd=lay.folder, capture_output=True,
                          text=True)
    return plan.returncode == 0 and bool(re.search(r"^\| t\d+ \| %s \|" % item, plan.stdout, re.MULTILINE))


def closed(lay, item):
    """Whether the item `item` of the context laid out as `lay` is closed: its status says so, or the batch of the
    branch checked out delivers it, as main will say once the batch is merged."""
    text = (lay.backlog / ("%s.md" % item)).read_text()
    return (bool(re.search(r"^status: (delivered|withdrawn|refused)$", text, re.MULTILINE))
            or in_the_batch_of_the_branch(lay, item))


def test_each_item_it_names_is_open():
    """A form names an item that will give it a command only while that item is open (b451)."""
    lay = layout.of(REPO)
    for form in model_forms.FORMS:
        found = re.fullmatch(r"plugin item (b\d+) \(no command yet\)", form.writer)
        assert not found or not closed(lay, found.group(1)), form


def test_an_item_of_the_batch_its_branch_builds_counts_as_closed(tmp_path):
    """On a batch's branch, or a task's, an item the batch's plan on its base branch names is closed as the merge will
    make it (b1171): the batch's tree, forked before the batch started, still says it is ready."""
    lay = layout.default(tmp_path)
    git(tmp_path, "init", "-q", "-b", "main")
    plan = lay.batches / "7" / "plan.md"
    plan.parent.mkdir(parents=True)
    plan.write_text("---\nstatus: building\nbase: main\n---\n\n| task | item | status | branch |\n"
                    "|---|---|---|---|\n| t1 | b5 | running | batch-7-b5 |\n")
    write_item(tmp_path, "b5", commit=False, status="ready")
    write_item(tmp_path, "b6", commit=False, status="ready")
    git(tmp_path, "add", "-A")
    git(tmp_path, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "base")
    git(tmp_path, "checkout", "-q", "-b", "batch-7-b5")
    plan.unlink()
    assert (closed(lay, "b5"), closed(lay, "b6")) == (True, False)
    git(tmp_path, "checkout", "-q", "-b", "batch-7")
    assert (closed(lay, "b5"), closed(lay, "b6")) == (True, False)
    git(tmp_path, "checkout", "-q", "-b", "other")
    assert not closed(lay, "b5")


def test_it_lists_the_catalogues_the_corpus_and_the_packs():
    paths = {f.path for f in model_forms.FORMS}
    for path in ("grammar/constructs.md", "grammar/corpus/spec/<capability>.md", "grammar/catalogue-entries.toml",
                 "spec/packs/<name>.md"):
        assert path in paths, path


# the forms of an adapter spec's files and of the driven port it realises, each (path, writer)
ADAPTER_FORMS = {
    "adapter spec": ("adapters/<name>/spec/index.md", "plugin item b976 (no command yet)"),
    "adapter decision": ("adapters/<name>/adr/<nnnn>-<slug>.md", "plugin item b976 (no command yet)"),
    "capability of an adapter spec": ("adapters/<name>/spec/capabilities/<name>.md",
                                      "plugin item b976 (no command yet)"),
    "driven port": ("spec/modules/<port>.md", "work line --port"),
}


@pytest.mark.parametrize("name", sorted(ADAPTER_FORMS))
def test_it_lists_the_files_of_an_adapter_spec_and_the_driven_port(name):
    """Each once, with its path and writer (b624), and with no frontmatter entry of its own: the check reads an adapter
    spec's files under their own root, and a driven port as a domain model module."""
    assert [(f.path, f.writer) for f in model_forms.FORMS if f.name == name] == [ADAPTER_FORMS[name]]
    assert name not in model_forms.FRONTMATTER


@pytest.mark.parametrize("name", sorted(ADAPTER_FORMS))
def test_the_reference_page_prints_the_forms_of_an_adapter_spec_as_the_command_does(name):
    page = (plugin_home.DOCS / "reference" / "capability-file.md").read_text()
    assert re.search(r"^%s +%s +%s$" % tuple(map(re.escape, (name, *ADAPTER_FORMS[name]))), page, re.MULTILINE), name


def test_it_lists_no_working_rules():
    """CLAUDE.md is the person's and the sessions' working rules, no file form of a bounded context (b473)."""
    assert "CLAUDE.md" not in {f.path for f in model_forms.FORMS}


def test_it_prints_every_form_on_its_line(tmp_path):
    done = run(SCRIPTS / "spec", "--root", tmp_path, "forms")
    assert done.returncode == 0, done.stderr
    lines = done.stdout.splitlines()
    assert len(lines) == len(model_forms.FORMS)
    for line, form in zip(lines, model_forms.FORMS):
        kinds = model_forms.FRONTMATTER[form.name].kinds if form.name in model_forms.FRONTMATTER else ()
        said = r" +" + re.escape("kind: " + " | ".join(kinds)) if kinds else ""
        assert re.fullmatch(r"%s +%s +%s" % tuple(map(re.escape, form)) + said, line), line
    for path, writer in (("spec/decisions/<nnnn>-<slug>.md", "work decision"),
                         (".shop/records/<date>-<slug>.md", "work record")):
        assert any(f.path == path and f.writer == writer for f in model_forms.FORMS)


def test_each_frontmatter_example_of_the_docs_says_its_kind():
    """A reader copies an example as it is, and the check refuses a file with no `kind:` (b962)."""
    heads = [(page, head) for page in sorted(plugin_home.DOCS.rglob("*.md"))
             if "history" not in page.relative_to(plugin_home.DOCS).parts
             for head in re.findall(r"(?m)^\s*id: [a-z-]+/(?:.+\n)+?(?=\s*(?:---|```|\n))", page.read_text())]
    assert len(heads) >= 20
    bare = [(page.name, head.split()[1]) for page, head in heads if not re.search(r"(?m)^\s*kind: ", head)]
    assert not bare


def test_json_is_one_object(tmp_path):
    done = run(SCRIPTS / "spec", "--root", tmp_path, "forms", "--json")
    forms = json.loads(done.stdout)["content"]["forms"]
    assert forms == [dict(f._asdict(), kind=f.kind) for f in model_forms.FORMS]
    assert {f["kind"] for f in forms} == {"command", "item"}     # no form by hand left once b472 gave the term pack its command


def test_check_refuses_each_form_by_hand_and_passes_with_none(monkeypatch, capsys):
    """`--check` names each form written by hand and exits 1 (b317, b451); with none it exits 0, printing nothing."""
    hand = [f for f in model_forms.FORMS if f.kind == "hand"]
    done = run(SCRIPTS / "spec", "--root", REPO, "forms", "--check")
    assert (done.returncode, done.stdout) == (1 if hand else 0, "")
    for form in hand:
        assert "%s (%s) is written by hand" % (form.name, form.path) in done.stderr
    args = type("A", (), {"check": True, "json": False})()
    monkeypatch.setattr(model_forms, "FORMS", [f for f in model_forms.FORMS if f.kind != "hand"])
    assert model_forms.cmd_forms(args) == 0
    monkeypatch.setattr(model_forms, "FORMS", model_forms.FORMS + [model_forms.Form("x", "x.md", "by hand")])
    assert model_forms.cmd_forms(args) == 1
    assert "x (x.md) is written by hand" in capsys.readouterr().err


def test_json_gives_the_frontmatter_of_each_form_that_has_any(tmp_path):
    """Each form with frontmatter by its name, its kinds with the type of its id and the fields it requires (b928)."""
    done = run(SCRIPTS / "spec", "--root", tmp_path, "forms", "--json")
    said = {f["form"]: f for f in json.loads(done.stdout)["content"]["frontmatter"]}
    assert set(said) <= {f.name for f in model_forms.FORMS} and len(said) == len(model_forms.FRONTMATTER)
    assert said["design-decision"] == {"form": "design-decision", "kinds": {"design-decision": "design-decision"},
                                       "required": ["summary", "status"]}
    assert said["domain model module"]["kinds"] == {"module": "module", "port": "module"}
    assert said["record"]["kinds"]["analysis"] == "record"
    for form in ("capability", "universal conditions file"):
        assert (said[form]["kinds"], said[form]["required"]) == ({"capability": "capability"}, ["title", "language"])
    assert model_forms.kind_of("index file") == "bounded-context"
    assert model_forms.kind_of("vocabulary term") == "vocabulary"


@pytest.mark.parametrize("form, folder", [("item", ".shop/backlog/b*.md"), ("quote", ".shop/quotes/*.md"),
                                          ("directive", ".shop/directives/*.md"),
                                          ("batch plan", ".shop/batches/*/plan.md"),
                                          ("review record", ".shop/batches/*/review-*.md"),
                                          ("defect", ".shop/batches/*/defect-*.md"), ("request", ".shop/requests/q*.md"),
                                          ("batch measurement", ".shop/records/measurements/*.md"),
                                          ("domain model module", spec_modules.rel_folder(REPO) + "/*.md")])
def test_the_files_of_this_repository_have_their_forms_frontmatter(form, folder):
    """Each file of a form whose files say their kind already says one of the form's, with an id of its type and the
    fields the form requires."""
    head = model_forms.FRONTMATTER[form]
    found = sorted(REPO.glob(folder))
    assert found, folder
    for path in found:
        data, _ = frontmatter(path.read_text())
        assert str(data.get("id")).split("/")[0] == head.kinds.get(data.get("kind")), (path, data)
        assert not [f for f in head.required if f not in data], (path, data)


# the forms whose folder the kind form's entry says nothing of: their kinds are the table's alone
NOT_IN_THE_ENTRY = {"batch plan", "review record", "defect", "request", "quote", "directive", "epic"}


def entry_kinds():
    """{each place the entry of the kind form names, a folder or a file: the kinds it names there}."""
    text = (REPO / "spec/vocabulary/upgrades.md").read_text()
    entry = re.search(r"^- \*\*the kind form\*\* .* gives them: (.*)\.$", text, re.MULTILINE).group(1)
    named = {}
    entry = re.sub(r" \([^)]*\)", "", entry)       # an adapter spec's index is checked by model_adapter
    for part in re.split(r", | and (?=`[a-z-]+` in)", entry):
        # "a record ... being in it": a record is of the form with any of the record kinds
        part = part.replace("a record ", "%s in `.shop/records/` " % " ".join("`%s`" % k for k in RECORD_KINDS))
        words = re.findall(r"`([^`]+)`", part.replace("a model file", "`spec/modules/`"))
        kinds = {w for w in words if "/" not in w}
        named.update({w: kinds for w in words if "/" in w})
    return named


RECORD_KINDS = ("analysis", "design", "measurement", "review-finding", "decision-argument", "observation",
                "initiative-archive")


@pytest.mark.parametrize("form", sorted(model_forms.FRONTMATTER))
def test_the_table_names_the_kinds_the_kind_forms_entry_names(form):
    """Each form's kinds are those the entry names for the form's file or folder; a form of one kind of record names
    some of the record kinds (b928)."""
    path, kinds = next(f.path for f in model_forms.FORMS if f.name == form), set(model_forms.FRONTMATTER[form].kinds)
    named = entry_kinds()
    place = next((p for p in named if path == p or p.endswith("/") and path.startswith(p)), None)
    assert (place is None) == (form in NOT_IN_THE_ENTRY), (form, path, named)
    if place == ".shop/records/" and form != "record":
        assert kinds and kinds < named[place]
    elif place:
        assert kinds == named[place]


def test_the_entry_names_the_place_of_each_form_once():
    assert set(entry_kinds()) == {"spec/decisions/", "spec/capabilities/", "spec/universal.md", "spec/vocabulary/",
                                  "spec/modules/", "spec/index.md", ".shop/backlog/", ".shop/records/"}
