"""Every agent the plugin's skills dispatch is of an agent type the plugin ships (decision 0176, after 0173 and 0174):
a skill, its briefs, an agent definition or batch_driver.py's brief names each agent's subagent type as
`shopfloor:<name>` with plugin/agents/<name>.md, and none names general-purpose. b1098 builds the types the rule
still lacks (the batch's driver, an item's shaper, a finding's fixer); until then the general-purpose test is a
strict expected failure, and b1098 takes its marker off."""
import re
import unittest

from plumbing import plugin_home

AGENTS = plugin_home.AGENTS
SKILLS = plugin_home.SKILLS
SKILL_NAMES = {path.parent.name for path in SKILLS.glob("*/SKILL.md")}


def dispatching_texts():
    """Each file whose words dispatch an agent: the skills and their briefs, the agent definitions, batch_driver.py."""
    files = sorted(SKILLS.glob("*/*.md")) + sorted(AGENTS.glob("*.md"))
    return files + [AGENTS.parent / "scripts" / "batch_driver.py"]


class AgentTypes(unittest.TestCase):
    def test_each_named_type_is_an_agent_the_plugin_ships(self):
        shipped = {path.stem for path in AGENTS.glob("*.md")}
        unknown = []
        for path in dispatching_texts():
            for name in re.findall(r"shopfloor:([a-z][a-z-]*)", path.read_text(encoding="utf-8")):
                if name not in shipped and name not in SKILL_NAMES:
                    unknown.append("%s: shopfloor:%s" % (path.name, name))
        self.assertEqual(unknown, [])

    @unittest.expectedFailure    # b1098: building-a-batch still dispatches its driver and its fallback as general-purpose
    def test_no_text_dispatches_a_general_purpose_agent(self):
        found = ["%s:%d" % (path.relative_to(AGENTS.parent), number)
                 for path in dispatching_texts()
                 for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
                 if "general-purpose" in line]
        self.assertEqual(found, [])


if __name__ == "__main__":
    unittest.main()
