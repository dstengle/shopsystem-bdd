"""The old command lines of an upgrade (b632, upgrades#r61; decision 0132), planned on an upgrade from a release
before 0.45.0 (`RENAMED`), the first whose commands run as `shop <name>`; an upgrade from it or later plans none, so a
page that tells history stays as it is (b966, upgrades#r62): in a consumer's
instructions files, and no other file (the hooks of `.claude/settings.json`, `CLAUDE.md`, `.shop/delivery.toml`'s
`[batch] tests` and `[review] checks`, the pages under `docs/`), each command that runs `work`, `spec`, `model`,
`measure`, `migrate`, `tools` or `features` by its old name rewritten to `shop <name>` (`model`, spec's alias, to
`shop spec`), in the upgrade's one commit. A command is a name in a command's place followed by a subcommand
of `shop <name>` (after the options of the name that take a value): at the start of a shell command (a hook's or a
setting's string, a line of a shell fence, an inline code span) or after `&&`, `||`, `;`, `|`, `(` or `$(`; or the
plugin's script `${CLAUDE_PLUGIN_ROOT}/scripts/<name>`. In a shell fence that has a `$ ` prompt the commands are the
prompt's lines and the lines their backslash continues; the others are what a command printed, and left alone, as is
a name that is only mentioned (in prose, alone in a code span, a path such as `spec/`) or followed by no subcommand
(`work run`). A line already of `shop` is no command of the old name, so the rewrite is idempotent."""
import functools
import re
import subprocess

from adapter_cli_check import read_program
from plumbing import layout, plugin_home

from upgrades.migrate_upgrade_ids import Changes

RENAMED = "0.45.0"     # the release that renamed the commands
NAMES = ("work", "spec", "model", "measure", "migrate", "tools", "features")
SETTINGS, CLAUDE = ".claude/settings.json", "CLAUDE.md"
_NAME = "(%s)" % "|".join(NAMES)
_OPTION = r"""--(?:root|dir|python)(?:=|[ \t]+)(?:\\?"[^"]*"|'[^']*'|[^\s"';|&()]+)"""     # those before a subcommand
_FIRST = r"""(?=(?:[ \t]+%s)*[ \t]+([a-z][\w-]*)(?=$|[\s;|&()<>"'\\]))""" % _OPTION      # the subcommand
BARE = re.compile(r"(^|&&|\|\||[;|(]|\$\()(\s*)" + _NAME + _FIRST, re.MULTILINE)
SCRIPT = re.compile(r"(\$\{?CLAUDE_PLUGIN_ROOT\}?/scripts/)" + _NAME + r"(\\?[\"']?)" + _FIRST, re.MULTILINE)
PROMPT = re.compile(r"^(\s*\$\s+)(.*)$", re.DOTALL)
SHELLS = ("", "console", "bash", "sh", "shell", "zsh", "terminal")
FENCE = re.compile(r"^\s*(```+|~~~+)\s*([\w-]*)")
SPAN = re.compile(r"(`+)(?!`)(.+?)(?<!`)\1(?!`)")
STRING = re.compile(r'"((?:[^"\\]|\\.)*)"')
COMMAND = re.compile(r'("command"\s*:\s*)"((?:[^"\\]|\\.)*)"')


def _command(name):
    return "spec" if name == "model" else name


@functools.cache
def subcommands(command):
    """The subcommands of `shop <command>`, read off its program."""
    return {words.split()[0] for words in read_program(plugin_home.script(command))}


def shell(text):
    """A shell command with each old command run as `shop <name>`."""
    def rewritten(m, old, new):
        return new % _command(old) if m.group(4) in subcommands(_command(old)) else m.group(0)

    text = BARE.sub(lambda m: rewritten(m, m.group(3), m.group(1) + m.group(2) + "shop %s"), text)
    return SCRIPT.sub(lambda m: rewritten(m, m.group(2), m.group(1) + "shop" + m.group(3) + " %s"), text)


def settings(text):
    """`.claude/settings.json`: each hook's command string."""
    return COMMAND.sub(lambda m: '%s"%s"' % (m.group(1), shell(m.group(2))), text)


def delivery(text):
    """`.shop/delivery.toml`: the strings of `[batch] tests` and `[review] checks`, an array over lines among them."""
    out, table, open_array = [], None, False
    for line in text.splitlines(keepends=True):
        header = re.match(r"^\s*\[([^\]]+)\]\s*$", line)
        if header and not open_array:
            table = header.group(1).strip()
            out.append(line)
            continue
        key = re.match(r"^\s*(\w+)\s*=\s*(.*)$", line)
        if key and not open_array:
            ours = (table, key.group(1)) in (("batch", "tests"), ("review", "checks"))
            open_array = ours and key.group(2).lstrip().startswith("[") and "]" not in key.group(2)
            out.append(STRING.sub(lambda m: '"%s"' % shell(m.group(1)), line) if ours else line)
            continue
        if open_array:
            out.append(STRING.sub(lambda m: '"%s"' % shell(m.group(1)), line))
            open_array = "]" not in line
            continue
        out.append(line)
    return "".join(out)


def _fenced(lines):
    """The lines of a shell fence, each command rewritten: with a prompt, those of the prompt; without, each line."""
    if not any(PROMPT.match(line) for line in lines):
        return [shell(line) for line in lines]
    out, continued = [], False
    for line in lines:
        prompt = PROMPT.match(line)
        if prompt:
            out.append(prompt.group(1) + shell(prompt.group(2)))
        else:
            out.append(shell(line) if continued else line)
        continued = (bool(prompt) or continued) and line.rstrip("\r\n").endswith("\\")
    return out


def markdown(text):
    """`CLAUDE.md` and a page under `docs/`: the commands of each shell fence and each inline code span outside a
    fence; a fence of another language left alone."""
    out, fence, held = [], None, []
    for line in text.splitlines(keepends=True):
        opened = FENCE.match(line)
        if fence is None and opened:
            fence = (opened.group(1), opened.group(2).lower() in SHELLS)
            out.append(line)
        elif fence is not None and opened and opened.group(1).startswith(fence[0]) and not opened.group(2):
            out += (_fenced(held) if fence[1] else held) + [line]
            fence, held = None, []
        elif fence is not None:
            held.append(line)
        else:
            out.append(SPAN.sub(lambda m: m.group(1) + shell(m.group(2)) + m.group(1), line))
    return "".join(out + (_fenced(held) if fence and fence[1] else held))


def tracked(root):
    """The instructions files git tracks, each with its rewrite."""
    lay = layout.located(root)
    kept = lay.relative(lay.delivery)     # the delivery settings, where the context's layout keeps them (b1043)
    listed = subprocess.run(["git", "ls-files", "-z", "--", SETTINGS, CLAUDE, kept, "docs"], cwd=root,
                            capture_output=True, text=True, check=True).stdout.split("\0")
    rewrites = {SETTINGS: settings, CLAUDE: markdown, kept: delivery}
    for rel in listed:
        if rel in rewrites:
            yield rel, rewrites[rel]
        elif rel.startswith("docs/") and rel.endswith(".md"):
            yield rel, markdown


def plan(root):
    changes = Changes()
    changes.notes = []
    for rel, rewrite in tracked(root):
        path = root / rel
        if not path.is_file():
            continue
        with open(path, newline="") as handle:
            text = handle.read()
        new = rewrite(text)
        if new != text:
            changes.texts[rel] = new
            changes.notes.append("%s: its old command lines rewritten to shop <name>" % rel)
    return changes
