"""The HTML around what a page shows (capability pages, i1536): `address(name)`, the path of an artifact's page,
`anchor(name, shown)`, a link to it, `whole(markup)`, the HTML of a table's cell with each id and status in it kept on one
line (i1579), `around(name, markup)`, one around HTML, `searching(phrase)`, the path of the page of a search, and `shell(title, body)`, a
whole HTML page in the shop's one look (spec_page_style, i1595): the link of the shared stylesheet, the left menu, the
shop's name (`titled`) as a link for the front page (i1574) over the menu's entries (`MENU`), its `Work` a link for the
work page (`WORKS`, i1728), and the search box (i1558),
a form that needs no script, at the top of the page."""
import html
import re
from urllib.parse import quote, urlencode

import spec_page_style
from plumbing import shop_files
from spec_pages import heading

SEARCH = "search"       # the name of the search phrase in the query of a search's address
HOME = {"for": "front page"}        # the link for the front page every page has, as `--json` gives it
WORK = "work"       # the query of the work page's address
WORK_ADDRESS = "/?" + WORK
WORKS = {"for": "work page"}        # the link for the work page every page has, its menu's `Work` (i1728)
UNNAMED = "This shop"       # in place of the name of a shop that has none
KEPT = '<span class="whole">%s</span>'
SOLE = re.compile(r"\w[\w-]+")
PIECE = re.compile(r"(?P<link><a [^>]*>[^<]+</a>)|(?P<tag><[^>]*>)|[^\s<>]+")
ICON = ('<svg aria-hidden="true" width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" '
        'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg>')
MENU = (        # each entry of the menu: what it reads, the address it leads to, the drawing of its icon
    ("Work", WORK_ADDRESS, ('<rect x="2" y="3" width="4" height="12" rx="1"/><rect x="7.5" y="3" width="4" height="8" '
                             'rx="1"/><rect x="13" y="3" width="3" height="5" rx="1"/>')),
    ("Product", "/", '<circle cx="9" cy="9" r="6.5"/><circle cx="9" cy="9" r="2"/>'),
    ("Requirements", "/#what-it-does", '<path d="M3 4h12M3 9h12M3 14h7"/>'),
    ("Goals", "/#started-epics", '<path d="M4 16V3M4 3h10l-2.5 3.5L14 10H4"/>'),
    ("Decisions", "/?%s=decision" % SEARCH, '<path d="M9 2v5M9 7 4 12v4M9 7l5 5v4"/>'))
SHELL = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
         '<meta name="viewport" content="width=device-width"><title>%s</title>'
         '<link rel="stylesheet" href="' + spec_page_style.ADDRESS + '"></head>\n'
         '<body>\n<div class="app">\n%s\n<div class="page">\n<div class="top">%s</div>\n<div class="sheet">\n%s\n</div>\n'
         "</div>\n</div>\n</body></html>\n")


def address(name):
    """The path of the page of the artifact `name`."""
    return "/" + quote(name, safe="/")


def around(name, markup):
    """The HTML link to the page of the artifact `name` around the HTML `markup`, which holds no link."""
    return '<a href="%s">%s</a>' % (html.escape(address(name)), markup)


def anchor(name, shown):
    """The HTML link to the page of the artifact `name`, read as `shown`."""
    return around(name, html.escape(shown))


def whole(markup, alone=True):
    """The HTML `markup` of a table's cell, what reads as an id or a status in it never broken over two lines (i1579): a
    link, a word that holds a digit, a hyphen or a slash, and, where `alone`, the one word the cell holds; each at any
    length, for a table wider than the page scrolls in its own box."""
    def kept(found):
        said = html.unescape(found.group())
        reads = len(said) > 1 and re.search(r"\w", said) and re.search(r"[\d/-]", said)
        return KEPT % found.group() if found.group("link") or not found.group("tag") and reads else found.group()
    return KEPT % markup if alone and SOLE.fullmatch(markup) else PIECE.sub(kept, markup)


def searching(phrase):
    """The path of the page of a search for `phrase`."""
    return "/?" + urlencode({SEARCH: phrase})


def box_of(holds=None):
    """The search box of a page as `--json` gives it: the search phrase or the artifact name it holds, or None."""
    return {"holds": holds}


def box(holds):
    """The HTML of the search box, written with the search phrase or the artifact name it holds."""
    return ('<form class="search" role="search" action="/" method="get"><input type="search" name="%s" value="%s" '
            'aria-label="Search the shop" placeholder="Words, or a name such as i12"><button>Search</button></form>' % (
                SEARCH, html.escape(holds)))


def titled(shop):
    """What the shop calls itself: the title of its index file."""
    try:
        return heading(shop_files.read(shop.layout.index, shop.layout.folder)) or UNNAMED
    except (shop_files.Refused, FileNotFoundError):
        return UNNAMED


def menu(shop):
    """The HTML of the left menu: the name of the `shop`, a link for the front page (i1574), over the menu's entries."""
    home = '<a class="home" href="%s">%s</a>' % (address(""), html.escape(titled(shop) if shop else UNNAMED))
    entries = ['<a class="m" href="%s">%s%s</a>' % (html.escape(to), ICON % drawn, shown) for shown, to, drawn in MENU]
    return '<nav class="menu" aria-label="Shop">%s\n%s</nav>' % (home, "\n".join(entries))


def shell(title, body, holds="", shop=None):
    """A whole HTML page of `body` in the shop's one look, beside what every page has: the menu, with the name of the
    `shop`, and the search box (i1558), which `holds` a search phrase or an artifact name on the page that is of one.
    With no `shop`, as for another host, its name is not said."""
    return SHELL % (html.escape(title), menu(shop), box(holds), body)
