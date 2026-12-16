"""The mail client's panes (scripts/mail_client_panes.py): the highlight in the folders and in the conversations list
is the folder and the conversation open, the conversation shown is always one the list holds, ctrl+n asks for a new
conversation's subject outside the conversation pane and blanks it until Escape goes back, each pane has a title and
the focused one a marked border, the footer names the keys the focused pane takes, and filing offers the folders that
hold a conversation to complete a folder's name."""
import asyncio

import pytest


@pytest.fixture
def client(request, monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(request.config.rootpath / "scripts"))
    import conversation_store
    import mail_client
    for subject in ("one", "two", "three"):
        conversation_store.start(tmp_path, subject)
    conversation_store.file(tmp_path, "2", "Work")
    conversation_store.make(tmp_path, "Empty")
    return lambda: mail_client.MailClient(tmp_path)


def seen(client, *steps, probe=lambda app: None):
    """Start the mail client and, for each step, press its keys (a string, typed key by key, or a tuple of key names)
    and keep what is shown after them: the conversation shown, its subject, the subjects listed, the one highlighted,
    the folder opened, the widget focused, whether a new conversation's subject is asked for and what `probe` reads."""
    kept = []

    async def go():
        app = client()
        async with app.run_test() as pilot:
            await pilot.pause()
            for keys in steps:
                await pilot.press(*(keys if isinstance(keys, tuple) else ["space" if c == " " else c for c in keys]))
                await pilot.pause()
                listing = app.query_one("#conversations")
                kept.append({"shown": app.shown, "subject": str(app.query_one("#shown-subject").visual).strip(),
                             "listed": [str(w.visual).strip() for w in app.query(".subject-line")],
                             "highlighted": listing.index, "folder": app.folder,
                             "focused": getattr(app.focused, "id", None), "new": app.query_one("#subject").display,
                             "messages": len(app.query(".message")), "in reading": bool(app.query("#reading #subject")),
                             "probe": probe(app)})
    asyncio.run(go())
    return kept


def test_moving_the_highlight_in_the_list_opens_the_conversation(client):
    first, second = seen(client, ("down",), ("down",))
    assert (first["shown"], first["subject"], first["highlighted"]) == ("1", "one", 0)
    assert (second["shown"], second["subject"], second["highlighted"]) == ("3", "three", 1)


def test_moving_the_highlight_in_the_folders_opens_the_folder(client):
    folders, work = seen(client, ("left",), ("down",))
    assert (work["folder"], work["listed"], work["focused"]) == ("Work", ["two"], "folders")


def test_nothing_is_shown_or_highlighted_until_a_conversation_is_opened(client):
    started, = seen(client, ("ctrl+l",))
    assert (started["shown"], started["subject"], started["highlighted"]) == (None, "", None)


def test_opening_a_folder_leaves_no_conversation_of_another_shown(client):
    *_, work = seen(client, ("down",), ("left",), ("down",))
    assert (work["shown"], work["subject"], work["highlighted"], work["listed"]) == (None, "", None, ["two"])


def test_filing_the_conversation_shown_away_from_the_list_shows_none(client):
    *_, filed = seen(client, ("down",), ("ctrl+f",), "Work", ("enter",))
    assert filed["listed"] == ["three"]
    assert (filed["shown"], filed["subject"], filed["highlighted"]) == (None, "", None)


def test_ctrl_n_asks_for_the_subject_outside_the_conversation_pane_and_blanks_it(client):
    *_, new = seen(client, ("down",), ("ctrl+n",))
    assert (new["new"], new["focused"], new["shown"], new["subject"], new["messages"]) == (True, "subject", None, "", 0)
    assert new["highlighted"] is None and not new["in reading"]


def test_escape_goes_back_to_the_conversation_shown_before(client):
    *_, back = seen(client, ("down",), ("ctrl+n",), "half", ("escape",))
    assert (back["new"], back["shown"], back["subject"], back["highlighted"]) == (False, "1", "one", 0)
    assert back["focused"] == "conversations"


def test_a_conversation_started_shows_no_subject_asked_for(client):
    *_, started = seen(client, ("ctrl+n",), "four", ("enter",))
    assert (started["new"], started["subject"], started["focused"]) == (False, "four", "message")
    assert started["listed"][started["highlighted"]] == "four"


def test_each_pane_has_a_title_and_the_focused_one_a_marked_border(client):
    panes = ("#folders", "#conversations", "#reading")

    def probe(app):
        return ({name: app.query_one(name).border_title for name in panes},
                {name: app.query_one(name).styles.border_top[0] for name in panes})
    for keys, focused in ((("ctrl+l",), "#conversations"), (("left",), "#folders"), (("ctrl+r",), "#reading")):
        titles, borders = seen(client, keys, probe=probe)[0]["probe"]
        assert titles == {"#folders": "Folders", "#conversations": "Conversations in Inbox",
                          "#reading": "Conversation"}
        assert borders.pop(focused) == "double" and set(borders.values()) == {"round"}


def test_the_footer_names_the_keys_the_focused_pane_takes(client):
    def probe(app):
        return {key: b.binding.description for key, b in app.active_bindings.items() if b.binding.show}
    for keys, takes in ((("ctrl+l",), {"enter": "Open"}), (("ctrl+r",), {"enter": "Send"}),
                        (("ctrl+f",), {"enter": "File", "escape": "Back"}),
                        (("ctrl+n",), {"enter": "Start the conversation", "escape": "Back"})):
        keys_shown = seen(client, keys, probe=probe)[0]["probe"]
        assert takes.items() <= keys_shown.items(), keys_shown
        assert keys_shown["ctrl+n"] == "New conversation"


def test_filing_offers_the_folders_that_hold_a_conversation(client):
    *_, filing = seen(client, ("down",), ("ctrl+f",), "w", ("right",),
                      probe=lambda app: (list(app.offered), app.query_one("#folder").value))
    assert filing["probe"] == (["Work"], "Work")
