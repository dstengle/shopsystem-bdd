"""The pages of the shop served to a browser of this machine (capability pages, i1536), for `shop work open`
(spec_page_cli): a server of the standard library on 127.0.0.1 alone, at a port that is free. Each page is made from
the files when it is asked for (spec_page_html), so it is as they stand then, what did not change held in memory from
one page to the next, and a link is the address of the other
artifact's page here; the address `/` is the front page's (spec_page_front, i1555), with a search phrase in its query
the page of that search (spec_page_search, i1558), which the search box of every page asks for, with `work` in it the
work page's, whose front end is answered as the plugin holds it built, with its files at addresses of their own and a
policy that lets its script run (spec_page_app, i1844), and at an address of its own the shared stylesheet
(spec_page_style, i1595), which every page Python writes links, and at another the data of the work page as JSON
(spec_page_work_data, i1843), in the form the pages' adapter contract states. The server answers a read (GET, HEAD) and
nothing else, and only one that asks this machine by name, so that no site the browser has open reads the shop through
it."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlsplit

import spec_page_app
import spec_page_front
import spec_page_html
import spec_page_search
import spec_page_style
import spec_page_work_data
from plumbing.shop_refused import Refused
from spec_page_shell import SEARCH, WORK, shell

HOST = "127.0.0.1"
POLICY = "default-src 'none'; style-src 'self'; form-action 'self'"     # no script; the stylesheet and search box here
PAGE = "text/html; charset=utf-8"


def handler(root):
    names = spec_page_html.reading(root)

    class Pages(BaseHTTPRequestHandler):
        def do_GET(self):
            host = self.headers.get("Host", "").rsplit(":", 1)[0]
            if host not in (HOST, "localhost"):
                return self.answer(403, shell("Not answered", "<p>Asked of another host.</p>"))
            asked = urlsplit(self.path)
            if asked.path == spec_page_style.ADDRESS:
                return self.answer(200, spec_page_style.CSS, spec_page_style.TYPE)
            if asked.path == spec_page_work_data.ADDRESS:
                return self.answer(200, json.dumps(spec_page_work_data.gathered(names.shop())), spec_page_work_data.TYPE)
            name, query = unquote(asked.path)[1:], parse_qs(asked.query, keep_blank_values=True)
            app = spec_page_app.asset(asked.path) if name else (
                spec_page_app.page() if WORK in query and SEARCH not in query else None)
            if app:
                return self.answer(200, *app, policy=spec_page_app.POLICY)
            try:
                return self.answer(200, self.page(name, query).html)
            except Refused as why:
                return self.answer(404, spec_page_search.missing(name, why, names.shop()).html)

        do_HEAD = do_GET

        def page(self, name, query):
            if name:
                return spec_page_html.opened(root, name, names)
            if SEARCH in query:
                return spec_page_search.opened(root, query[SEARCH][0], names)
            return spec_page_front.opened(root, names)

        def answer(self, status, content, kind=PAGE, policy=POLICY):
            """Answers `content`, a text or the bytes of a file."""
            data = content.encode("utf-8", "replace") if isinstance(content, str) else content
            self.send_response(status)
            for key, value in (("Content-Type", kind), ("Content-Length", str(len(data))),
                               ("Cache-Control", "no-store"), ("X-Content-Type-Options", "nosniff"),
                               ("Content-Security-Policy", policy)):
                self.send_header(key, value)
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(data)

        def log_message(self, *_args):
            """Nothing said of each read."""

    return Pages


def serve(root, address):
    """The address `address` of a page printed, then the pages of `root` served until interrupted."""
    with ThreadingHTTPServer((HOST, 0), handler(root)) as serving:
        print("http://%s:%d%s" % (HOST, serving.server_port, address))
        print("Open it in a browser; interrupt (Ctrl-C) to stop.", flush=True)
        try:
            serving.serve_forever()
        except KeyboardInterrupt:
            pass
