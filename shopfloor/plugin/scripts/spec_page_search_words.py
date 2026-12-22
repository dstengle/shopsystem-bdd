"""Which words of a text a word of a search phrase matches (capability pages, i1571): `words_of(phrase)` gives the words
of a phrase, `forms(word)` what a text may hold for one of them, `holding(words)` whether a text holds them all and
`around(words, beside)` the words of a text around the first of them in it (i1867).

A word matches whole, in capitals or not: `graph` matches neither `paragraph` nor `graphic`. A word of letters alone,
four or more, matches its other forms too, those English makes with -s, -ed and -ing: `remove`, `removes`, `removed` and
`removing` each match all four, `note` and `notes` each other, `entry` and `entries`, `stop` and `stopped`. Its forms are
those of each word it may itself be a form of, by its spelling alone; a guess that is no word (`remov`) finds nothing, and
one that would be another word is not made (`noted` is not of `not`, whose own form would double its t). A word of OWN, one
English spells as a form of another it has nothing to do with, is neither a form of that word nor one of its forms:
`news` and `new`, `evening` and `even`, `being` and `bee` do not match each other, while `evening` and `evenings` do. Any
other word, an artifact name with a number or a mark in it, a number, a word of three letters or fewer, matches only as it
is written."""
import os.path
import re

LEAST = 4       # the letters of a word that has other forms
BASE = 3        # the letters of a word another may be a form of
HISSED = re.compile(r"(?:[sxzo]|[cs]h)$")       # a word that takes -es
SHUT = re.compile(r"[^aeiouy]*[aeiouy][^aeiouwxy]")     # a word of one short vowel and a last consonant: its -ed doubles it
DOUBLING = re.compile(r"(?:^|[^aeiou])[aeiouy][^aeiouwxy]$")
# words of their own spelled as a form of another: news of new, evening of even, being of bee, need of nee
OWN = frozenset({"news", "being", "evening", "morning", "ceiling", "during", "need", "seed", "feed", "speed"})


def words_of(phrase):
    """The words of a search phrase, each once, without the punctuation around it: an artifact name is one word."""
    stripped = (re.sub(r"^\W+|\W+$", "", word) for word in phrase.casefold().split())
    return list(dict.fromkeys(filter(None, stripped)))


def bases(word):
    """The words `word` may be a form of, itself the first: itself alone for a word of OWN."""
    out = [word]
    if word in OWN:
        return out
    if word.endswith("s") and not word.endswith(("ss", "us", "is")):
        out.append(word[:-1])
        if word.endswith("ies"):
            out.append(word[:-3] + "y")
        elif word.endswith("es") and HISSED.search(word[:-2]):
            out.append(word[:-2])
    for ending in ("ed", "ing"):
        stem = word.removesuffix(ending)
        if stem == word or not re.search("[aeiouy]", stem):      # no word: the str of string
            continue
        out.append(stem + "e")
        if not SHUT.fullmatch(stem):
            out.append(stem)
        if stem[-1] == stem[-2:-1]:
            out.append(stem[:-1])
        if ending == "ed" and stem.endswith("i"):
            out.append(stem[:-1] + "y")
    return [word, *(base for base in out[1:] if len(base) >= BASE)]


def made(base):
    """The forms of the word `base`, itself the first, none of them another word of OWN."""
    stem = base.removesuffix("e")
    out = [base, base + "s", stem + "ed", stem + "ing", base + "ing"]
    if HISSED.search(base):
        out.append(base + "es")
    if re.search("[^aeiou]y$", base):
        out += [base[:-1] + "ies", base[:-1] + "ied"]
    if DOUBLING.search(base):
        out += [base + base[-1] + "ed", base + base[-1] + "ing"]
    return [base, *(form for form in out[1:] if form not in OWN)]


def forms(word):
    """What a text may hold for `word`, itself the first: its other forms when it is of letters alone, LEAST or more."""
    if not word.isalpha() or len(word) < LEAST:
        return [word]
    return list(dict.fromkeys(form for base in bases(word) for form in made(base)))


def sought(words):
    """[(what each of its forms begins with, the pattern of its forms)] of each of `words`, for a text in small letters."""
    out = []
    for word in words:
        ways = forms(word)
        out.append((os.path.commonprefix(ways),      # looked for first, for speed: most texts do not hold it
                    re.compile(r"(?<!\w)(?:%s)(?!\w)" % "|".join(map(re.escape, ways)))))
    return out


def holding(words):
    """Whether a text holds each of `words`, in one of its forms, as a function of the text."""
    looked_for = sought(words)

    def holds(text):
        text = text.casefold()
        return all(begins in text and form.search(text) for begins, form in looked_for)
    return holds


def around(words, beside):
    """The words of a text around the first place where one of `words` stands in it, in one of its forms, up to `beside`
    of them on either side, or "" where none stands, as a function of the text."""
    looked_for = sought(words)

    def passage(text):
        said = text.split()
        flat = " ".join(said).casefold()
        places = [found.start() for begins, form in looked_for if begins in flat for found in [form.search(flat)] if found]
        if not places:
            return ""
        at = flat.count(" ", 0, min(places))      # which word it is: a word of a phrase holds no space
        first, last = max(at - beside, 0), at + beside + 1
        return "%s%s%s" % ("…" if first else "", " ".join(said[first:last]), "…" if said[last:] else "")
    return passage
