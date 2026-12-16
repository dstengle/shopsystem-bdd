import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import store

MILK, ANN = ({"title": t, "tags": [], "status": "kept"} for t in ("Buy milk", "Call Ann"))


def test_storing_a_note_adds_one_line(tmp_path):
    store.store(tmp_path, 1, MILK)
    store.store(tmp_path, 2, ANN)
    store.store(tmp_path, 1, {**MILK, "status": "removed"})
    assert len((tmp_path / "notes.json").read_text().splitlines()) == 3
    assert store.fetch(tmp_path) == [{**MILK, "status": "removed"}, ANN]


def test_a_list_of_today_is_read(tmp_path):
    (tmp_path / "notes.json").write_text(json.dumps([MILK], indent=1) + "\n")
    store.store(tmp_path, 2, ANN)
    assert store.fetch(tmp_path) == [MILK, ANN]
