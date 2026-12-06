"""The newcomer's glossary (b1111): docs/glossary.md gives each word of the plugin a newcomer meets (bounded
context, controlled language, shop, item, batch, ready, upstream, GF) in bold with a plain-words sentence, and the
README and the docs' home link it."""
import re

from plumbing import plugin_home

WORDS = ("bounded context", "controlled language", "shop", "item", "batch", "ready", "upstream", "gf")
GLOSSARY = plugin_home.DOCS / "glossary.md"
ENTRY = re.compile(r"^- \*\*([^*]+)\*\*: (\S.*)$", re.MULTILINE)


def _entries(text):
    return {word.lower(): sentence for word, sentence in ENTRY.findall(text)}


def test_each_word_has_a_plain_words_entry():
    entries = _entries(GLOSSARY.read_text(encoding="utf-8"))
    assert [w for w in WORDS if len(entries.get(w, "").split()) < 4] == []


def test_a_word_left_out_is_caught():
    text = GLOSSARY.read_text(encoding="utf-8")
    broken = re.sub(r"^- \*\*Upstream\*\*:.*$", "", text, flags=re.MULTILINE)
    assert "upstream" in _entries(text) and "upstream" not in _entries(broken)


def test_the_readme_and_the_docs_home_link_it():
    assert "](docs/glossary.md)" in plugin_home.README.read_text(encoding="utf-8")
    assert "](glossary.md)" in (plugin_home.DOCS / "index.md").read_text(encoding="utf-8")
