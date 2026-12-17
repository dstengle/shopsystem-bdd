"""The mail client's presentation (scripts/mail_client.py): it starts in Textual's ansi-light theme, and the arrow keys
move focus between its panes, the conversations list and the conversation, and up and down between the conversation's
parts; an input keeps its arrows for its cursor while it moves in its text. A message spans lines: by default Enter
sends and Shift+Enter or Alt+Enter starts a new line, with sending on Enter turned off Enter starts a new line and
Ctrl+Enter sends, the footer naming the keys of the mode in force; the subject and the folder stay one line."""
import asyncio

import pytest


@pytest.fixture
def client(request, monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(request.config.rootpath / "scripts"))
    import mail_client
    return lambda: mail_client.MailClient(tmp_path)


def run(client, *keys):
    """Start the mail client, press each key with the pilot and return the id of the widget focused after each, with
    the app and its message input as the keys left it, its value and its cursor."""
    seen = []

    async def go():
        app = client()
        async with app.run_test() as pilot:
            await pilot.pause()
            for key in keys:
                await pilot.press(key)
                await pilot.pause()
                seen.append(app.focused.id if app.focused is not None else None)
            message = app.query_one("#message")
            app.message_left = (message.text, message.cursor_location[1])
            seen.append(app)
    asyncio.run(go())
    return seen


def test_the_mail_client_starts_in_textual_s_ansi_light_theme(client):
    app = run(client)[-1]
    assert app.theme == "ansi-light"
    assert app.get_theme(app.theme) is not None and not app.get_theme(app.theme).dark


def test_the_theme_can_still_be_switched(client):
    async def go():
        app = client()
        async with app.run_test() as pilot:
            app.theme = "nord"
            await pilot.pause()
            return app.theme
    assert asyncio.run(go()) == "nord"


def test_left_and_right_move_between_the_list_and_the_conversation(client):
    *focused, _ = run(client, "right", "left", "right")
    assert focused == ["messages", "conversations", "messages"]


def test_up_and_down_move_between_the_conversation_s_parts(client):
    *focused, _ = run(client, "right", "down", "down", "up", "up")
    assert focused == ["messages", "message", "message", "messages", "messages"]


def test_right_comes_back_to_the_part_left(client):
    *focused, _ = run(client, "right", "down", "left", "right")
    assert focused == ["messages", "message", "conversations", "message"]


def test_an_input_keeps_left_for_its_cursor_until_its_start(client):
    *focused, app = run(client, "right", "down", "a", "b", "left", "left", "left")
    assert focused == ["messages"] + ["message"] * 5 + ["conversations"]
    assert app.message_left == ("ab", 0)


def test_an_input_keeps_right_for_its_cursor(client):
    *focused, app = run(client, "right", "down", "a", "b", "left", "right", "right")
    assert focused == ["messages"] + ["message"] * 6
    assert app.message_left == ("ab", 2)


def test_up_and_down_leave_an_input_holding_text(client):
    *focused, _ = run(client, "right", "down", "a", "up", "down")
    assert focused == ["messages", "message", "message", "messages", "message"]


def test_up_and_down_keep_moving_between_a_message_s_lines(client):
    *focused, app = run(client, "right", "down", "a", "alt+enter", "b", "up", "down", "up", "up")
    assert focused == ["messages"] + ["message"] * 7 + ["messages"]
    assert app.message_left == ("a\nb", 1)


def test_up_and_down_keep_moving_between_conversations_in_the_list(client, tmp_path):
    import conversation_store
    for subject in ("one", "two", "three"):
        conversation_store.start(tmp_path, subject)
    seen = []

    async def go():
        app = client()
        async with app.run_test() as pilot:
            await pilot.pause()
            listing = app.query_one("#conversations")
            for key in ("down", "down", "down", "up"):
                await pilot.press(key)
                await pilot.pause()
                seen.append((app.focused.id, listing.index))
    asyncio.run(go())
    assert seen == [("conversations", 0), ("conversations", 1), ("conversations", 2), ("conversations", 1)]


