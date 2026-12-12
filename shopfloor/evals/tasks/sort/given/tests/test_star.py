"""star.py, run as a user runs it in the folder of the notes."""
import subprocess
import sys


def test_the_notes_with_a_star_are_printed(request, tmp_path):
    def run(program, *words):
        return subprocess.run([sys.executable, str(request.config.rootpath / program), *words], cwd=tmp_path,
                              capture_output=True, text=True, check=True).stdout
    for title in ("Buy milk", "Call Ann", "Pay rent"):
        run("notes.py", "add", "--title", title)
    run("star.py", "3")
    run("star.py", "2")
    assert run("star.py") == "2 Call Ann\n3 Pay rent\n"
    run("notes.py", "remove", "2")
    assert run("star.py") == "3 Pay rent\n"
