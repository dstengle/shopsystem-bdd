#!/usr/bin/env python3
"""mail_client: the mail client, a text interface shaped like a mail client over the conversations kept
(conversation_store) and the agent (agent.py). Starting it lists the conversations by subject, each with its last
message, its status, `unread` when an answer landed in it while it was not shown, until it is opened, and its
progress, `answering…` while an answer is on its way; ctrl+n starts a conversation with the subject typed, ctrl+l goes
to the list and Enter opens the conversation chosen, shown whole; ctrl+r writes a message in the conversation shown,
answered by the agent in a process of its own (answering.py), so an answer still on its way when the person quits is
kept when it lands. The mail client looks for answers landed every fraction of a second and shows each under its
message; an agent program that failed, even while no mail client ran, is named on the status line when the mail
client starts and when its conversation is opened, and stays named until its next answer or failure. The folders
beside the list, the inbox first, and ctrl+f filing the conversation shown, are mail_client_folders's. `--root`
names the context's folder the conversations are kept in, the current folder by default."""
import argparse
import sys

from textual.actions import SkipAction
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.theme import Theme
from textual.widgets import Footer, Header, Input, ListItem, ListView, Static

import answering
import conversation_store as store
from mail_client_folders import Folders

ANSWERING = "answering…"
LOOK = 0.2      # seconds between two looks for answers landed
PARTS = ("subject", "messages", "message")      # the conversation pane's parts, top to bottom
# the theme the mail client starts in: greys with one muted accent, readable in a dark terminal; Textual's command
# palette still switches theme
NEUTRAL = Theme(name="messaging-neutral", dark=True, primary="#8c9096", secondary="#6e7277", accent="#7f97ab",
                foreground="#d6d6d6", background="#1e1e1e", surface="#262626", panel="#303030",
                warning="#b8a57e", error="#c47f7f", success="#8fa58f")


def shown_progress(progress):
    """The progress of a conversation as the mail client shows it: `answering…` while an answer is on its way."""
    return ANSWERING if progress == "answering" else ""


class ConversationItem(ListItem):
    """A conversation in the list: its subject, its last message, its status, `unread` while an answer kept in it
    has not been read, and its progress, `answering…` while an answer is on its way."""

    def __init__(self, conversation, subject, last, status, progress):
        super().__init__(Static(subject, markup=False, classes="subject-line"),
                         Static("", markup=False, classes="last-line"),
                         Static("", markup=False, classes="status-line"),
                         Static("", markup=False, classes="progress-line"))
        self.conversation = conversation
        self.kept = (last, status, progress)

    def on_mount(self):
        self.update(*self.kept)

    def update(self, last, status, progress):
        """Show `last`, the (author, text) of the conversation's last message or None, its status and its progress."""
        self.query_one(".last-line", Static).update("%s: %s" % (last[0], (last[1].splitlines() or [""])[0]) if last else "")
        self.query_one(".status-line", Static).update(status)
        self.query_one(".progress-line", Static).update(shown_progress(progress))
        self.set_class(status == "unread", "unread")


