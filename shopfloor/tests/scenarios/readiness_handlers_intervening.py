"""items' item readied while another request changes it (r169, r170; i1685): `an intervening change i2` that `touches
the item i1` is a note another request commits to the item's file once the readiness bar has checked it and before
`work ready` keeps the item, made by a sitecustomize on the run's PYTHONPATH that wraps `readiness_bar.check`; the Then
that `work` keeps the intervening change i2: the change was made, and the item's file at the run's end holds it."""
import os
import sys

F, W, B = (sys.modules[n] for n in ("shop_world_four", "shop_work_queue_world", "shop_backlog_world"))
R = sys.modules["shop_readiness_world"]
four = F.four
NOTE = "A note the intervening change %s committed while the bar ran."
SITE = '''import importlib.abc, importlib.machinery, os, subprocess, sys
REPO, ITEM, NOTE, MARK = %r, %r, %r, %r


def intervene():
    if os.path.exists(MARK):
        return
    open(MARK, "w").close()
    with open(ITEM) as f:
        text = f.read()
    notes = "\\n## Notes\\n\\n"
    with open(ITEM, "w") as f:
        f.write(text.replace(notes, notes + NOTE + "\\n", 1) if notes in text else text + notes + NOTE + "\\n")
    subprocess.run(["git", "-C", REPO, "add", ITEM], check=True)
    subprocess.run(["git", "-C", REPO, "-c", "user.name=other", "-c", "user.email=other@ex.com", "commit", "-q", "-m",
                    "another request: the intervening change"], check=True)


class Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        if name != "readiness_bar":
            return None
        spec = importlib.machinery.PathFinder.find_spec(name, path)
        load = spec.loader.exec_module

        def exec_module(module):
            load(module)
            check = module.check

            def checked(*args, **kwargs):
                done = check(*args, **kwargs)
                intervene()
                return done
            module.check = checked
        spec.loader.exec_module = exec_module
        return spec


sys.meta_path.insert(0, Finder())
'''


def mine(step):
    """True when the step is of items' scenarios of r169 and r170."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    return requested.capability(step.request.node) == "items" and found is not None \
        and bool({"r169", "r170"} & set(found.tags))


@four("GivenK", "intervening change", "readiness")
def given_change(step):
    """`an intervening change i2`: what the Given that it touches an item makes."""
    if not mine(step):
        return False


@W.local("GivenDoes")
def given_touches(step):
    """`the intervening change i2 touches the item i1`: the change the run makes to the item's file, kept for the When."""
    if not mine(step) or not step.subject.startswith("the intervening change "):
        return False
    step.context["intervening"] = (step.names[0], step.names[1])


@four("WhenRuns", "`work ready`", "readiness")
def work_ready(step):
    """`work ready` run with the sitecustomize that commits the intervening change once the bar has checked the item."""
    if not mine(step) or "intervening" not in step.context:
        return False
    change, item = step.context["intervening"]
    site = step.request.getfixturevalue("tmp_path_factory").mktemp("intervening")
    step.context["mark"] = site / "made"
    (site / "sitecustomize.py").write_text(SITE % (str(step.repo), str(step.repo / B.item_rel(step.context, item)),
                                                   NOTE % change, str(site / "made")))
    held = os.environ.get("PYTHONPATH")
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(filter(None, [str(site), held])))
    B.run_work(step, "ready", B.ident(item), env=env, **R.NO_INPUT)


def keeps_change(step):
    """`work` keeps the intervening change i2: the run completed, the change was made while it ran, and the item's
    file at the run's end holds it. The request pack's keep is tried as each of requested's KEEPS in turn until one
    passes, so this check is each one's, and no looser handler of another passes it."""
    if not mine(step) or not step.nps[0].startswith("the intervening change "):
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    change, item = step.context["intervening"]
    assert step.context["mark"].exists(), "%s: no intervening change was made while the run went on" % step.text
    held = W.git(step.repo, "show", "HEAD:%s" % B.item_rel(step.context, item))
    assert NOTE % change in held, (step.text, held)


for verb in sys.modules["vocab"].vocab4.requested.KEEPS:
    four("ThenDoes", verb, "readiness")(keeps_change)
