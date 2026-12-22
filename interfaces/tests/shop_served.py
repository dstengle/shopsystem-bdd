"""The pages of a small shop a test makes, served by the shop program: `opened(written(folder, FILLED))` gives the address
of its work page."""
import contextlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHOP = ROOT.parent / "shopfloor" / "plugin" / "scripts" / "shop"
FILE = "---\nid: %s/example.org/sample/notes/%s\nkind: %s\n%s\n---\n\n# %s\n"
TASKS = "\n## Tasks\n\n| task | item | status | branch |\n|---|---|---|---|\n| t1 | %s | %s | notes/batch-%d-%s |\n"
# A batch merged, one being built, an item still to build and a started epic.
FILLED = {
    "backlog/i1.md": FILE % ("item", "i1", "item", "status: delivered\nprovenance: own", "Notes are kept"),
    "backlog/i2.md": FILE % ("item", "i2", "item", "status: ready\nprovenance: own", "Notes are found"),
    "backlog/i3.md": FILE % ("item", "i3", "item", "status: in-batch\nprovenance: own", "Notes are shared"),
    "batches/1/plan.md": FILE % ("batch", "batch-1", "batch", "status: merged\nbase: main", "batch-1")
    + TASKS % ("i1", "done", 1, "i1"),
    "batches/2/plan.md": FILE % ("batch", "batch-2", "batch", "status: building\nbase: main", "batch-2")
    + TASKS % ("i3", "running", 2, "i3"),
    "epics/1.md": FILE % ("epic", "epic-1", "epic", "status: started\nitems: [i1, i2, i3]", "A person keeps notes"),
}


def written(folder, files):
    """The context folder of a small shop that holds the files."""
    index = FILE % ("bounded-context", "notes", "bounded-context", "title: notes", "notes")
    for name, text in {"spec/index.md": index, **{".shop/" + name: text for name, text in files.items()}}.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return folder


@contextlib.contextmanager
def opened(root):
    """The address the shop program serves the work page of the context folder at."""
    with subprocess.Popen([sys.executable, str(SHOP), "work", "--root", str(root), "open", "--work"],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) as program:
        try:
            address = program.stdout.readline().strip()
            assert address.startswith("http://"), address
            yield address
        finally:
            program.terminate()
