"""The work page's front end (i1844) beside what Python holds of it: its types, an artifact's among them, are those the
pages' adapter contract states, its menu the one of the pages Python writes; and the built app the server answers, run on a shop with something
in every list, links what `shop work open --work --json` links, in the order of the width it opens at."""
import re
import tomllib

import front_end_testing as F
import pages_data_testing as T
import spec_page_shell
import spec_page_work
from plumbing import layout, plugin_home

SOURCES = F.WEB / "src"
NAMES = {"string": "string", "integer": "number", "null": "null"}


def _type(schema):
    """The TypeScript type of a property's schema."""
    if "$ref" in schema:
        return schema["$ref"].rpartition("/")[2]
    if "enum" in schema:
        return " | ".join("'%s'" % value for value in schema["enum"])
    if schema["type"] == "array":
        return _type(schema["items"]) + "[]"
    kinds = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
    return " | ".join(NAMES[kind] for kind in kinds)


def test_the_types_of_the_data_are_those_the_contract_states():
    contract = tomllib.loads((layout.located(plugin_home.PLACE).adapter_contracts / "pages.toml").read_text())
    stated = ["export interface %s {\n%s}\n" % (name, "".join(
        "  %s: %s\n" % (key, _type(held)) for key, held in schema["properties"].items()))
        for name, schema in contract["components"]["schemas"].items()]
    written = "".join((SOURCES / name).read_text() for name in ("workPageData.ts", "artifactData.ts"))
    assert re.findall(r"^export interface .*?^}\n", written, re.DOTALL | re.MULTILINE) == stated


def test_the_menu_is_the_one_of_the_pages_python_writes():
    entries = re.findall(r"\{ shown: '([^']*)', to: '([^']*)'", (SOURCES / "Menu.tsx").read_text())
    assert entries == [(shown, to) for shown, to, _ in spec_page_shell.MENU]


def test_the_app_the_server_answers_links_what_the_page_s_data_names(tmp_path):
    T.write(tmp_path)
    with F.served(tmp_path) as address:
        shown = F.drawn(address + spec_page_work.ADDRESS)
    assert shown["title"] == "The work of %s" % T.EXPECTED["shop"]
    links = ["/" + link["for"] for link in spec_page_work.opened(tmp_path).links]
    # the app opens in jsdom, which matches no width: its columns stand one under another, Being built first
    start = len(T.EXPECTED["prioritized"]) + sum(1 + len(epic["to_deliver"]) for epic in T.EXPECTED["upcoming"])
    end = start + sum(1 + len(batch["items"]) for batch in T.EXPECTED["building"])
    assert shown["links"] == links[start:end] + links[:start] + links[end:]
    for batch in T.EXPECTED["building"]:
        assert "%s %s" % (batch["name"], batch["status"]) in shown["headings"]
        assert all(item["title"] in shown["text"] for item in batch["items"])
