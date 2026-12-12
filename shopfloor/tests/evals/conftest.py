"""The evaluations' tests read docs_testing and the grammar tools' check from the suite's other folders."""
import sys

from plugin_found import CONTEXT
from plumbing import layout

LAYOUT = layout.located(CONTEXT)
for folder in (LAYOUT.script_tests, LAYOUT.tests):
    if str(folder) not in sys.path:
        sys.path.append(str(folder))
