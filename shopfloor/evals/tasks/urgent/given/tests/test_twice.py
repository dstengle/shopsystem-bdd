"""twice.py, run as a user runs it on the lines of a list."""
import subprocess
import sys


def test_the_notes_written_down_twice_are_printed(request):
    listed = "1 Buy milk #home #shop\n2 Call Ann #work\n4 Buy milk \n"
    done = subprocess.run([sys.executable, str(request.config.rootpath / "twice.py")], input=listed,
                          capture_output=True, text=True)
    assert (done.returncode, done.stdout) == (0, "1 4 Buy milk\n")
