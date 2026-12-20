"""spec_compose and a kind of agent as the actor of a trigger (i1755), beyond composition's scenarios, over
test_spec_compose's context with two of them: one whose noun is not its object's name, one a kind of the other, each "a"
where the line first names it and "the" after, and the trigger actor refused naming no pack's kind of agent."""
import pytest
import spec_modules
from plumbing import layout
from test_spec_compose import INDEX, MODEL, TERMS, _changed, composed, refused

AGENTS = {"tickets": (("object roadmap\n", ("object session kind of agent\n  attributes: mood: calm | busy\n\n"
                                             "object pilot kind of session\n\nobject roadmap\n")),
                      ("rest()  outcomes: done\n",
                       ("rest()  outcomes: done\n  operation join(session)  outcomes: done\n"
                        "  operation prune(roadmap)  outcomes: done\n"))),
          "terms": (("- **roadmap** (noun)",
                     ("- **helper** (noun) → object session. One sitting of an agent. Plural: helpers.\n"
                      "- **pilot** (noun) → object pilot. A helper that leads. Plural: pilots.\n"
                      "- **mood** (attribute) → attribute session.mood. How a helper is.\n"
                      "- **join** (verb, action) → operation epics.join. Forms: joins, joined. "
                      "Frame: <actor> joins <helper>.\n"
                      "- **prune** (verb, action) → operation epics.prune. Forms: prunes, pruned. "
                      "Frame: the person prunes <roadmap>.\n"
                      "- **roadmap** (noun)")),)}


@pytest.fixture(scope="module")
def agents(tmp_path_factory):
    """`root`'s context with a session, a kind of agent whose noun is helper, and a pilot, a kind of session (i1755)."""
    repo = tmp_path_factory.mktemp("agents")
    lay = layout.located(repo)
    for path, text in ((lay.index, INDEX), (spec_modules.path(repo, "tickets"), _changed(MODEL, AGENTS["tickets"])),
                       (lay.vocabulary / "tickets.md", _changed(TERMS, AGENTS["terms"]))):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return repo


RESTS = {"trigger_verb": "rest", "trigger_object": None}


@pytest.mark.parametrize("slots, line", [
    ({"trigger_actor": "helper"}, "When a helper shows a roadmap, the epics service shall return an item."),
    ({"trigger_actor": "pilot", **RESTS, "response_object": "pilot"},
     "When a pilot rests, the epics service shall return the pilot."),
    ({"trigger_actor": "helper", **RESTS, "condition_thing": "helper", "condition_value": "calm"},
     "While the mood of a helper is `calm`, when the helper rests, the epics service shall return an item."),
    ({"trigger_actor": "pilot", "trigger_verb": "join", "trigger_object": "helper"},
     "When a pilot joins a helper, the epics service shall return an item."),
    ({**RESTS, "trigger_verb": "start"}, "When the person starts, the epics service shall return an item."),
    ({"trigger_actor": "helper", **RESTS, "trigger_verb": "start", "condition_thing": "helper",
      "condition_value": "calm"},       # a verb of no operation (i1765)
     "While the mood of a helper is `calm`, when the helper starts, the epics service shall return an item."),
])
def test_a_kind_of_agent_is_the_actor_of_a_trigger_by_its_noun(agents, slots, line):
    assert composed(agents, **slots) == line


@pytest.mark.parametrize("slots, slot, accepts", [
    ({"trigger_actor": "service"}, "trigger actor", ["helper", "pilot", "the person"]),    # no pack's kind of agent
    ({"trigger_actor": "agent"}, "trigger actor", ["helper", "pilot", "the person"]),
    ({"trigger_actor": "helper", "trigger_verb": "prune"}, "trigger verb", ["join", "rest", "show", "start"]),
])
def test_a_trigger_of_a_kind_of_agent_is_refused_naming_what_it_accepts(agents, slots, slot, accepts):
    assert refused(agents, **slots) == (slot, accepts)