def test_the_shortcuts_stay(client):
    *focused, _ = run(client, "ctrl+r", "ctrl+l", "ctrl+n", "ctrl+f")
    assert focused == ["message", "conversations", "subject", "folder"]


def test_left_and_right_move_to_and_from_the_folders(client):
    *focused, _ = run(client, "left", "right", "right", "left", "left")
    assert focused == ["folders", "conversations", "messages", "conversations", "folders"]


def test_the_folders_list_the_inbox_first_and_opening_one_lists_its_conversations(client, tmp_path):
    import conversation_store
    for subject in ("one", "two", "three"):
        conversation_store.start(tmp_path, subject)
    conversation_store.file(tmp_path, "2", "Work")
    seen = {}

    async def go():
        app = client()
        async with app.run_test() as pilot:
            await pilot.pause()
            seen["folders"] = [str(w.visual).strip() for w in app.query(".folder-line")]
            seen["inbox"] = [str(w.visual).strip() for w in app.query(".subject-line")]
            for key in ("left", "down", "enter"):
                await pilot.press(key)
                await pilot.pause()
            seen["work"] = [str(w.visual).strip() for w in app.query(".subject-line")]
            seen["focused"] = app.focused.id
    asyncio.run(go())
    assert seen == {"folders": ["Inbox", "Work"], "inbox": ["one", "three"], "work": ["two"],
                    "focused": "conversations"}


def written(tmp_path, keys, send_on_enter=True):
    """Open a conversation, write in it with `keys` and return the messages kept in it, the message field's text left
    and the footer's keys, each (key, description), as the message field focused shows them."""
    import conversation_store
    import mail_client
    conversation, _ = conversation_store.start(tmp_path, "one")
    seen = {}

    async def go():
        app = mail_client.MailClient(tmp_path, send_on_enter=send_on_enter)
        async with app.run_test() as pilot:
            await pilot.pause()
            for key in ("down", "ctrl+r", *keys):
                await pilot.press(key)
                await pilot.pause()
            seen["left"] = app.query_one("#message").text
            seen["footer"] = [(k.key, k.key_display, k.description) for k in app.query("FooterKey")]
    asyncio.run(go())
    kept = [text for author, text in conversation_store.messages(tmp_path, conversation) if author == "person"]
    return kept, seen["left"], seen["footer"]


def test_by_default_enter_sends_and_shift_or_alt_enter_starts_a_new_line(client, tmp_path):
    kept, left, _ = written(tmp_path, ["a", "alt+enter", "b", "shift+enter", "c", "enter"])
    assert (kept, left) == (["a\nb\nc"], "")


def test_by_default_ctrl_enter_does_not_send(client, tmp_path):
    kept, left, _ = written(tmp_path, ["a", "ctrl+enter"])
    assert kept == [] and left.startswith("a")


def test_with_sending_on_enter_off_enter_starts_a_new_line_and_ctrl_enter_sends(client, tmp_path):
    kept, left, _ = written(tmp_path, ["a", "enter", "b", "ctrl+enter"], send_on_enter=False)
    assert (kept, left) == (["a\nb"], "")


def test_the_footer_names_the_keys_of_the_mode_in_force(client, tmp_path):
    _, _, footer = written(tmp_path, [])
    shown = {key: (display, description) for key, display, description in footer}
    assert shown["enter"][1] == "Send" and "ctrl+enter" not in shown, footer
    assert shown["shift+enter"] == ("shift+enter / alt+enter", "New line"), footer
    _, _, footer = written(tmp_path / "off", [], send_on_enter=False)
    shown = {key: (display, description) for key, display, description in footer}
    assert shown["enter"][1] == "New line" and shown["ctrl+enter"][1] == "Send", footer
    assert "shift+enter" not in shown and "alt+enter" not in shown, footer


def test_the_subject_and_the_folder_stay_one_line(client, tmp_path):
    import conversation_store
    import mail_client_panes
    from textual.widgets import Input
    run(client, "ctrl+n", "a", "alt+enter", "b", "enter")
    assert issubclass(mail_client_panes.SubjectField, Input) and issubclass(mail_client_panes.FolderField, Input)
    assert [subject for _, subject in conversation_store.listed(tmp_path)] == ["ab"]
