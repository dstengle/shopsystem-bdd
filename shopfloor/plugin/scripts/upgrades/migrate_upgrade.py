"""`migrate status` and `migrate upgrade` (migration-tools g14-g29): the repository's plugin version, the plugin's,
the upgrade steps between them, what a session is told at its start, and the upgrade, all of it in one commit or none
of it, with what a step leaves for a session to write printed and in the commit message."""
import json
import re
import subprocess
import sys
import types

import batch_plan
import spec_modules
from plumbing import layout, plugin_home, shop_files, shop_layout
from plumbing.migrate_write import check_moves, context_root, git, uncommitted

from upgrades import (
    migrate_upgrade_adapters,
    migrate_upgrade_answers,
    migrate_upgrade_cnl4,
    migrate_upgrade_codified,
    migrate_upgrade_commands,
    migrate_upgrade_conftest,
    migrate_upgrade_domain,
    migrate_upgrade_frames,
    migrate_upgrade_gates,
    migrate_upgrade_groups,
    migrate_upgrade_ids,
    migrate_upgrade_kinds,
    migrate_upgrade_links,
    migrate_upgrade_modules,
    migrate_upgrade_modules_folder,
    migrate_upgrade_notice,
    migrate_upgrade_origins,
    migrate_upgrade_simplified,
    migrate_upgrade_stricter,
    migrate_upgrade_values,
)

SCRIPTS = plugin_home.SCRIPTS
UNRECORDED = "0.23.1"
BATCH_KEEPS = "0.47.0"  # a batch opened before it, its branches with the old modules folder, does not survive an upgrade
BATCH = 500  # paths a `git add` stages at once: one process per batch, not one per file
STEPS = [("0.24.0", "work-items named by ids", "give every work-item the id w<n>", migrate_upgrade_ids),
         ("0.25.0", "answers, not rulings",
          "rename awaiting-ruling to awaiting-answer and `## Rulings` to `## Answers`", migrate_upgrade_answers),
         ("0.30.0", "codified requirements",
          ("write spec/restated.json, scaffold each uncodified capability's Behaviour as groups, delete @deprecated "
          "scenarios and write old references <cap>#r<n>@0.29"), migrate_upgrade_codified),
         ("0.31.0", "the workflow simplified",
          "freeze .shop/work/, move the live requests to .shop/requests/ and write the decisions index",
          migrate_upgrade_simplified),
         ("0.32.0", "verb frames",
          ("write each glossary entry's category as its part of speech and name each verb with no Frame:, each "
           "relational condition and each requirement that no longer parses"), migrate_upgrade_frames),
         ("0.33.0", "the controlled language 4",
          ("write each file's marker codified-2, import the CLI pack and give each verb its aspect where its lines "
           "decide it, and name by file and id each line that no longer parses and what else a session rewords"),
          migrate_upgrade_cnl4),
         ("0.34.0", "value kinds",
          ("name each attribute whose values are declared neither adjectives nor nouns and each line that says one of "
           "its values in the short form, by file and id"), migrate_upgrade_values),
         ("0.38.0", "the domain contract",
          ("scaffold the domain model, the vocabulary and the CLI contract from the glossary, the relations and the "
           "commands the lines run, import the request pack, and name by file and id each line a session rewords in "
           "the request's words"), migrate_upgrade_domain),
         ("0.45.0", migrate_upgrade_stricter.NAME,
          ("write the index file's Composition in the index form, and name each term whose Frame: v_t13 refuses, each "
           "vocabulary entry v_t22 refuses and each lifecycle transition v_m9 refuses, for a session to reword"),
          migrate_upgrade_stricter),
         ("0.46.0", migrate_upgrade_modules.NAME,
          ("name each part of the domain model a module in its files: each model file's id module/ and kind module or "
           "port, each vocabulary file's and capability's module:, the index file's Composition | module | kind | "
           "capabilities |, and .shop/modules.toml's files"), migrate_upgrade_modules),
         ("0.47.0", migrate_upgrade_kinds.NAME,
          "write the kind: of each design-decision, capability, vocabulary file and index file that says none",
          migrate_upgrade_kinds),
         ("0.47.0", migrate_upgrade_modules_folder.NAME,
          ("move each file of %s/ to %s/, write the new path in spec/index.md and in the comments of the "
           "contracts under spec/adapters/, and name each other file that mentions the old folder, for a session to reword")
          % (spec_modules.OLD, spec_modules.FOLDER), migrate_upgrade_modules_folder),
         *migrate_upgrade_adapters.STEPS,
         ("0.53.0", migrate_upgrade_gates.NAME, migrate_upgrade_gates.WHAT, migrate_upgrade_gates),
         ("0.86.0", migrate_upgrade_groups.NAME, migrate_upgrade_groups.WHAT, migrate_upgrade_groups),
         ("0.89.0", migrate_upgrade_links.NAME, migrate_upgrade_links.WHAT, migrate_upgrade_links),
         ("0.89.0", migrate_upgrade_origins.NAME, migrate_upgrade_origins.WHAT, migrate_upgrade_origins)]