class MailClient(Folders, App):
    TITLE = "messaging"
    CSS = """
    #folders { width: 18; border-right: solid $primary; }
    #conversations { width: 32; border-right: solid $primary; }
    #shown-subject { text-style: bold; padding: 0 1; }
    #status { color: $error; padding: 0 1; }
    .message { padding: 0 1 1 1; }
    .person { color: $foreground; }
    .agent { color: $accent; }
    .last-line { color: $text-muted; text-wrap: nowrap; text-overflow: ellipsis; }
    .status-line { color: $text-muted; }
    .progress-line, #progress { color: $accent; text-style: italic; }
    #progress { padding: 0 1; }
    .unread .subject-line, .unread .status-line { text-style: bold; color: $accent; }
    """
    BINDINGS = [Binding("ctrl+n", "new", "New conversation", priority=True),
                Binding("ctrl+l", "conversations", "Conversations", priority=True),
                Binding("ctrl+r", "write", "Write", priority=True),
                Binding("ctrl+f", "file", "File in a folder", priority=True),
                *(Binding(key, "arrow('%s')" % key, show=False, priority=True)
                  for key in ("left", "right", "up", "down"))]

    def __init__(self, root="."):
        super().__init__()
        self.register_theme(NEUTRAL)
        self.theme = NEUTRAL.name
        self.root = root
        self.part = PARTS[0]    # the conversation pane's part right comes back to
        self.shown = None
        self.progress = {}      # the progress of each conversation as last seen
        self.failure = ""       # the agent program named when it failed, until its next answer or failure

    def compose(self) -> ComposeResult:
        yield Header()
        with Horizontal():
            yield self.folders_pane()
            yield ListView(id="conversations")
            with Vertical():
                yield Input(placeholder="Subject of a new conversation (ctrl+n)", id="subject")
                yield Static("", id="status", markup=False)
                yield Static("", id="shown-subject", markup=False)
                yield VerticalScroll(id="messages")
                yield Static("", id="progress", markup=False)
                yield Input(placeholder="Write a message (ctrl+r)", id="message")
                yield self.folder_input()
        yield Footer()

    def on_mount(self):
        self.folder_listing()
        self.listing()
        # an agent program that failed while no mail client ran is named once the mail client starts again
        self.failure = next((text for text in map(self.named, self.progress) if text), "")
        self.status("")
        self.query_one("#conversations").focus()
        self.set_interval(LOOK, self.look)

    def listing(self, select=None):
        """List every conversation in the folder opened by its subject, the one `select` names highlighted."""
        conversations = self.query_one("#conversations", ListView)
        conversations.clear()
        self.progress = {conversation: store.progress(self.root, conversation)
                         for conversation, _ in store.listed(self.root)}
        kept = self.kept_here()
        conversations.extend(ConversationItem(conversation, subject, store.last(self.root, conversation),
                                              store.status(self.root, conversation), self.progress[conversation])
                             for conversation, subject in kept)
        ids = [conversation for conversation, _ in kept]
        if ids:
            at = ids.index(select) if select in ids else 0
            self.call_after_refresh(setattr, conversations, "index", at)

    def row(self, conversation):
        """Show the conversation's last message, its status and its progress again in its row of the list."""
        for item in self.query(ConversationItem):
            if item.conversation == conversation:
                item.update(store.last(self.root, conversation), store.status(self.root, conversation),
                            store.progress(self.root, conversation))

    def status(self, text):
        """Show `text` on the status line; with none, the agent program named when it last failed stays there."""
        self.query_one("#status", Static).update(text or self.failure)

    def action_new(self):
        self.query_one("#subject", Input).focus()

    def action_conversations(self):
        self.query_one("#conversations").focus()

    def action_write(self):
        self.query_one("#message", Input).focus()

    def action_arrow(self, key):
        """Left and right move focus between the folders, the conversations list and the conversation pane, up and
        down between the conversation pane's parts; an input keeps left for its cursor until it is at the start, and
        right always, and the lists keep up and down for their folders and conversations."""
        at = getattr(self.focused, "id", None)
        if (at, key) in (("conversations", "left"), ("folders", "right")):
            self.query_one("#folders" if key == "left" else "#conversations").focus()
            return
        if at == "conversations" and key == "right":
            self.query_one("#" + self.part).focus()
            return
        if at == "folder" and key == "left" and self.focused.cursor_position == 0:
            self.query_one("#conversations").focus()
            return
        if at in PARTS:
            if key == "left" and not (isinstance(self.focused, Input) and self.focused.cursor_position > 0):
                self.part = at
                self.query_one("#conversations").focus()
                return
            step = {"up": -1, "down": 1}.get(key, 0)
            if step and 0 <= PARTS.index(at) + step < len(PARTS):
                self.query_one("#" + PARTS[PARTS.index(at) + step]).focus()
                return
        raise SkipAction()

    def on_input_submitted(self, event):
        if event.input.id == "subject":
            self.start_conversation(event.value)
        elif event.input.id == "message":
            self.write(event.value)
        elif event.input.id == "folder":
            self.file(event.value)
        event.input.value = ""

    def on_list_view_selected(self, event):
        if event.list_view.id == "folders":
            self.open_folder(event.item.folder)
        else:
            self.show(event.item.conversation)

    def start_conversation(self, subject):
        if not subject.strip():
            self.status("Refused: a conversation needs a subject: type its subject and press Enter")
            return
        conversation, _ = store.start(self.root, subject)
        self.status("")
        self.folder = None      # a new conversation is in no folder: the inbox lists it
        self.folder_listing()
        self.listing(select=conversation)
        self.show(conversation)
        self.action_write()

    def show(self, conversation):
        """Show the conversation whole: its subject, every message in it and whether its answer is on its way; once
        opened, it is read."""
        self.shown = conversation
        failed = self.named(conversation)       # its agent program failed, perhaps while no mail client ran
        if failed:
            self.failure = failed
            self.status("")
        if store.status(self.root, conversation) == "unread":
            store.set_status(self.root, conversation, "read")
            self.row(conversation)
        self.query_one("#shown-subject", Static).update(store.subject(self.root, conversation))
        messages = self.query_one("#messages", VerticalScroll)
        messages.remove_children()
        messages.mount_all(self.message(author, text) for author, text in store.messages(self.root, conversation))
        messages.scroll_end(animate=False)
        self.shown_progress()

    def shown_progress(self):
        """Show under the conversation shown that its answer is on its way, while it is."""
        progress = store.progress(self.root, self.shown) if self.shown is not None else "idle"
        self.query_one("#progress", Static).update(shown_progress(progress))

    @staticmethod
    def message(author, text):
        return Static("%s:\n%s" % (author, text), markup=False, classes="message " + author)

    def write(self, text):
        """Keep the message in the conversation shown and start its answer, on its way until it lands."""
        if self.shown is None:
            self.status("Refused: open a conversation or start one (ctrl+n) to write in it")
            return
        if not text.strip():
            return
        self.status("")
        store.add(self.root, self.shown, "person", text)
        store.set_progress(self.root, self.shown, "answering")
        self.progress[self.shown] = "answering"
        messages = self.query_one("#messages", VerticalScroll)
        messages.mount(self.message("person", text))
        messages.scroll_end(animate=False)
        self.shown_progress()
        self.row(self.shown)
        answering.started(self.root, self.shown)

    def look(self):
        """Look for the answers landed, or failed, since the last look, and show each."""
        for conversation, _ in store.listed(self.root):
            was, now = self.progress.get(conversation), store.progress(self.root, conversation)
            self.progress[conversation] = now
            if was == "answering" and now == "idle":
                self.landed(conversation)
            elif was != now:
                self.row(conversation)

    def named(self, conversation):
        """The agent program named when it failed on the conversation's last message, kept until its next answer or
        failure, or "" when it did not."""
        failure = store.failure(self.root, conversation)
        return "The agent did not answer in %r: %s" % (store.subject(self.root, conversation), failure) \
            if failure else ""

    def landed(self, conversation):
        """The answer to the conversation landed, or the agent program failed on it: show the answer under its message
        when the conversation is shown, read as it lands, else leave it `unread`; name the agent program that failed."""
        self.failure = self.named(conversation)
        self.status("")
        if self.shown == conversation:
            self.show(conversation)
        self.row(conversation)


def main(argv=None):
    top = argparse.ArgumentParser(prog="mail_client", description=__doc__.splitlines()[0])
    top.add_argument("--root", default=".", help="the context's folder the conversations are kept in")
    MailClient(top.parse_args(argv).root).run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
