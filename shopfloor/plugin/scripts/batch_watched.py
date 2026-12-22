"""The context checks of a shop run as a batch is submitted (reviews r48, r49, r51-r54, i1840, i1847): a bounded context says in its own
settings file which paths of the shop's other contexts its tests check, and what runs those tests
(`[context_checks.<name>]`, its `watches` a list of folders or file globs under the top level of the repository, its
`tests` a command run from its context folder), so that a batch of another context that breaks them is refused before
it merges.

`tested` runs the batch's own tests, then, of each context the shop file lists, each context check that watches a file
the batch's branch changes since it left its base; both the shop file and the settings are read in the batch's
workspace, where the tests they name are. With no such file changed nothing more is run. The run is one of the batch's
test runs (batch_timings, with its `context` and `tests`), and a test that breaks in it is kept as a test failure
(batch_failures), named from the top level of the repository. The tests that broke are run again once, alone
(batch_alone), as the batch's own are: where they all pass then, the check holds, and `tested` gives them after the
batch's own that succeeded alone; else those that failed again alone are refused, every one where that run names none.

A check that breaks refuses the submit with the `breaking scenario` reason, its names one group a check, in this order:
`context name:<name>`, each watched `file:<path>` the batch changes, each `test:<path>::<test>` that broke and each
one's `failure:<text>`; `groups` reads them back for the routing (batch_route_watched). Where the batch's own tests
break too, their refusal comes first, with its own names. A check that fails naming no test did not run: refused with
no reason, for the setting is to be mended, not the batch. The tests that broke are kept under `<batch>.watched`
(batch_rerun) until a submit in which none does, so that a fix made after a review cites its item (batch_fix)."""
import shlex

import batch_alone
import batch_command
import batch_failures
import batch_reach
import batch_rerun
import batch_timings
import delivery_settings
import outcome_read
import spec_unbuilt
from batch_git import delivery, git
from plumbing import layout, shop_layout
from plumbing.shop_files import Refused

BREAKING = "breaking scenario"
TABLE = delivery_settings.CONTEXT_CHECKS
LAST = 20           # the lines of a check's output a refusal gives


def checks(tree):
    """[(context name, its context folder, the check)] of every context check of the shop whose shop file is at the top
    level of the workspace `tree`; one out of its form refused, naming the setting."""
    top, found = layout.top_level(tree), []
    for name, folder in (shop_layout.listed(top) if top is not None else {}).items():
        held = delivery(folder).get(TABLE, {}) if folder.is_dir() else {}
        for key, check in held.items() if isinstance(held, dict) else ():
            if not delivery_settings.is_context_check(check):
                raise Refused("{names} of the bounded context %s is not %s" % (name, delivery_settings.CONTEXT_CHECK),
                              names=["setting:%s.%s" % (TABLE, key)])
            found.append((name, folder, check))
    return found


def _changed(tree, base, watches):
    """The files under `watches`, folders or globs from the top level, that the branch of `tree` changes since it left
    `base`, a file moved away among them."""
    return git(tree, "-c", "core.quotepath=off", "diff", "--name-only", "--no-renames", "%s...HEAD" % base, "--",
               *(":(top,glob)%s" % w for w in watches)).stdout.splitlines()


def touched(root, batch, task):
    """The files, from the top level, that the kept changes of `task` citing its item touch."""
    return set(git(root, "-c", "core.quotepath=off", "log", "--format=", "--name-only", "--no-renames",
                   "--grep=^Item: %s$" % task.item, "%s..%s" % (batch.forked_from, task.branch)).stdout.splitlines())


