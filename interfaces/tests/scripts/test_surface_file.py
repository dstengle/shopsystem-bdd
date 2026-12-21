"""surface_file: a file that is not of the surface form is not checked, and says what is wrong."""
import pytest
from surfaces_world import SURFACE, World, run

HEAD = 'context = "notes"\npurpose = "Shows the notes."\n'


@pytest.mark.parametrize("text, why", [
    ("context = ", "Invalid value"),
    ('purpose = "Shows the notes."\n', "has no context"),
    ('context = "notes"\n', "has no purpose"),
    (HEAD + 'title = "Notes"\n', "has no key title"),
    (HEAD + 'states = ["filled"]\n', "each of states is a table"),
    (HEAD + '[[states]]\nkind = "loading"\n', "one of filled, empty, refused"),
    (HEAD + '[[states]]\nkind = "filled"\nshows = "note"\n', "shows of a surface state is not a list"),
    (HEAD + '[[states]]\nkind = "filled"\nshows = [1]\n', "shows is a list of names"),
])
def test_a_file_of_another_form_is_not_checked(tmp_path, text, why):
    world = World(tmp_path)
    world.write(world.file, text)
    done = run(world.root, SURFACE)
    assert (done.returncode, done.stdout) == (2, "")
    assert "the surface `%s` is not of the surface form" % SURFACE in done.stderr and why in done.stderr


def test_a_name_that_leaves_the_folder_is_no_surface(tmp_path):
    world = World(tmp_path)
    world.write(world.root / "outside.toml", HEAD)
    (world.root / "surfaces").mkdir()
    done = run(world.root, "../outside")
    assert done.returncode == 2 and "does not exist" in done.stderr
