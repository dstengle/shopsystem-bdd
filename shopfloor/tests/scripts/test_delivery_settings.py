"""The delivery settings form's price of a model (b980): a finite number of 0 or more, in `work settings set` and in
`problems` alike; an agent role's and a node setting's table (i1459)."""
import tomllib

import backlog_testing  # noqa: F401  (the scripts directory on the path)
import delivery_settings
import pytest
from plumbing import layout
from plumbing.shop_files import Refused

PRICES = "{ input = %s, output = 1.0, cache_read = 1.0 }"
NOT_FINITE = ("inf", "+inf", "-inf", "nan")


@pytest.mark.parametrize("number", NOT_FINITE)
def test_set_refuses_a_price_that_is_not_finite_and_writes_nothing(tmp_path, monkeypatch, number):
    monkeypatch.setattr(delivery_settings.shop_files, "committed", lambda *given: given[-1]())
    text = PRICES % number
    with pytest.raises(Refused) as refused:
        delivery_settings.set_setting(tmp_path, "prices.x", text)
    assert refused.value.names == ["setting value:%s" % text]
    assert "finite numbers of 0 or more" in str(refused.value)
    assert not (tmp_path / delivery_settings.rel(tmp_path)).exists()


@pytest.mark.parametrize("number", NOT_FINITE)
def test_problems_names_a_price_that_is_not_finite(number):
    assert delivery_settings.problems("[prices]\nx = %s\n" % (PRICES % number)) == ["prices.x"]


@pytest.mark.parametrize("number", ("0", "0.0", "1.5", "1" + "0" * 400))
def test_a_finite_price_of_0_or_more_is_of_the_form(number):
    assert delivery_settings.problems("[prices]\nx = %s\n" % (PRICES % number)) == []


@pytest.fixture
def context(tmp_path, monkeypatch):
    """A context whose graph adapter contract binds `notes.add to` to a plugin agent and `notes.file` to a script."""
    monkeypatch.setattr(delivery_settings.shop_files, "committed", lambda *given: given[-1]())
    contracts = layout.located(tmp_path).adapter_contracts
    contracts.mkdir(parents=True)
    (contracts / "graph.toml").write_text(
        '[nodes."notes.add to"]\nagent = "a"\n[nodes."notes.file"]\ncommand = "notes file"\n')
    return tmp_path


def test_an_agent_role_is_set_a_model_or_a_table_and_a_node_setting_a_table(context):
    for name, text in (("agents.fixer", "haiku"), ("agents.judge", '{ model = "sonnet", effort = "low" }'),
                       ("nodes.notes.add to", '{ effort = "max", agent = "pr-reviewer" }')):
        delivery_settings.set_setting(context, name, text)
    held = layout.located(context).delivery.read_text()
    assert tomllib.loads(held) == {"agents": {"fixer": "haiku", "judge": {"model": "sonnet", "effort": "low"}},
                                   "nodes": {"notes.add to": {"effort": "max", "agent": "pr-reviewer"}}}
    assert delivery_settings.problems(held) == []


@pytest.mark.parametrize("name, text, named", [
    ("agents.fixer", "gpt", "setting value:gpt"), ("agents.fixer", "3", "setting value:3"),
    ("agents.fixer", '{ effort = "extreme" }', 'setting value:{ effort = "extreme" }'),
    ("nodes.notes.add to", "haiku", "setting value:haiku"),
    ("nodes.notes.add to", '{ agent = "nobody" }', 'setting value:{ agent = "nobody" }'),
    ("nodes.notes.file", '{ effort = "low" }', "setting:nodes.notes.file"), ("nodes", "{}", "setting:nodes"),
    ("agents.planner", "opus", "setting:agents.planner")])
def test_an_agent_setting_out_of_the_form_is_refused(context, name, text, named):
    with pytest.raises(Refused) as refused:
        delivery_settings.set_setting(context, name, text)
    assert refused.value.names == [named]


def test_problems_names_an_agent_role_and_a_node_setting_out_of_the_form():
    text = 'agents.fixer = { effort = "extreme" }\nagents.judge = "opus"\nnodes."notes.add" = { turns = 3 }\n'
    assert delivery_settings.problems(text) == ["agents.fixer", "nodes.notes.add"]
