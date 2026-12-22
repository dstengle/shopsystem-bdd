"""The first flow kept, the web channel's from shopfloor's work page to the page of an item, passes, and one fault of each
kind planted in it is found; and the surface of the page it ends at passes."""
import dataclasses

import channel_file
import flows_command
import pytest
import surface_check
import surface_file
from flow_file import Step
from flows_world import run_flows
from shop_served import ROOT

OPEN = "pages.open"
STEP = "the step `open-the-item` of the flow `read-an-item-being-built`, by the operation `%s`, "


@pytest.fixture(scope="module")
def channel():
    return channel_file.read(ROOT, "web")


def test_the_flows_of_the_web_channel_have_no_fault():
    done = run_flows(ROOT, "web")
    assert (done.returncode, done.stdout, done.stderr) == (0, "the flows of the channel `web` have no fault\n", "")


@pytest.mark.parametrize("step, more, done, found", [
    ({}, [Step("back", "epic", "item", OPEN)], ["item"],
     ["the page `epic` of the flow `read-an-item-being-built` is not reached from its entry page `work`",
      "the step `back` of the flow `read-an-item-being-built`, by the operation `pages.open`, leaves the page `epic`, "
      "which the channel does not have"]),
    ({}, [], ["item", "work-done"],
     ["the page `work-done` of the flow `read-an-item-being-built` is not reached from its entry page `work`: it is a done "
      "page, so the task `See what is being built and read one item of it` cannot be finished there"]),
    ({}, [Step("again", "work", "batch", OPEN)], ["item"],
     ["the page `batch` of the flow `read-an-item-being-built` is a dead end: no step leaves it, and it is no done page",
      "the step `again` of the flow `read-an-item-being-built`, by the operation `pages.open`, enters the page `batch`, "
      "which the channel does not have"]),
    ({"operation": "pages.search"}, [], ["item"],
     [STEP % "pages.search" + "leaves the page `work`, where no surface offers that operation"]),
])
def test_a_planted_fault_is_found(channel, step, more, done, found):
    flow, = channel.flows
    planted = dataclasses.replace(flow, done=tuple(done), steps=(dataclasses.replace(flow.steps[0], **step), *more))
    assert flows_command.faults(planted, channel.pages, {"work": {OPEN}}) == found


def test_the_surface_of_the_item_page_passes(real_model):
    surface = surface_file.read(ROOT, "item-page")
    assert surface_check.faults(surface, real_model(surface.context)) == []
