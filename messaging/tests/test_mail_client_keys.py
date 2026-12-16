"""The mail client's presentation (scripts/mail_client.py): it starts in Textual's ansi-light theme, and the arrow keys
move focus between its panes, the conversations list and the conversation, and up and down between the conversation's
parts; an input keeps its arrows for its cursor while it moves in its text."""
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
            app.message_left = (message.value, message.cursor_position)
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