def number(version):
    return tuple(int(part) for part in version.split("."))


def plugin_version():
    return json.loads(plugin_home.MANIFEST.read_text())["version"]


def repository_version(root):
    path = layout.located(root).plugin_version
    return path.read_text(encoding="utf-8").strip() if path.is_file() else UNRECORDED


def no_version(root):
    """What `.shop/plugin-version` holds when that is no version (dotted numbers), else None; no text is read
    of a file that is not UTF-8."""
    path = layout.located(root).plugin_version
    if not path.is_file():
        return None
    try:
        held = path.read_text(encoding="utf-8").strip()
    except UnicodeDecodeError:
        return "it is not UTF-8"
    return None if re.fullmatch(r"\d+(\.\d+)*", held) else ('it holds "%s"' % held if held else "it is empty")


def refusal(held, root):
    path = layout.located(root).relative(layout.located(root).plugin_version)
    return "%s holds no version: %s" % (path, held)


def pending(root):
    """The steps above the repository's version and not above the plugin's, oldest first (r20): "requirement groups"
    keyed 0.86.0, so no 0.85.x offers or runs it (r80, r81) and a repository of 0.85.x is offered it (r87)."""
    here, there = number(repository_version(root)), number(plugin_version())
    return [step for step in sorted(STEPS, key=lambda s: number(s[0])) if here < number(step[0]) <= there]


def step_line(step):
    return '%s "%s": %s' % (step[0], step[1], step[2])


def status(root):
    if held := no_version(root):
        print(refusal(held, root), file=sys.stderr)
        return 1
    print("the repository's plugin version: %s" % repository_version(root))
    print("the plugin's version: %s" % plugin_version())
    for step in pending(root):
        print("pending upgrade step " + step_line(step))
    return 0


def session_text(root):
    """What a session is told at its start (r22-r24, r28, r65, r66): with no .shop/, the next step; else behind or ahead."""
    if not layout.located(root).shop.is_dir():
        return ("This repository is not set up for the shopfloor plugin. Tell the person the next step: say \"Set up "
                "this repository for the plugin\" to have this session set it up, or type /tutorial for the tutorial.\n")
    if held := no_version(root):
        return "Tell the person that %s.\n" % refusal(held, root)
    here, there = repository_version(root), plugin_version()
    if number(here) > number(there):
        return ("This repository is on plugin version %s, above the plugin's %s: tell the person to update the plugin.\n"
                % (here, there))
    steps = pending(root)     # told what a query returns (r66)
    if not steps:
        return ""
    return migrate_upgrade_notice.offer(here, there, [step_line(s) for s in steps], SCRIPTS / "shop")


def apply(root, changes):
    """Make a step's changes: renames through a temporary name, so that a name another rename frees is no collision."""
    held = []
    for index, (old, new) in enumerate(changes.moves):
        temporary = "%s.upgrading-%d" % (old, index)
        git(root, "mv", old, temporary)
        held.append((temporary, new))
    for temporary, new in held:
        (root / new).parent.mkdir(parents=True, exist_ok=True)     # a request moved to .shop/requests/ (0.31.0)
        git(root, "mv", temporary, new)
    for folder in {(root / old).parent for old, _ in changes.moves}:     # a folder all of whose files moved (0.47.0)
        if folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
    for rel, text in changes.texts.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)     # the domain model's and the vocabulary's folders (0.38.0)
        with open(root / rel, "w", newline="") as handle:
            handle.write(text)
    paths = list(changes.texts)
    for start in range(0, len(paths), BATCH):
        git(root, "add", "-f", "--", *paths[start:start + BATCH])


def move_failures(root, changes):
    """What migrate run's check of moves names for a step's changes: a rename onto a file, two onto one."""
    checked = types.SimpleNamespace(root=root, layout=layout.located(root), moves=dict(changes.moves),
                                    texts=changes.texts, created={}, failures=[])
    # two sources to one destination cannot sit in a dict: count them first
    seen = {}
    for old, new in changes.moves:
        seen.setdefault(new, []).append(old)
    checked.failures += ["could not move both %s to %s" % (" and ".join(s), n) for n, s in seen.items() if len(s) > 1]
    check_moves(checked)
    return list(dict.fromkeys(checked.failures))


def identity(root):
    """Whether git has an author and a committer to commit the upgrade with (plan-9 review M1)."""
    return all(subprocess.run(["git", "var", var], cwd=root, capture_output=True).returncode == 0
               for var in ("GIT_AUTHOR_IDENT", "GIT_COMMITTER_IDENT"))