def _run(root, tree, batch, name, folder, check):
    """(the command as said, its completed run, the run alone of the tests that broke in it, else None, the prefix of
    its tests' names) of the check's tests in its context folder `folder` of the workspace."""
    place = folder.relative_to(layout.top_level(tree))
    words = shlex.split(check["tests"])
    ran, env = batch_command.read(words, folder, layout.top_level(root) / place, root)     # its own environment first
    for ours in (spec_unbuilt.NONSTRICT, batch_reach.ENV):     # what a run of this context's own tests is told
        env.pop(ours, None)
    env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
    prefix = "%s/" % place.as_posix() if place.parts else ""

    def runs(within):
        def run(args, more=None):
            return batch_command.said(words, ran), batch_command.run(ran + list(args), folder, {**within, **(more or {})})
        return batch_failures.watched(root, folder, run, prefix=prefix)(())
    with batch_timings.timed(root, batch.name, "review") as kept:
        kept.update(context=name, tests=check["tests"], passed=False)
        (command, done), again = runs(env), None
        batch_failures.keep(root, folder, (batch.name, "submit"), done, prefix=prefix)     # before they pass alone
        ids = [] if outcome_read.holds(done) else batch_rerun.failed(done.stdout + done.stderr)
        if ids:
            again = runs(batch_alone.environment(env, ids))[1]
        kept["passed"] = outcome_read.holds(again or done)
    return command, done, again, prefix


def _broken(root, tree, batch, command):
    """([(what broke in one line, what is said of it, its names, its tests)] of each check that breaks, the tests that
    broke and succeeded alone of the checks that hold so)."""
    found, alone = [], []
    for name, folder, check in checks(tree):
        files = _changed(tree, batch.base, check["watches"])
        if not files:
            continue
        ran, done, again, prefix = _run(root, tree, batch, name, folder, check)
        if outcome_read.holds(done):
            continue
        output = done.stdout + done.stderr
        ids = batch_rerun.failed(output)
        said = "the tests `%s` of the bounded context %s failed in %s (%s), over %s:\n%s" % (
            ran, name, folder, outcome_read.why(done), ", ".join(files), "\n".join(output.splitlines()[-LAST:]))
        if not ids:
            raise Refused("%s: %s: the context check of %s names no test that broke: %s" % (
                command, batch.name, name, said))
        if outcome_read.holds(again):
            alone += [prefix + i for i in ids]
            continue
        named, failures = batch_rerun.breaking_alone(done, again)
        tests = [prefix + n.partition(":")[2] for n in named if n.startswith("scenario:")]
        found.append(("%s breaks %s" % (name, ", ".join(tests)), said + failures,
                      ["context name:%s" % name] + ["file:%s" % f for f in files] + ["test:%s" % t for t in tests]
                      + [n for n in named if n.startswith("failure:")], tests))
    return found, alone


def _key(batch):
    return "%s.watched" % batch.name


def kept(root, batch):
    """The tests of context checks that broke in the batch's last submit that ran its tests."""
    return batch_rerun.kept(root, _key(batch))


def tested(root, tree, batch, command, own):
    """The tests that succeeded alone: those `own()`, the run of the batch's own tests, gives, then the context checks',
    once every check that watches a file the batch changes holds; refused as the module says."""
    try:
        passed, refused = own(), None
    except Refused as why:
        passed, refused = None, why
    try:
        broke, alone = _broken(root, tree, batch, command)
    except Refused:
        if refused is not None:
            raise refused from None
        raise
    batch_rerun.keep(root, _key(batch), [t for _, _, _, tests in broke for t in tests])
    if not broke:
        if refused is not None:
            raise refused
        return passed + alone
    text = "%s: %s: %s: %s\n%s" % (command, batch.name, BREAKING, "; ".join(b[0] for b in broke),
                                   "\n\n".join(b[1] for b in broke))
    names = [n for b in broke for n in b[2]]
    if refused is not None:
        raise Refused("%s\n\n%s" % (refused, text), reason=BREAKING, names=refused.names + names)
    raise Refused(text, reason=BREAKING, names=names)


def groups(names):
    """[{"file", "test", "failure"}] of each context check a refusal's `names` give, in their order; none where a
    scenario of the batch's own tests broke."""
    found = []
    for kind, _, value in (n.partition(":") for n in names):
        if kind == "scenario":
            return []
        if kind == "context name":
            found.append({"file": [], "test": [], "failure": []})
        elif found and kind in found[-1]:
            found[-1][kind].append(value)
    return found
