"""Each skill's description opens with what the person says or wants, in their words (b1109): the first sentence of
every plugin/skills/*/SKILL.md description names the person and holds no backquote, no <...> placeholder, no slash
path, no 'codified' and no version or numbered code; the triggers on internal state follow in later sentences. No
part of a description names 'codified', a language version, a numbered code or the old plugin name shopsystem-bdd
(b1140)."""
import re
import unittest

from plumbing import plugin_home

SKILLS = plugin_home.SKILLS
SENTENCE_END = re.compile(r"[.;](\s|$)")
FORBIDDEN = (
    ("a backquote", re.compile(r"`")),
    ("a <...> placeholder", re.compile(r"<[^>]*>")),
    ("a slash path", re.compile(r"\S/|/\S")),
    ("'codified'", re.compile(r"codified", re.IGNORECASE)),
    ("a version or numbered code", re.compile(r"\b[A-Za-z]+-\d+\b|\blanguage \d|\bv\d")),
)
ANYWHERE = (
    ("'codified'", re.compile(r"codified", re.IGNORECASE)),
    ("a version or numbered code", re.compile(r"\b[A-Za-z]+-\d+\b|\blanguage \d|\bv\d")),
    ("the old plugin name", re.compile(r"shopsystem-bdd", re.IGNORECASE)),
)
THE_PERSON = re.compile(r"\bthe person\b|\byou\b", re.IGNORECASE)


def description(path):
    """The description line of one SKILL.md frontmatter."""
    lines = path.read_text().splitlines()
    assert lines[0] == "---", "%s has no frontmatter" % path
    for line in lines[1:lines.index("---", 1)]:
        key, _, value = line.partition(":")
        if key.strip() == "description":
            return value.strip()
    raise AssertionError("%s has no description" % path)


def first_sentence(text):
    """The text up to the first full stop or semicolon that ends a sentence."""
    found = SENTENCE_END.search(text)
    return text[:found.start()] if found else text


def skills():
    return sorted(SKILLS.glob("*/SKILL.md"))


class FirstSentence(unittest.TestCase):
    def test_there_are_skills(self):
        self.assertTrue(skills(), "no SKILL.md under %s" % SKILLS)

    def test_no_first_sentence_names_a_path_code_or_version(self):
        for path in skills():
            sentence = first_sentence(description(path))
            for what, pattern in FORBIDDEN:
                with self.subTest(skill=path.parent.name, holds=what):
                    self.assertIsNone(pattern.search(sentence), "%s: %r holds %s" % (
                        path.parent.name, sentence, what))

    def test_no_description_names_a_code_version_or_the_old_name(self):
        for path in skills():
            said = description(path)
            for what, pattern in ANYWHERE:
                with self.subTest(skill=path.parent.name, holds=what):
                    self.assertIsNone(pattern.search(said), "%s: %r holds %s" % (path.parent.name, said, what))

    def test_each_first_sentence_names_the_person(self):
        for path in skills():
            with self.subTest(skill=path.parent.name):
                self.assertRegex(first_sentence(description(path)), THE_PERSON)

    def test_a_first_sentence_is_cut_at_its_end(self):
        self.assertEqual(first_sentence("Use when you ask. Also `x`."), "Use when you ask")
        self.assertEqual(first_sentence("Use when a.b is; also <x>"), "Use when a.b is")


if __name__ == "__main__":
    unittest.main()
