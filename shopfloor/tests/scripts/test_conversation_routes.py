"""conversation_routes' route rules (i1871) held against real exchanges, fixtures/conversation-routes/exchanges.json:
each a message as the person wrote it (R9 and R19 to where their source cuts them), the conversation handoff before it,
written from what is known of the shop's state then, and the route a careful reader gives it. An exchange the rules
settle takes that route; one no rule settles is held as such (`settled` false), the judging agent not run here."""
import json

import conversation_routes
import pytest
from plumbing import layout, plugin_home

FIXTURE = layout.located(plugin_home.PLACE).script_tests / "fixtures" / "conversation-routes"
EXCHANGES = json.loads((FIXTURE / "exchanges.json").read_text(encoding="utf-8"))
BUILD = "The shop: i7 is ready.\n\nShall I start a batch on it?"


def route(message, handoff=""):
    rule = conversation_routes.matching(message, handoff)
    return rule and rule.destination


@pytest.mark.parametrize("one", EXCHANGES, ids=lambda one: one["id"])
def test_a_real_exchange_takes_its_careful_readers_route_or_is_left_to_the_agent(one):
    assert one["route"] in conversation_routes.DESTINATIONS
    assert route(one["message"], one["handoff"]) == (one["route"] if one["settled"] else None)


def test_a_go_ahead_takes_the_route_of_the_proposal_it_answers():
    """Decision 0221: a go-ahead to a proposal that names building builds; any other assent decides."""
    assert route("Go ahead", BUILD) == "build"
    assert route("Yes, please go ahead.", BUILD) == "build"
    assert route("no", BUILD) == "decide"
    assert route("Go ahead", "Shall I drop directive-3?") == "decide"


@pytest.mark.parametrize("message", ["Yes", "Go ahead"])
@pytest.mark.parametrize("handoff, destination", [
    ("Shall I merge batch-547?", "decide"),
    ("Should I hold the batch?", "decide"),
    ("Shall I start the analysis?", "decide"),
    ("Shall I start shaping i7?", "decide"),
    ("Shall I start a batch review?", None),                # a batch named, not clearly offered
    ("Shall I merge batch-547 and start i7?", None),        # building named beside another thing
    ("Shall I build i7?", "build"),
    ("I propose to start i7 and i8. Is that right?", "build"),
    ("Do you want me to start the next batch now?", "build"),
    ("i7 and i8 are ready. Shall I start them?", "build"),
    ("Shall I batch i7 and i8?", "build"),
    ("I propose batching them. Is that right?", "build"),
    ("i7 is ready. Shall I start it?", None),               # started or batched, but the rules cannot tell what
    ("Shall I start on i7?", None),
    ("Shall I batch it?", None),
    ("Shall I merge batch-547 and start it?", None),
    ("Shall I shape i7 and batch it?", None),
    ("Shall I merge batch-546 and batch-547?", "decide"),
    ("The runner failed to start. Shall I drop directive-3?", "decide"),
    ("Shall I move the note to the backlog?", "decide"),
    ("Shall I push the branch?", "decide"),
    ("Shall I carry out the analysis?", "decide"),
])
def test_a_go_ahead_builds_only_where_building_is_what_is_offered(message, handoff, destination):
    assert route(message, handoff) == destination


@pytest.mark.parametrize("offer", [
    "i7 is ready. Shall I just batch it?", "Shall I kick off i7?", "Shall I run the next batch?",
    "Shall I get i7 started?", "Ready to kick off i7?", "Shall I set i7 going?", "Shall I put i7 through?",
    "Shall I add i7 to the batch?", "Shall I merge batch-547 and kick off i7?",
    "Shall I merge batch-547? Shall I run i7?", "I propose to build i7.\n\nShall I carry out the proposal?",
    "i7 is ready. Shall I move on to i7?", "i7 is ready. Shall I move on to it?", "Shall I move to i7?",
    "Shall I move ahead with i7?", "i7 is ready. Shall I push i7 through?", "Shall I push through i7 and i8?",
    "Shall I push ahead with the next one?", "i7 is ready. Shall I carry out i7?", "Shall I carry out the item?",
    "i7 is ready. Shall I carry out the work?", "Shall I merge batch-547 and move on to i7?"])
def test_an_offer_to_build_in_words_no_rule_knows_is_never_settled_as_decide(offer):
    """batch-547's review 3 f8 and batch-551's review 1 f2: answered `Yes`, such an offer builds or is left to the
    judging agent (i1874, i1888)."""
    assert route("Yes", "The shop: here is where we are.\n\n" + offer) in ("build", None)


def test_a_choice_of_what_to_build_is_left_to_the_agent():
    assert route("Let's go with i7", "Which shall I build next, i7 or i8?") is None
    assert route("Let's go with the blue one", "Which theme do you like?") == "decide"


@pytest.mark.parametrize("message, handoff", [
    ("Go ahead", ""),                                                      # nothing is left open
    ("Go ahead", "Shall I drop directive-3?\n\nIt is dropped."),            # nor is it any more
    ("Yes", "Shall I build i7 or shape i8?"),                               # which of the two
    ("Go ahead", "Did the batch pass?"),                                    # building named, not proposed
    ("Yes, but why?", BUILD),
    ("Please do the 0.77.0 release. Please also start a research item on ui specification.", ""),
    ("Start i7 and shape i8", ""),
    ("Start i7. Remember that I am away tomorrow.", ""),
    ("Start i7 and remember that I am away tomorrow", ""),
    ("Merge batch-5 and build i7", ""),
    ("How is batch-547 going?", ""),                                        # the shop's state, or how a thing works
    ("How are the batches doing?", ""),
    ("How is the release going?", ""),
    ("", BUILD),
    ("...", BUILD),
])
def test_an_unclear_message_is_matched_by_no_rule(message, handoff):
    assert route(message, handoff) is None


def test_the_text_of_an_idea_labelled_backlog_is_its_own():
    assert route("Backlog item: a dark theme. It follows the terminal's.") == "keep"
    assert route("Backlog item: a dark theme. Start i7.") is None
