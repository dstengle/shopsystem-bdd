"""mail_client_folders: the folders of the mail client (mail_client.py), a basic way to organize the conversations. The
folders are shown beside the conversations list, the inbox first, then each folder in the order made; opening one
lists its conversations, the inbox those in no folder. ctrl+f files the conversation shown in the folder typed, made
by filing into it, the folders that hold a conversation offered to complete its name; a conversation is in one folder
at most, so filing it again moves it, and filing it with no folder's name is refused, naming the folder."""
from textual.suggester import SuggestFromList
from textual.widgets import Input, ListItem, ListView, Static

import conversation_store as store
from mail_client_panes import FolderField, Pane

INBOX = "Inbox"


class FolderItem(ListItem):
    """A folder beside the conversations list, or the inbox when `folder` is None."""

    def __init__(self, folder):
        super().__init__(Static(INBOX if folder is None else folder, markup=False, classes="folder-line"))
        self.folder = folder


class Folders:
    """The mail client's folders: the one opened (None, the inbox) and filing the conversation shown."""

    folder = None
    offered = ()        # the folders that hold a conversation, offered to complete a folder's name when filing

    def folders_pane(self):
        return Pane(id="folders")

    def folder_input(self):
        return FolderField(placeholder="Folder to file the conversation shown in (ctrl+f)", id="folder")

    def folder_listing(self):
        """Show the inbox and every folder made, the one opened highlighted, and offer those that hold a
        conversation to complete a folder's name when filing."""
        folders = self.query_one("#folders", ListView)
        folders.clear()
        names = [None] + store.folders(self.root)
        folders.extend(FolderItem(name) for name in names)
        self.call_after_refresh(setattr, folders, "index", names.index(self.folder) if self.folder in names else 0)
        self.offered = [name for name in names[1:] if store.in_folder(self.root, name)]
        self.query_one("#folder", Input).suggester = SuggestFromList(self.offered, case_sensitive=False)
        self.opened()

    def opened(self):
        """Name the folder opened in the title bar and over the conversations it lists."""
        self.sub_title = INBOX if self.folder is None else self.folder
        self.query_one("#conversations").border_title = "Conversations in " + self.sub_title

    def kept_here(self):
        """The (id, subject) of every conversation in the folder opened, oldest first."""
        return store.in_folder(self.root, self.folder)

    def open_folder(self, folder, focus=True):
        """Open the folder, or the inbox with None: list its conversations, and with `focus` go to them."""
        self.folder = folder
        self.opened()
        self.listing()
        if focus:
            self.action_conversations()

    def action_file(self):
        self.query_one("#folder", Input).focus()

    def file(self, name):
        """File the conversation shown in the folder `name`; refused with no conversation shown or no folder named."""
        if self.shown is None:
            self.status("Refused: open a conversation to file it in a folder")
            return
        try:
            store.file(self.root, self.shown, name)
        except store.NoFolder:
            self.status("Refused: filing a conversation needs a folder: type the folder's name and press Enter")
            return
        self.status("")
        self.folder_listing()
        self.listing()
