"""The pages of the shop served to a browser of this machine (capability pages, i1536), for `shop work open`
(spec_page_cli): a server of the standard library on 127.0.0.1 alone, at a port that is free. Each page is made from
the files when it is asked for (spec_page_html), so it is as they stand then, what did not change held in memory from
one page to the next, and a link is the address of the other
artifact's page here; the address `/` is the front page's (spec_page_front, i1555). The server answers a read (GET, HEAD) and nothing else, and only one that asks this machine by
name, so that no site the browser has open reads the shop through it."""
import html
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlsplit

import spec_page_front
import spec_page_html
from plumbing.shop_refused import Refused

HOST = "127.0.0.1"


def handler(root):
    names = spec_page_html.reading(root)

    class Pages(BaseHTTPRequestHandler):
        def do_GET(self):
            host = self.headers.get("Host", "").rsplit(":", 1)[0]
            if host not in (HOST, "localhost"):
                return self.answer(403, spec_page_html.shell("Not answered", "<p>Asked of another host.</p>"))
            try:
                name = unquote(urlsplit(self.path).path)[1:]
                page = spec_page_html.opened(root, name, names) if name else spec_page_front.opened(root, names)
                return self.answer(200, page.html)
            except Refused as why:
                return self.answer(404, spec_page_html.shell("No page", "<p>%s</p>" % html.escape(str(why))))

        do_HEAD = do_GET

        def answer(self, status, text):
            data = text.encode("utf-8")
            self.send_response(status)
            for key, value in (("Content-Type", "text/html; charset=utf-8"), ("Content-Length", str(len(data))),
                               ("Cache-Control", "no-store"), ("X-Content-Type-Options", "nosniff"),
                               ("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'")):
                self.send_header(key, value)
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(data)

        def log_message(self, *args):
            """Nothing said of each read."""

    return Pages


def serve(root, name):
    """The address of the page of the artifact `name`, or with "" of the front page, printed, then the pages of `root` served until interrupted."""
    with ThreadingHTTPServer((HOST, 0), handler(root)) as serving:
        print("http://%s:%d%s" % (HOST, serving.server_port, spec_page_html.address(name)))
        print("Open it in a browser; interrupt (Ctrl-C) to stop.", flush=True)
        try:
            serving.serve_forever()
        except KeyboardInterrupt:
            pass
