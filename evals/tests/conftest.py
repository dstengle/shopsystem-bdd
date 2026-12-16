"""Every test of evals imports the modules of its scripts folder, and the helpers of this folder, by their names."""
import pathlib
import sys

TESTS = pathlib.Path(__file__).resolve().parent
for folder in (TESTS.parent / "scripts", TESTS):
    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))
