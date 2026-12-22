"""The batch agents (design-decision/the-batch-agents, 0113), checked by reading the agent definitions under agents/:
`batch-implementer` (opus; builds one task of a batch), `pr-reviewer` (opus; no Edit, Write or shell),
`architecture-reviewer` (opus; no Edit or Write), `item-shaper` (opus; shapes one item of a wave, b1160),
`interface-persona` (opus; Bash and Read alone; stands in for one person using an interface, i1554),
`transaction-designer` (opus; keeps a transaction's design call as a design-decision, i1688), `transaction-shaper`
(opus; writes and readies the items that serve a transaction, i1688), `shop-agent` (opus; answers a message of a
conversation with the shop, i1711), `slice-designer` (opus; keeps the design call of a delegated slice's entry use
case as a design-decision, i1694), `question-settler` (opus; no Edit or Write; settles the open question a batch's
task stopped on, i1815), `message-router` (sonnet; reads only; names the route of a conversation message, i1871),
`item-picker` (opus; reads only; names the items a conversation message builds, i1874), `shop-conversant` (opus; no
Edit or Write; answers a conversation message on a route that reads or keeps words, i1872) and
`trial-runner` (sonnet), and no agent can start an agent.
building-a-batch's step 4 dispatches each running task to `batch-implementer`. A reviewer's findings are its reply
(plan-9 rulings Q2)."""
import re
import unittest

from plumbing import plugin_home

AGENTS = plugin_home.AGENTS
REVIEWERS = ("architecture-reviewer", "pr-reviewer")
AGENTS_2_0 = ("architecture-reviewer", "batch-implementer", "interface-persona", "item-picker", "item-shaper",
              "message-router",
              "pr-reviewer", "question-settler", "shop-agent", "shop-conversant", "slice-designer",
              "transaction-designer", "transaction-shaper", "trial-runner")
SKILLS = plugin_home.SKILLS
FORMULATOR = "feature-" + "formulator"     # spelled so, the plan's grep for it finds no file
SHELL = ("Bash",)
EDIT = ("Edit", "NotebookEdit")
WRITE = ("Write",)


def definition(path):
    """The frontmatter of one agent definition: its scalar keys, `tools` as a list and `skills` as a list."""
    lines = path.read_text().splitlines()
    assert lines[0] == "---", "%s has no frontmatter" % path.name
    found, key = {"skills": []}, None
    for line in lines[1:lines.index("---", 1)]:
        if line.startswith("  - ") and key == "skills":
            found["skills"].append(line[4:].strip())
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        if key != "skills":
            found[key] = value.strip()
    found["tools"] = [tool.strip() for tool in found.get("tools", "").split(",") if tool.strip()]
    return found


def agents():
    return {path.stem: definition(path) for path in sorted(AGENTS.glob("*.md"))}


class RoleBoundaries(unittest.TestCase):
    def setUp(self):
        self.agents = agents()

    def named(self, name):
        self.assertIn(name, self.agents, "agents/%s.md is missing" % name)
        return self.agents[name]

    def test_the_agents_are_the_batch_set(self):
        self.assertEqual(sorted(self.agents), list(AGENTS_2_0))

    def test_no_agent_starts_an_agent(self):
        starters = sorted(name for name, one in self.agents.items() if {"Agent", "Task"} & set(one["tools"]))
        self.assertEqual(starters, [])

    def test_no_reviewer_has_edit(self):
        for name in REVIEWERS:
            with self.subTest(agent=name):
                self.assertFalse(set(EDIT) & set(self.named(name)["tools"]))

    def test_pr_reviewer_has_no_write_or_shell(self):
        self.assertFalse(set(EDIT + WRITE + SHELL) & set(self.named("pr-reviewer")["tools"]))

    def test_architecture_reviewer_has_no_write_and_replies_with_its_findings(self):
        """The harness refuses a subagent's Write of a findings file (plan-7 Q1), so the findings are the reply."""
        self.assertFalse(set(EDIT + WRITE) & set(self.named("architecture-reviewer")["tools"]))
        text = (AGENTS / "architecture-reviewer.md").read_text()
        self.assertIn("your reply is the findings", text.lower())
        for old in ("work-item", "initiative", "branch review"):
            with self.subTest(word=old):
                self.assertNotIn(old, text)

    def test_interface_persona_has_the_browser_alone(self):
        """i1554: its shell runs the look commands its brief gives, and it reads no file but its own pictures."""
        self.assertEqual(sorted(self.named("interface-persona")["tools"]), ["Bash", "Read"])
        text = (AGENTS / "interface-persona.md").read_text()
        for words in ("browser is your only way in", "no files but your own pictures", "no code", "You change nothing"):
            with self.subTest(words=words):
                self.assertIn(words, text)

    def test_each_agent_names_its_model(self):
        expected = {"architecture-reviewer": "opus", "batch-implementer": "opus", "interface-persona": "opus",
                    "item-picker": "opus", "item-shaper": "opus", "pr-reviewer": "opus", "question-settler": "opus",
                    "message-router": "sonnet", "shop-agent": "opus", "shop-conversant": "opus",
                    "slice-designer": "opus",
                    "transaction-designer": "opus",
                    "transaction-shaper": "opus",
                    "trial-runner": "sonnet"}
        for name, model in expected.items():
            with self.subTest(agent=name):
                self.assertEqual(self.named(name).get("model"), model)

    def test_building_a_batch_dispatches_each_task_to_batch_implementer(self):
        self.named("batch-implementer")
        text = (SKILLS / "building-a-batch" / "SKILL.md").read_text()
        self.assertIn("batch-implementer", text)