def open_batch(root):
    """What a repository before 0.47.0 is told of its open batch, else None: the batch, its status and its ways out
    (r64). The status alone is read, so a plan that does not read whole neither hides an open batch nor is a bar."""
    if number(repository_version(root)) >= number(BATCH_KEEPS):
        return None
    plans = {"batch-" + plan.parent.name: plan for plan in batch_plan.folder(root).glob("*/plan.md")
             if plan.is_file()}
    for name in sorted(filter(batch_plan.is_batch, plans), key=batch_plan.number):
        status = shop_files.frontmatter(plans[name].read_text(encoding="utf-8", errors="replace"))[0].get("status")
        if status == "awaiting-merge":
            return "%s is %s: merge it and run shop work batch merged %s first" % (name, status, name)
        if status in batch_plan.OPEN:
            return ("%s is %s: finish it with plugin release %s, the one this repository is on, or run shop work batch "
                    "abandon %s and start it again after the upgrade") % (name, status, repository_version(root), name)
    return None


def upgrade(root):
    try:  # U20: it commits by itself, not through shop_files.committed, so it refuses a task's branch before any step
        shop_files.refuse_task_branch(root)
    except shop_files.Refused as refused:
        print("migrate changed nothing; %s" % refused, file=sys.stderr)
        return 1
    held = no_version(root)
    if held:
        print("migrate changed nothing; " + refusal(held, root), file=sys.stderr)
        return 1
    changed = uncommitted(root)
    if changed:
        print("migrate changed nothing; it could not start from a tree with an uncommitted change: " + ", ".join(changed),
              file=sys.stderr)
        return 1
    steps = pending(root)
    if not steps and number(repository_version(root)) >= number(plugin_version()):
        print("no upgrade step is pending")
        return 0
    held = open_batch(root)
    if held:
        print("migrate changed nothing; " + held, file=sys.stderr)
        return 1
    if not identity(root):
        print('migrate changed nothing; git has no identity to commit with: set one with git config user.name "…" '
              'and git config user.email "…"', file=sys.stderr)
        return 1
    before, refused, notes = repository_version(root), [], []
    try:
        for step in steps:  # oldest first, each planned from the tree the steps before it left (r20)
            changes = step[3].plan(root)
            refused = list(dict.fromkeys(changes.failures + move_failures(root, changes)))
            if refused:
                break
            apply(root, changes)
            notes += getattr(changes, "notes", [])
        if refused:
            subprocess.run(["git", "reset", "-q", "--hard", "HEAD"], cwd=root, capture_output=True)
            subprocess.run(["git", "clean", "-fdq"], cwd=root, capture_output=True)
            print("migrate changed nothing; it could not make every change:\n" + "\n".join(refused), file=sys.stderr)
            return 1
        planned = [migrate_upgrade_conftest]   # on every upgrade, of no release (b423)
        if number(before) < number(migrate_upgrade_commands.RENAMED):   # a later page's old command tells history (b966)
            planned.append(migrate_upgrade_commands)
        for each in planned:
            changes = each.plan(root)
            apply(root, changes)
            notes += changes.notes
        if any(step[3] is migrate_upgrade_simplified for step in steps):
            notes = [note for note in notes if not migrate_upgrade_simplified.superseded(note)]
        lay = layout.located(root)   # staged where it is written: the context's layout's path (b1025)
        lay.plugin_version.write_text(plugin_version() + "\n")
        git(root, "add", "-f", "--", lay.relative(lay.plugin_version))
        message = ("migrate upgrade: %s to %s\n\n%s" % (
            before, plugin_version(), "\n".join(["upgrade step " + step_line(s) for s in steps] + notes))).rstrip()
        # on stdin: the notes of a large spec are over Linux's 128 KB limit for one argument
        subprocess.run(["git", "commit", "-q", "-F", "-"], cwd=root, input=message, capture_output=True, text=True,
                       check=True)
    except Exception as error:  # noqa: BLE001 -- any failure of a step puts every change back (r15, r20)
        subprocess.run(["git", "reset", "-q", "--hard", "HEAD"], cwd=root, capture_output=True)
        subprocess.run(["git", "clean", "-fdq"], cwd=root, capture_output=True)
        print("migrate put the repository back as it was; it could not make every change: %s"
              % (getattr(error, "stderr", None) or error), file=sys.stderr)
        return 1
    shop_files.pushed(root)   # U4: after the try, so a push git refuses keeps the upgrade's commit
    # r84: behind the plugin with no step between, only the version recorded (and the conftest)
    print("upgraded to %s: %s" % (plugin_version(), ", ".join(s[1] for s in steps)) if steps
          else "no upgrade step is pending")
    for note in notes:
        print(note)
    return 0


def run(command, hook=False):
    """`migrate status` (with `hook`, the session's text, always exit 0) or `migrate upgrade`."""
    here = layout.start_folder()
    root = context_root(here)
    if root is None:
        if hook:
            return 0
        print("migrate could not find a git repository at %s" % here, file=sys.stderr)
        return 1
    if hook:
        sys.stdout.write(session_text(shop_layout.recorded(root)))     # a shop folder: its record context's (b1020)
        return 0
    return {"status": status, "upgrade": upgrade}[command](root)
