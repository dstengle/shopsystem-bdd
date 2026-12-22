"""The lists of links an item's header holds (i1858), read (`links`) and written (`line`) for backlog_items: the items
it derives from, the requests it was taken in from, its quotes, its design-decisions and its reports, each list of ids
of one form. What refers to the item from elsewhere is never in the header (backlog_links works it out)."""
import re

from plumbing.shop_files import Refused

ITEM = r"[ib][1-9]\d*"     # an item's id: of the item id form, i<n>, or of the earlier one, b<n> (b1097)
ISSUE = r"https://github\.com/[\w.-]+/[\w.-]+/issues/[1-9]\d*"     # a report's issue (decision 0175)
# the forms of an item's origin beside those two, the one thing it came from (backlog_origin, i1878)
QUOTE, REQUEST, BATCH = r"quote-[1-9]\d*", r"q[1-9]\d*", r"batch-[1-9]\d*"
FINDING, OBSERVATION, PRODUCT = BATCH + r"/f[1-9]\d*", r"observation/[\w./-]+", r"(?:job|slice)/[\w./-]+"
ORIGIN = "|".join((QUOTE, REQUEST, BATCH, FINDING, OBSERVATION, PRODUCT, ITEM, ISSUE))
# {the item's field: (its key in the header, the form of an id, what a refusal says it is not)}
LINKS = {"origins": ("derives_from", ITEM, "i<n> or b<n>"), "requests": ("request", r"q[1-9]\d*", "q<n>"),
         "quotes": ("quotes", r"quote-[1-9]\d*", "a list of quote-<n>"),
         "decisions": ("decisions", r"design-decision/[\w.-]+", "a list of design-decision/<short name>"),
         "reports": ("reports", ISSUE, "a list of issue URLs")}
BARE = ("origins", "requests")     # one id alone is written with no list


def links(data, rel):
    """{field: its ids} of LINKS in the header `data`; a value of another form refused, naming its key."""
    out = {}
    for name, (key, form, said) in LINKS.items():
        value = data.get(key)
        if name in BARE and not isinstance(value, list):
            found = [] if value is None else [value]
        else:
            found = value if key in data else []
        if not isinstance(found, list) or not all(isinstance(v, str) and re.fullmatch(form, v) for v in found):
            raise Refused("%s: %s %r is not %s" % (rel, key, value, said))
        out[name] = tuple(found)
    return out


def origin(data, rel):
    """The id under `origin:` in the header `data`, or None; a value of no origin's form refused."""
    value = data.get("origin")
    if value is not None and not (isinstance(value, str) and re.fullmatch(ORIGIN, value)):
        raise Refused("%s: origin %r is not the id of what an item comes from" % (rel, value))
    return value


def line(item, name):
    """The header's line of one field of LINKS, as a list of one line; none when the item has no such link."""
    held = getattr(item, name)
    text = held[0] if len(held) == 1 and name in BARE else "[%s]" % ", ".join(held)
    return ["%s: %s" % (LINKS[name][0], text)] if held else []
