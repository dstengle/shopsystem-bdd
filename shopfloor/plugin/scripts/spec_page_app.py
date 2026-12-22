"""The front end of the work page (capability pages r102, i1844, decision 0231) and of the page of each kind of artifact in
`KINDS` (r130, i1846), as the pages' server answers it: the app the plugin holds already built (plugin_home's `WEB`, written by `npm run build` in web/), so that a user of the plugin
needs no Node. `page()` is its HTML and `asset(path)` a file that HTML names, each with its Content-Type, given as kept;
an address of no such file is None. `POLICY` lets a browser run the app's own script, ask this server for the data and
nothing else: MUI writes its rules into style elements it adds empty, which the hash of the empty text allows, and no
style written in a page is let."""
import spec_record_files
from plumbing import plugin_home

# the kinds of artifact whose page the front end draws; that of another kind is Python's (spec_page_html)
KINDS = ("item", "batch", "review", "epic", "quote", "directive", "handoff", "design-decision", *spec_record_files.KINDS)
ASSETS = "/assets/"
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8"}
EMPTY = "'sha256-47DEQpj8HBSa+/TImW+5JCeuQeRkm5NMpJWZG3hSuFU='"      # of a style element with no text
POLICY = ("default-src 'none'; script-src 'self'; connect-src 'self'; img-src 'self'; style-src 'self' %s; "
          "form-action 'self'" % EMPTY)


def _given(path):
    return path.read_bytes(), TYPES.get(path.suffix, "application/octet-stream")


def page():
    """(the bytes, the Content-Type) of the front end's HTML."""
    return _given(plugin_home.WEB / "index.html")


def asset(address):
    """(the bytes, the Content-Type) of the front end's file at `address`, or None: only a file the folder lists is."""
    return next((_given(path) for path in (plugin_home.WEB / "assets").iterdir() if ASSETS + path.name == address), None)
