"""The newcomer's glossary (b1111, b1179): docs/glossary.md gives each word of the plugin a newcomer meets (bounded
context, controlled language, shop, item, batch, ready, upstream, GF; the words tutorial steps 0-6 use, outcome to
scenario; the words met after the first batch, directive to retired) in bold with a plain-words sentence, each
tutorial word is used in tutorial.md before its step 7, and the README and the docs' home link it."""
import re

from plumbing import plugin_home

TUTORIAL_WORDS = ('outcome', 'actor', 'capability', 'model', 'service', 'spec', 'vocabulary', 'job', 'core',
                  'subdomain', 'pack', 'quote', 'module', 'narrator', 'operation', 'lifecycle', 'frame', 'scenario')
LATER_WORDS = ('directive', 'design-decision', 'record', 'retired')
WORDS = ("bounded context", "controlled language", "shop", "item", "batch", "ready", "upstream", "gf") \
    + TUTORIAL_WORDS + LATER_WORDS
GLOSSARY = plugin_home.DOCS / "glossary.md"
ENTRY = re.compile(r"^- \*\*([^*]+)\*\*: (\S.*)$", re.MULTILINE)


def _entries(text):
    return {word.lower(): sentence for word, sentence in ENTRY.findall(text)}


def test_each_word_has_a_plain_words_entry():
    entries = _entries(GLOSSARY.read_text(encoding="utf-8"))
    assert [w for w in WORDS if len(entries.get(w, "").split()) < 4] == []


def test_retired_has_both_its_meanings():
    retired = _entries(GLOSSARY.read_text(encoding="utf-8")).get("retired", "")
    assert "requirement" in retired and "capability" in retired


def test_each_tutorial_word_is_used_before_the_first_batch():
    tutorial = (plugin_home.DOCS / "tutorial.md").read_text(encoding="utf-8")
    before = tutorial.split("\n## 7.", 1)[0].lower()
    assert [w for w in TUTORIAL_WORDS if not re.search(r"\b%s\b" % re.escape(w), before)] == []


def test_a_word_left_out_is_caught():
    text = GLOSSARY.read_text(encoding="utf-8")
    broken = re.sub(r"^- \*\*Upstream\*\*:.*$", "", text, flags=re.MULTILINE)
    assert "upstream" in _entries(text) and "upstream" not in _entries(broken)


def test_the_readme_and_the_docs_home_link_it():
    assert "](docs/glossary.md)" in plugin_home.README.read_text(encoding="utf-8")
    assert "](glossary.md)" in (plugin_home.DOCS / "index.md").read_text(encoding="utf-8")
