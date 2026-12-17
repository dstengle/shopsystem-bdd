"""mail_client_panes: how the mail client (mail_client.py) shows where the person is. Each pane has a title saying what
it holds and the focused one a marked border, and the footer names the keys the focused pane takes. The highlight in
the folders and in the conversations list is the folder and the conversation open: moving it opens them, and the
conversation shown is always one the list holds, else none is. ctrl+n asks for a new conversation's subject above the
panes, ctrl+s for that of a new conversation with the shop, and blanks the conversation pane until the conversation
starts, Escape going back to the one shown before. Left and right move focus between the panes, up and down between
the conversation pane's parts. A message is written over as many lines as the person starts: Enter sends it and
Shift+Enter or Alt+Enter starts a new line, or, with sending on Enter turned off, Enter starts a new line and
Ctrl+Enter sends; the subject and the folder stay one line."""
from textual.actions import SkipAction
from textual.binding import Binding
from textual.message import Message
from textual.widgets import Input, ListView, Static, TextArea

PARTS = ("messages", "message")      # the conversation pane's parts, top to bottom
SHOP = "shop"                        # the participant a conversation started with ctrl+s is with
NEW = "New conversation: its subject (Escape goes back)"
NEW_WITH = "New conversation with the %s: its subject (Escape goes back)"
THEME = "ansi-light"                 # Textual's own; the CSS follows the theme's variables, so any theme serves
CSS = """
#folders, #conversations, #reading, #subject { border: round $secondary; border-title-color: $text-muted; }
#folders:focus, #conversations:focus, #reading:focus-within, #subject:focus {
    border: double $accent; border-title-color: $accent; border-title-style: bold;
}
#folders { width: 20; }
#conversations { width: 34; }
#message { height: auto; min-height: 3; max-height: 10; }
"""


class Pane(ListView):
    """A list pane, the folders or the conversations: what its highlight moves to is opened, Enter goes on to it."""
    BINDINGS = [Binding("enter", "select_cursor", "Open")]

    def __init__(self, **kwargs):
        super().__init__(initial_index=None, **kwargs)


class SubjectField(Input):
    """The subject of the new conversation the person asked for (ctrl+n)."""
    BINDINGS = [Binding("enter", "submit", "Start the conversation"), Binding("escape", "app.back", "Back")]


class Writing(TextArea):
    """A message to write in the conversation shown (ctrl+r), over as many lines as the person starts: sending it
    posts it as `Sent` and empties the field. Its keys are those of the field of the mode in force, below."""

    class Sent(Message):
        def __init__(self, field, text):
            super().__init__()
            self.field, self.text = field, text

    def __init__(self, placeholder="", **kwargs):
        super().__init__(soft_wrap=True, tab_behavior="focus", placeholder=placeholder, **kwargs)

    def action_send(self):
        text = self.text
        self.clear()
        self.post_message(self.Sent(self, text))

    def action_new_line(self):
        self.insert("\n")

    def at_start(self):
        return self.cursor_location == (0, 0)


class MessageField(Writing):
    """Sending on Enter, the default: Enter sends, Shift+Enter or Alt+Enter starts a new line (Shift+Enter reaches
    the mail client only in a terminal that reports it, Alt+Enter in every terminal); the footer, showing one key an
    action, names both on the first."""
    BINDINGS = [Binding("enter", "send", "Send", priority=True),
                Binding("shift+enter", "new_line", "New line", key_display="shift+enter / alt+enter", priority=True),
                Binding("alt+enter", "new_line", "New line", show=False, priority=True)]


class LinesField(Writing):
    """Sending on Enter turned off: Enter starts a new line and Ctrl+Enter sends."""
    BINDINGS = [Binding("enter", "new_line", "New line", priority=True),
                Binding("ctrl+enter", "send", "Send", priority=True)]


class FolderField(Input):
    """The folder to file the conversation shown in (ctrl+f)."""
    BINDINGS = [Binding("enter", "submit", "File"), Binding("escape", "app.conversations", "Back")]


