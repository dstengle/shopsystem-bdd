"""The front end (decision 0231) for the tests that need Node: `run(web, script, *args)` is what an npm script of web/
prints, the locked packages installed first, by one test process at a time, when they are missing or older than the
lock file; it fails naming Node where there is none. `served(root)` is the address of the pages' server of a shop, and
`drawn(address)` what the built app that address answers shows once it has asked for its data (web/scripts/drawn.mjs)."""
import contextlib
import fcntl
import hashlib
import json
import shutil
import subprocess
import tempfile
import threading
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest
import spec_page_server
from plumbing import plugin_home

WEB = plugin_home.PLACE / "web"


def _npm(web, *args):
    done = subprocess.run(["npm", *args], cwd=web, capture_output=True, text=True)
    if done.returncode:
        pytest.fail("`npm %s` failed in %s:\n%s%s" % (" ".join(args), web, done.stdout, done.stderr), pytrace=False)
    return done.stdout


def _installed(web):
    """Whether the packages were installed, npm's own list of them written last, since the lock file changed."""
    listed = web / "node_modules" / ".package-lock.json"
    return listed.is_file() and listed.stat().st_mtime >= (web / "package-lock.json").stat().st_mtime


def run(web, script, *args):
    if not (shutil.which("node") and shutil.which("npm")):
        pytest.fail("Node is not installed: the front end's check needs Node 26 with its npm on PATH", pytrace=False)
    name = "shop-web-%s.lock" % hashlib.sha256(str(web).encode()).hexdigest()[:16]
    with open(Path(tempfile.gettempdir()) / name, "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not _installed(web):
            _npm(web, "ci", "--ignore-scripts")
    return _npm(web, "run", "--silent", script, "--", *args)


@contextlib.contextmanager
def served(root):
    with ThreadingHTTPServer((spec_page_server.HOST, 0), spec_page_server.handler(root)) as serving:
        threading.Thread(target=serving.serve_forever, daemon=True).start()
        try:
            yield "http://%s:%d" % (spec_page_server.HOST, serving.server_port)
        finally:
            serving.shutdown()


def drawn(address):
    return json.loads(run(WEB, "drawn", address))
