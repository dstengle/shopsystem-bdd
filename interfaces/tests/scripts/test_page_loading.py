"""chromium_drawings.opened, by the adapter that opens a page with it: a page that answers and does not finish loading told
apart from an address that does not answer."""
import contextlib
import socket
import threading

import chromium_drawings
import pytest
from axe_checker import AxeChecker
from drawings import NotLoaded, NotReachable

HEAD = b"HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\nConnection: close\r\n"
PAGE = b'<!doctype html><html lang="en"><title>Notes</title><main><h1>Notes</h1><img src="/endless" alt="a note"></main>'
WHOLE = HEAD + b"Content-Length: %d\r\n\r\n" % len(PAGE) + PAGE


@pytest.fixture(autouse=True)
def short(monkeypatch):
    monkeypatch.setattr(chromium_drawings, "WITHIN", 3000)


@contextlib.contextmanager
def answering(answers):
    """The address of a server that says `answers[path]` and closes; of a path it has none for it never says anything."""
    held = []

    def answer(taken):
        path = taken.recv(65536).decode().split(" ")[1:2]
        if path and path[0] in answers:
            text, ends = answers[path[0]]
            taken.sendall(text)
            if ends:
                taken.close()

    def serve():
        with contextlib.suppress(OSError):      # the listener is closed
            while True:
                taken, _ = listener.accept()
                held.append(taken)
                threading.Thread(target=answer, args=(taken,), daemon=True).start()

    with socket.create_server(("127.0.0.1", 0)) as listener:
        threading.Thread(target=serve, daemon=True).start()
        try:
            yield "http://127.0.0.1:%d" % listener.getsockname()[1]
        finally:
            listener.shutdown(socket.SHUT_RDWR)
            for taken in held:
                taken.close()


@pytest.fixture
def opening():
    return lambda address: AxeChecker().findings(address, ("image-alt",))


BUSY = b'<!doctype html><html lang="en"><title>Notes</title><main aria-busy="true">Waiting</main>'
ASKING = BUSY + b'<script>fetch("/silent")</script>'


@pytest.mark.parametrize("page", [BUSY, ASKING])
def test_a_page_that_never_draws_its_data_is_not_loaded(opening, page):
    with answering({"/": (HEAD + b"\r\n" + page, True)}) as address:
        with pytest.raises(NotLoaded, match="Timeout 3000ms exceeded"):
            opening(address + "/")


def test_a_page_with_an_image_that_never_ends_is_not_loaded(opening):
    with answering({"/": (WHOLE, True)}) as address, pytest.raises(NotLoaded, match="Timeout 3000ms exceeded"):
        opening(address + "/")


def test_a_page_whose_own_text_never_ends_is_not_loaded(opening):
    with answering({"/": (HEAD + b"\r\n" + PAGE, False)}) as address, pytest.raises(NotLoaded):
        opening(address + "/")


def test_an_address_that_takes_the_connection_and_says_nothing_is_not_reachable(opening):
    with answering({}) as address, pytest.raises(NotReachable, match="Timeout 3000ms exceeded"):
        opening(address + "/")


def test_an_address_that_leads_to_one_that_says_nothing_is_not_reachable(opening):
    moved = b"HTTP/1.1 302 Found\r\nLocation: /silent\r\nContent-Length: 0\r\nConnection: close\r\n\r\n"
    with answering({"/": (moved, True)}) as address, pytest.raises(NotReachable):
        opening(address + "/")
