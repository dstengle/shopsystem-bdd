"""The HTML around what a page shows (capability pages, i1536): `address(name)`, the path of an artifact's page,
`anchor(name, shown)`, a link to it, `around(name, markup)`, one around HTML, `searching(phrase)`, the path of the page of a search, and `shell(title, body)`, a
whole HTML page with its style and its search box (i1558), a form that needs no script."""
import html
from urllib.parse import quote, urlencode

import spec_page_capability
import spec_page_code

SEARCH = "search"       # the name of the search phrase in the query of a search's address
STYLE = """body{max-width:52rem;margin:2rem auto;padding:0 1rem;font:1rem/1.6 system-ui,sans-serif;color:#222;
overflow-wrap:break-word}
header{border-bottom:1px solid #ccc;margin-bottom:1.5rem}h1{font-size:1.5rem;line-height:1.3}
.kind{color:#666}.status{background:#e8eef7;border-radius:1rem;padding:.1rem .7rem}
table{border-collapse:collapse;margin:1rem 0}td,th{border:1px solid #ddd;padding:.25rem .6rem;text-align:left;
vertical-align:top;overflow-wrap:anywhere}.fields{font-size:.85rem;color:#555}.fields th{white-space:nowrap}
pre{background:#f6f6f6;padding:.8rem;white-space:pre-wrap;overflow-wrap:anywhere}code{background:#f6f6f6}
blockquote{border-left:4px solid #bbb;margin-left:0;padding-left:1rem}a{color:#0b57d0}
.search{display:flex;gap:.5rem;margin-bottom:1.5rem}.search input{flex:1;min-width:0;font:inherit}.search button{font:inherit}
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


def shell(title, body, style="", holds=""):
    """A whole HTML page of `body`, with the `style` of its own it has beside every page's, below the search box every
    page has (i1558), which `holds` a search phrase or an artifact name on the page that is of one."""
    return SHELL % (html.escape(title), STYLE + style, box(holds) + "\n" + body)