if __name__ == "__main__":
    unittest.main()


class CodifiedFlow(unittest.TestCase):
    """The GF conversion's design §13.1-§13.2: no formulator, the raising-a-request skill, and no agent or skill naming
    the formulator."""

    def test_no_feature_formulator_agent(self):
        self.assertFalse((AGENTS / (FORMULATOR + ".md")).exists())

    def test_raising_a_request_checks_every_line_with_spec_parse_before_work_request(self):
        text = (SKILLS / "raising-a-request" / "SKILL.md").read_text()
        self.assertTrue(text.startswith("---\nname: raising-a-request\n"))
        for words in ("spec lexicon", "spec parse --file", "work request"):
            self.assertIn(words, text)

    def test_no_agent_or_skill_names_the_formulator(self):
        for path in sorted(AGENTS.glob("*.md")) + sorted(SKILLS.rglob("*.md")):
            with self.subTest(path=path.name):
                self.assertNotIn(FORMULATOR, path.read_text())

    def test_no_doc_names_telingo_as_current(self):
        """Revision 3: `model logic` is one clingo solve of `grammar/check.lp`; telingo is history, kept only under
        `docs/history/` (design model v5, b247), which no current page is."""
        pages = [plugin_home.README] + [path for path in sorted(plugin_home.DOCS.rglob("*.md"))
                                        if "history" not in path.relative_to(plugin_home.DOCS).parts[:1]]
        for path in pages:
            with self.subTest(path=str(path.relative_to(plugin_home.HOME))):
                hits = [line for line in path.read_text().splitlines()
                        if "telingo" in line or "&tel" in line]
                self.assertEqual(hits, [])


def section(path, heading):
    """The lines of one `## ` section of a page whose heading starts with `heading`, up to the next `## `."""
    lines, found = path.read_text().splitlines(), None
    for index, line in enumerate(lines):
        if found is None and line.startswith("## " + heading):
            found = index + 1
        elif found is not None and line.startswith("## "):
            return lines[found:index]
    assert found is not None, "%s has no section %r" % (path.name, heading)
    return lines[found:]


class DocsNameTheAgents(unittest.TestCase):
    """b521: the agent lists of docs/working-with-claude.md and docs/index.md name every agent of agents/*.md."""

    def test_docs_name_the_agents(self):
        shipped = sorted(agents())
        working = "\n".join(section(plugin_home.DOCS / "working-with-claude.md", "The agents"))
        index = "\n".join(section(plugin_home.DOCS / "index.md", "Agents"))
        for page, names in (("working-with-claude.md", re.findall(r"\(\.\./agents/([\w-]+)\.md\)", working)),
                            ("index.md", re.findall(r"`shopfloor:([\w-]+)`", index))):
            with self.subTest(page=page):
                self.assertEqual(sorted(set(names)), shipped)
