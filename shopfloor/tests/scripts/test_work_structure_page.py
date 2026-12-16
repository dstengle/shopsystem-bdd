"""The work structure page (i1680): `plugin/docs/work-structure.md` is what `spec show work` gives of this context, so a
change to the domain model or the vocabulary that leaves it stale fails here until `shop spec show work --write`
writes it again; the documentation's index and its concepts page link it; and the Mermaid it draws reads whatever a
work object or a state is called."""
import spec_work_structure as S
from plumbing import plugin_home


def test_the_page_does_not_differ_from_the_work_structure():
    page = S.page(plugin_home.PLACE)
    assert page == plugin_home.DOCS / "work-structure.md"
    assert page.read_text(encoding="utf-8") == S.structure(plugin_home.PLACE)["text"], (
        "plugin/docs/work-structure.md is stale: run `shop spec show work --write`")


def test_the_index_and_the_concepts_page_link_the_page():
    for name in ("index.md", "concepts.md"):
        assert "](work-structure.md)" in (plugin_home.DOCS / name).read_text(encoding="utf-8"), name


def test_a_work_object_of_two_words_or_a_hyphen_is_a_node_mermaid_reads():
    lines = S.flowchart({"work objects": ["design-decision", "use case"],
                         "arrows": [{"from": "design-decision", "relation": "supersedes", "to": "design-decision"}]})
    assert lines == ["```mermaid", "flowchart LR", '  design_decision["design-decision"]', '  use_case["use case"]',
                     '  design_decision -->|"supersedes"| design_decision', "```"]


def test_a_state_diagram_names_each_state_once_and_draws_each_transition():
    lines = S.state_diagram({"object": "item", "lifecycle": "status",
                             "transitions": [["ready", "in-batch"], ["in-batch", "ready"]]})
    assert lines == ["```mermaid", "stateDiagram-v2", '  state "ready" as s0', '  state "in-batch" as s1',
                     "  s0 --> s1", "  s1 --> s0", "```"]


def test_a_meaning_holding_a_bar_keeps_its_table_cell():
    shown = {"work objects": [], "arrows": [], "state diagrams": [], "terms": [{"term": "x", "meaning": "a | b."}]}
    assert "| x | a \\| b. |" in S.text(shown).splitlines()
