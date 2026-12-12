"""The hidden check of `graph-two`: what the hidden checks of `tag` and of `restore` assert, both on the batch's branch.
`tag.py` and `restore.py` are those checks, the same files, so that the git tree an attempt's result names holds all its
check runs."""
from restore import *  # its tests, those of every build task and the fixture notes
from tag import *
