"""`migrate init` in a context folder that holds a layout file (b1060): the layout file is committed with the files the
founding writes, unchanged and not printed as written; with no layout file, the founding commits none."""
import subprocess

import shop_run
from plumbing import layout

IDENT = "bounded-context/example.org/notes/notes-cli"
LAYOUT_TEXT = 'code = ["src"]\n'


def repository(tmp_path):
    root = tmp_path / "ctx"
    subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
    for key, value in (("user.name", "Test"), ("user.email", "test@example.org")):
        subprocess.run(["git", "-C", str(root), "config", key, value], check=True)
    return root


def tracked(root):
    done = subprocess.run(["git", "-C", str(root), "ls-files"], capture_output=True, text=True, check=True)
    return done.stdout.splitlines()


def dirty(root):
    done = subprocess.run(["git", "-C", str(root), "status", "--porcelain"], capture_output=True, text=True,
                          check=True)
    return done.stdout.splitlines()


def test_a_layout_file_in_the_context_folder_is_committed_unchanged(tmp_path):
    root = repository(tmp_path)
    (root / layout.FILE).write_text(LAYOUT_TEXT)
    done = shop_run.run("migrate", "init", "--id", IDENT, cwd=root, check=True)
    assert layout.FILE in tracked(root), tracked(root)
    assert dirty(root) == [], dirty(root)
    assert (root / layout.FILE).read_text() == LAYOUT_TEXT
    assert "wrote %s" % layout.FILE not in done.stdout, done.stdout
    count = subprocess.run(["git", "-C", str(root), "rev-list", "--count", "HEAD"], capture_output=True, text=True,
                           check=True)
    assert count.stdout.strip() == "1", count.stdout


def test_no_layout_file_is_committed_when_the_context_folder_holds_none(tmp_path):
    root = repository(tmp_path)
    shop_run.run("migrate", "init", "--id", IDENT, cwd=root, check=True)
    assert layout.FILE not in tracked(root), tracked(root)
    assert not (root / layout.FILE).exists()
    assert dirty(root) == [], dirty(root)
