"""The HTML around what a page shows (capability pages, i1536): `address(name)`, the path of an artifact's page,
`anchor(name, shown)`, a link to it, `whole(markup)`, the HTML of a table's cell with each id and status in it kept on one
line (i1579), `around(name, markup)`, one around HTML, `searching(phrase)`, the path of the page of a search, and `shell(title, body)`, a
whole HTML page with its style, the shop's name (`titled`) as a link for the front page (i1574) and its search box
(i1558), a form that needs no script."""
import html
import re
from urllib.parse import quote, urlencode

import spec_page_capability
import spec_page_code
from plumbing import shop_files
from spec_pages import heading

SEARCH = "search"       # the name of the search phrase in the query of a search's address
HOME = {"for": "front page"}        # the link for the front page every page has, as `--json` gives it
UNNAMED = "This shop"       # in place of the name of a shop that has none
WHOLE = 32      # the most characters of an id or a status that is kept on one line
KEPT = '<span class="whole">%s</span>'
SOLE = re.compile(r"\w[\w-]{1,%d}" % (WHOLE - 1))
PIECE = re.compile(r"(?P<link><a [^>]*>[^<]{1,%d}</a>)|(?P<tag><[^>]*>)|[^\s<>]+" % WHOLE)
STYLE = """body{max-width:52rem;margin:2rem auto;padding:0 1rem;font:1rem/1.6 system-ui,sans-serif;color:#222;
overflow-wrap:break-word}
header{border-bottom:1px solid #ccc;margin-bottom:1.5rem}h1{font-size:1.5rem;line-height:1.3}
.kind{color:#666}.status{background:#e8eef7;border-radius:1rem;padding:.1rem .7rem}.whole,.status{white-space:nowrap}
table{border-collapse:collapse;margin:1rem 0;display:block;overflow-x:auto}
td,th{border:1px solid #ddd;padding:.25rem .6rem;text-align:left;
vertical-align:top;overflow-wrap:anywhere}.fields{font-size:.85rem;color:#555}.fields th{white-space:nowrap}
pre{background:#f6f6f6;padding:.8rem;white-space:pre-wrap;overflow-wrap:anywhere}code{background:#f6f6f6}
blockquote{border-left:4px solid #bbb;margin-left:0;padding-left:1rem}a{color:#0b57d0}
.top{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem 1rem;margin-bottom:1.5rem}.home{font-weight:bold}
.search{display:flex;gap:.5rem;flex:1 1 16rem}.search input{flex:1;min-width:0;font:inherit}.search button{font:inherit}
.back,.files{border-top:1px solid #ccc;margin-top:2rem}""" + spec_page_code.STYLE + spec_page_capability.STYLE
SHELL = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
         '<meta name="viewport" content="width=device-width"><title>%s</title><style>%s</style></head>\n'
         "<body>\n%s\n</body></html>\n")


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
    link, a word that holds a digit or a hyphen, and, where `alone`, the one word the cell holds; none over WHOLE
    characters, which a narrow page could not hold."""
    def kept(found):
        said = html.unescape(found.group())
        fits = 1 < len(said) <= WHOLE and re.search(r"\w", said) and re.search(r"[\d-]", said)
        return KEPT % found.group() if found.group("link") or not found.group("tag") and fits else found.group()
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


def shell(title, body, style="", holds="", shop=None):
    """A whole HTML page of `body`, with the `style` of its own it has beside every page's, below what every page has:
    the name of the `shop`, a link for the front page (i1574), and the search box (i1558), which `holds` a search phrase
    or an artifact name on the page that is of one. With no `shop`, as for another host, its name is not said."""
    home = '<a class="home" href="%s">%s</a>' % (address(""), html.escape(titled(shop) if shop else UNNAMED))
    return SHELL % (html.escape(title), STYLE + style, '<nav class="top">%s\n%s</nav>\n%s' % (home, box(holds), body))