class Panes:
    """The mail client's panes: their titles, the highlight that opens, the new conversation asked for and the arrows."""

    part = PARTS[0]     # the conversation pane's part right comes back to
    listed = ()         # the conversations the list holds
    before = None       # the conversation shown when a new one was asked for
    with_whom = None    # the participant the new conversation asked for is with, the shop's (ctrl+s), or none

    def titled(self):
        self.query_one("#folders").border_title = "Folders"
        self.query_one("#reading").border_title = "Conversation"
        self.query_one("#subject").border_title = NEW

    def highlight(self):
        """Highlight the conversation shown in the list, or none when none is shown."""
        conversations = self.query_one("#conversations", ListView)
        at = self.listed.index(self.shown) if self.shown in self.listed else None
        self.call_after_refresh(setattr, conversations, "index", at)

    def blank(self):
        """Show no conversation: no subject, no transaction's state, no message and no answer on its way."""
        self.shown = None
        self.query_one("#shown-subject", Static).update("")
        self.query_one("#shown-state", Static).update("")
        self.query_one("#messages").remove_children()
        self.query_one("#progress", Static).update("")
        self.highlight()

    def on_list_view_highlighted(self, event):
        """Open the folder or the conversation the person moved the highlight to."""
        item = event.item
        if item is None:
            return
        if event.list_view.id == "folders":
            if item.folder != self.folder:
                self.open_folder(item.folder, focus=False)
        elif item.conversation != self.shown and item.conversation in self.listed:
            self.show(item.conversation)

    def action_new(self, participant=None):
        """Ask for a new conversation's subject, the conversation pane blank until it starts; with a participant,
        the conversation is with it."""
        if not self.composing():
            self.before = self.shown
        self.blank()
        self.with_whom = participant
        subject = self.query_one("#subject", Input)
        subject.border_title = NEW_WITH % participant if participant else NEW
        subject.display = True
        subject.focus()

    def action_new_with_shop(self):
        """Ask for the subject of a new conversation with the shop."""
        self.action_new(SHOP)

    def composing(self):
        return self.query_one("#subject", Input).display

    def composed(self):
        """The new conversation started or given up: its subject is no longer asked for."""
        subject = self.query_one("#subject", Input)
        subject.value = ""
        subject.display = False

    def action_back(self):
        """Give up the new conversation: show the conversation shown before it, while the list holds it."""
        self.composed()
        if self.before in self.listed:
            self.show(self.before)
            self.highlight()
        self.before = None
        self.action_conversations()

    def action_conversations(self):
        self.query_one("#conversations").focus()

    def action_write(self):
        self.query_one("#message", Writing).focus()

    def action_arrow(self, key):
        """Left and right move focus between the folders, the conversations list and the conversation pane, up and
        down between the conversation pane's parts; an input keeps left for its cursor until it is at the start, and
        right always, the message up and down while its cursor has a line above or below to go to, and the lists
        up and down for their folders and conversations."""
        at = getattr(self.focused, "id", None)
        if (at, key) in (("conversations", "left"), ("folders", "right")):
            self.query_one("#folders" if key == "left" else "#conversations").focus()
            return
        if at == "conversations" and key == "right":
            self.query_one("#" + self.part).focus()
            return
        if at == "folder" and key == "left" and self.focused.cursor_position == 0:
            self.action_conversations()
            return
        if isinstance(self.focused, Writing) and key in ("up", "down"):
            row, last = self.focused.cursor_location[0], self.focused.document.line_count - 1
            if (key == "up" and row > 0) or (key == "down" and row < last):
                raise SkipAction()
        if at in PARTS:
            if key == "left" and not (isinstance(self.focused, Input) and self.focused.cursor_position > 0
                                      or isinstance(self.focused, Writing) and not self.focused.at_start()):
                self.part = at
                self.action_conversations()
                return
            step = {"up": -1, "down": 1}.get(key, 0)
            if step and 0 <= PARTS.index(at) + step < len(PARTS):
                self.query_one("#" + PARTS[PARTS.index(at) + step]).focus()
                return
        raise SkipAction()
