"""The first flow kept, the web channel's from shopfloor's work page to the page of an item, passes, and one fault of each
kind planted in it is found; and the page it ends at is as the channel says, drawn by the real browser."""
import dataclasses
import urllib.parse

import channel_file
import flows_command
import pytest
import surface_check
import surface_file
from channels_world import run
from chromium_drawings import ChromiumDrawings
from flow_file import Step
from flows_world import run_flows
from shop_models import ShopModels
from test_web_channel import FILLED, ROOT, opened, written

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


def test_the_surface_of_the_item_page_passes():
    surface = surface_file.read(ROOT, "item-page")
    assert surface_check.faults(surface, ShopModels(ROOT).read(surface.context)) == []


@pytest.mark.parametrize("item", ["i1", "i2", "i3"])
def test_the_page_of_an_item_passes(tmp_path, item):
    with opened(written(tmp_path, FILLED)) as address:
        done = run(ROOT, ChromiumDrawings(), "web", "item", urllib.parse.urljoin(address, "/" + item), "filled")
    assert (done.returncode, done.stdout, done.stderr) == (0, "the page `item` passes\n", "")


def test_the_page_of_a_batch_is_not_taken_for_an_items(tmp_path):
    with opened(written(tmp_path, FILLED)) as address:
        done = run(ROOT, ChromiumDrawings(), "web", "item", urllib.parse.urljoin(address, "/batch-2"), "filled")
    assert done.returncode == 1 and "the element `item` is not drawn in the place `head`" in done.stdout
