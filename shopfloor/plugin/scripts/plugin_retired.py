"""The plugin's retired commands (workflow simplification plan 9, D12; batches r387): the agents, skills, commands and
names the plugin has deleted, which no kept skill, agent, doc or changelog names. `work batch done` reads a task's
changelog entry against them (batch_changelog's `retired`), and the retirement test the kept texts."""
import re

AGENTS = ("code-scout", "bdd-planner", "bdd-implementer", "bdd-task-reviewer", "bdd-branch-reviewer",
          "initiative-round", "capability-writer", "delegation-answerer", "spec-checker", "batch-analyst")
SKILLS = ("delivering-an-initiative", "formulating-features", "integrating-a-proposal",
          "checking-spec-consistency", "migrating-to-capabilities", "bdd-red-green")
NAMES = ("work run", "--work-item", "supervise_", "work add", "work status", "work note", "work start",
         "work delegate", "work retry", "migrate prompting", "migrate compacting")
RETIRED = AGENTS + SKILLS + NAMES


def _pattern(name):
    """A retired name as a word of its own: not part of a longer name (`work start` is not `work started`)."""
    return r"(?<![\w-])%s%s" % (re.escape(name), r"(?![\w-])" if name[-1].isalnum() else "")


def named(text):
    """Each (line number, retired name) of `text` that names a retired command, in line order."""
    return [(n, name) for n, line in enumerate(text.splitlines(), 1) for name in RETIRED
            if re.search(_pattern(name), line)]
