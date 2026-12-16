"""mail_client_folders: the folders of the mail client (mail_client.py), a basic way to organize the conversations. The
folders are shown beside the conversations list, the inbox first, then each folder in the order made; opening one
lists its conversations, the inbox those in no folder. ctrl+f files the conversation shown in the folder typed, made
by filing into it; a conversation is in one folder at most, so filing it again moves it, and filing it with no
folder's name is refused, naming the folder."""
from textual.widgets import Input, ListItem, ListView, Static

import conversation_store as store

INBOX = "Inbox"


class FolderItem(ListItem):
    """A folder beside the conversations list, or the inbox when `folder` is None."""

    def __init__(self, folder):
        super().__init__(Static(INBOX if folder is None else folder, markup=False, classes="folder-line"))
        self.folder = folder


class Folders:
    """The mail client's folders: the one opened (None, the inbox) and filing the conversation shown."""

    folder = None

    def folders_pane(self):
        return ListView(id="folders")

    def folder_input(self):
        return Input(placeholder="Folder to file the conversation shown in (ctrl+f)", id="folder")

    def folder_listing(self):
        """Show the inbox and every folder made, the one opened highlighted."""
        folders = self.query_one("#folders", ListView)
        folders.clear()
        names = [None] + store.folders(self.root)
        folders.extend(FolderItem(name) for name in names)
        self.call_after_refresh(setattr, folders, "index", names.index(self.folder) if self.folder in names else 0)
        self.sub_title = INBOX if self.folder is None else self.folder

    def kept_here(self):
        """The (id, subject) of every conversation in the folder opened, oldest first."""
        return store.in_folder(self.root, self.folder)

    def open_folder(self, folder):
        """Open the folder, or the inbox with None: list its conversations and go to them."""
        self.folder = folder
        self.sub_title = INBOX if folder is None else folder
        self.listing(select=self.shown)
        self.query_one("#conversations").focus()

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
        self.listing(select=self.shown)
