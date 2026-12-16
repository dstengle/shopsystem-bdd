"""The mail client's presentation (scripts/mail_client.py): it starts in a neutral theme, greys with one muted accent,
and the arrow keys move focus between its panes, the conversations list and the conversation, and up and down between
the conversation's parts; an input keeps its arrows for its cursor while it moves in its text."""
import asyncio
import colorsys

import pytest


@pytest.fixture
def client(request, monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(request.config.rootpath / "scripts"))
    import mail_client
    return lambda: mail_client.MailClient(tmp_path)


def run(client, *keys):
    """Start the mail client, press each key with the pilot and return the id of the widget focused after each, with
    the app and its subject input as the keys left it, its value and its cursor."""
    seen = []

    async def go():
        app = client()
        async with app.run_test() as pilot:
            await pilot.pause()
            for key in keys:
                await pilot.press(key)
                await pilot.pause()
                seen.append(app.focused.id if app.focused is not None else None)
            subject = app.query_one("#subject")
            app.subject_left = (subject.value, subject.cursor_position)
            seen.append(app)
    asyncio.run(go())
    return seen


def saturation(colour):
    return colorsys.rgb_to_hls(*(c / 255 for c in colour.rgb))[2]


def test_the_mail_client_starts_in_a_neutral_theme(client):
    app = run(client)[-1]
    theme = app.get_theme(app.theme)
    assert app.theme not in ("textual-dark", "textual-light") and theme.dark
    variables = app.get_css_variables()
    from textual.color import Color
    greys = [Color.parse(variables[name]) for name in ("primary", "secondary", "background", "surface", "panel")]
    assert all(saturation(c) < 0.15 for c in greys), [c.hex for c in greys]
    assert saturation(Color.parse(variables["accent"])) < 0.4     # one accent, muted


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
    assert focused == ["subject", "conversations", "subject"]


def test_up_and_down_move_between_the_conversation_s_parts(client):
    *focused, _ = run(client, "right", "down", "down", "down", "up", "up", "up")
    assert focused == ["subject", "messages", "message", "message", "messages", "subject", "subject"]


def test_right_comes_back_to_the_part_left(client):
    *focused, _ = run(client, "right", "down", "down", "left", "right")
    assert focused == ["subject", "messages", "message", "conversations", "message"]


def test_an_input_keeps_left_for_its_cursor_until_its_start(client):
    *focused, app = run(client, "right", "a", "b", "left", "left", "left")
    assert focused == ["subject"] * 5 + ["conversations"]
    assert app.subject_left == ("ab", 0)


def test_an_input_keeps_right_for_its_cursor(client):
    *focused, app = run(client, "right", "a", "b", "left", "right", "right")
    assert focused == ["subject"] * 6
    assert app.subject_left == ("ab", 2)


def test_up_and_down_leave_an_input_holding_text(client):
    *focused, _ = run(client, "right", "down", "down", "a", "up", "down")
    assert focused == ["subject", "messages", "message", "message", "messages", "message"]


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
            for key in ("down", "down", "up"):
                await pilot.press(key)
                await pilot.pause()
                seen.append((app.focused.id, listing.index))
    asyncio.run(go())
    assert seen == [("conversations", 1), ("conversations", 2), ("conversations", 1)]


def test_the_shortcuts_stay(client):
    *focused, _ = run(client, "ctrl+r", "ctrl+l", "ctrl+n", "ctrl+f")
    assert focused == ["message", "conversations", "subject", "folder"]


def test_left_and_right_move_to_and_from_the_folders(client):
    *focused, _ = run(client, "left", "right", "right", "left", "left")
    assert focused == ["folders", "conversations", "subject", "conversations", "folders"]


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
