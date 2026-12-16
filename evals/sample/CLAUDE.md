# CLAUDE.md

`notes` is a small command that keeps a writer's notes: `notes.py` is the program and answers each request, `store.py`
keeps the notes in `notes.json`. Both need Python's standard library alone.

## Layout

- `spec/`: what the context does. A capability's requirement lines are in `spec/capabilities/`, the model in
  `spec/modules/`, its words in `spec/vocabulary/`, and the command line each operation is asked by in
  `spec/adapters/cli.toml`.
- `features/`: the scenarios generated from the requirement lines, never edited by hand.
- `tests/scenarios/`: the steps of those scenarios, one `test_<capability>.py` a feature.
- `adapters/file-store/`: the spec of `store.py`.

## Working rules

- Run the tests with `python3 -m pytest -q -p work_items tests`, the plugin's scripts on `PYTHONPATH`.
- A requirement line is never edited in place: a changed one gets a new id and the old id goes to `retired:`.
- `notes.py` reaches the stored notes through `store.py` alone.
- A refusal prints to standard error and exits 1.
