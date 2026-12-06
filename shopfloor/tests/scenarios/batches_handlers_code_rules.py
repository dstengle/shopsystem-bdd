"""Handlers of batches' scenario of a review brief that holds no code rule the context does not hold (r240, b1206),
each taking only a step of a scenario of its group (`mine`), first in its key's chain. The scenario's repository is
given a settings file, `.shop/delivery.toml`, that holds no `[review] checks` and no `[code] rules`; a review brief
holds a code rule when its runs hold the rule's check, `tools check` of the layout rule, `tools size` of the size
rule. The Then reads the checks the brief of `work batch brief` runs in the repository (batch_brief's `checks`, the
commands of its `## Runs`) and finds neither among them."""
import importlib
import sys
from pathlib import Path

from plumbing import layout, plugin_home

F = sys.modules["shop_world_four"]
four, parts = F.four, F.parts
GROUPS = {"g240"}
RULES = {"layout": "tools check", "size": "tools size"}      # each code rule's check, as a review brief runs it
SETTINGS = '[batch]\ntests = "python3 -c pass"\n'


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def scripts(name):
    if str(plugin_home.SCRIPTS) not in sys.path:
        sys.path.insert(0, str(plugin_home.SCRIPTS))
    return importlib.import_module(name)


@first("GivenK", "review brief")
@first("GivenK", "code rule")
def given_thing(step):
    """`a review brief r1`, `a code rule c1`: the brief the Then reads, and every code rule the plugin applies."""
    if not mine(step):
        return False


@first("GivenDoes", "holds")
def given_holds(step):
    """`no settings file holds a review check` (`the code rule c1`): the repository's settings file holds no `[review]`
    and no `[code]` table; `the review brief r1 holds the code rule c1`: what the Then finds the brief does not."""
    if not mine(step):
        return False
    if step.text.startswith("no settings file holds "):
        path = layout.located(step.repo).delivery
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(SETTINGS, encoding="utf-8")
        return None
    if [k for k, _ in parts(step)] != ["review brief", "code rule"]:
        return False


def then_not_kept(step):
    """`the batches service does not keep the review brief r1`: no check the brief runs is a code rule's check."""
    if not mine(step):
        return False
    data = scripts("batch_git").delivery(step.repo)
    assert "review" not in data and "code" not in data, data
    commands = scripts("batch_brief").checks(step.repo, step.repo, "main")
    assert commands, "the brief runs the plugin's default checks"
    held = [(rule, c) for c in commands for rule, check in RULES.items() if check in c]
    assert not held, (step.text, held, commands)


for _verb in sys.modules["vocab"].vocab4.requested.KEEPS:      # every spelling of keep the step is tried as
    first("ThenDoesNot", _verb)(then_not_kept)
