"""toml_edit: a value and a key written as TOML that tomllib reads back as they were, inf, -inf and nan and a character
outside the Basic Multilingual Plane among them (b678, product r75, r76)."""
import tomllib

import pytest
from plumbing import toml_edit


@pytest.mark.parametrize("value", [float("inf"), float("-inf"), float("nan"), [float("inf"), {"a": float("nan")}],
                                   1.5, 1e300, 7, True])
def test_a_number_reads_back(value):
    assert repr(tomllib.loads("v = %s" % toml_edit.literal(value))["v"]) == repr(value)


TEXTS = ["\U0001F600", "a \U0001F600 \"b\" \\c", "caf\u00e9", "\uffff", "\U00010000\U0010ffff", "\x00\x1f\x7f\r\n\t", ""]


@pytest.mark.parametrize("text", TEXTS)
def test_a_text_reads_back_as_a_value_and_as_a_key(text):
    assert tomllib.loads("v = %s" % toml_edit.literal(text)) == {"v": text}
    assert tomllib.loads("%s = 1" % toml_edit.name((text,))) == {text: 1}
    assert tomllib.loads("[a.%s]" % toml_edit.name((text,))) == {"a": {text: {}}}


def test_a_setting_of_such_a_text_and_key_is_set_and_set_again():
    once = toml_edit.with_key("", ("\U0001F600",), ("k \U0001F600",), "\U0001F600")
    again = toml_edit.with_key(once, ("\U0001F600",), ("k \U0001F600",), "two")
    assert tomllib.loads(again) == {"\U0001F600": {"k \U0001F600": "two"}}
