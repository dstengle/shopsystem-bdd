"""The HTML around what a page shows (capability pages, i1536): `address(name)`, the path of an artifact's page,
`anchor(name, shown)`, a link to it, and `shell(title, body)`, a whole HTML page with its style."""
import html
from urllib.parse import quote

import spec_page_capability
import spec_page_code

STYLE = """body{max-width:52rem;margin:2rem auto;padding:0 1rem;font:1rem/1.6 system-ui,sans-serif;color:#222;
overflow-wrap:break-word}
header{border-bottom:1px solid #ccc;margin-bottom:1.5rem}h1{font-size:1.5rem;line-height:1.3}
.kind{color:#666}.status{background:#e8eef7;border-radius:1rem;padding:.1rem .7rem}
table{border-collapse:collapse;margin:1rem 0}td,th{border:1px solid #ddd;padding:.25rem .6rem;text-align:left;
vertical-align:top;overflow-wrap:anywhere}.fields{font-size:.85rem;color:#555}.fields th{white-space:nowrap}
pre{background:#f6f6f6;padding:.8rem;white-space:pre-wrap;overflow-wrap:anywhere}code{background:#f6f6f6}
blockquote{border-left:4px solid #bbb;margin-left:0;padding-left:1rem}a{color:#0b57d0}
.back,.files{border-top:1px solid #ccc;margin-top:2rem}""" + spec_page_code.STYLE + spec_page_capability.STYLE
SHELL = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
         '<meta name="viewport" content="width=device-width"><title>%s</title><style>%s</style></head>\n'
         "<body>\n%s\n</body></html>\n")


def address(name):
    """The path of the page of the artifact `name`."""
    return "/" + quote(name, safe="/")


def anchor(name, shown):
    """The HTML link to the page of the artifact `name`, read as `shown`."""
    return '<a href="%s">%s</a>' % (html.escape(address(name)), html.escape(shown))


def shell(title, body, style=""):
    """A whole HTML page of `body`, with the `style` of its own it has beside every page's."""
    return SHELL % (html.escape(title), STYLE + style, body)
