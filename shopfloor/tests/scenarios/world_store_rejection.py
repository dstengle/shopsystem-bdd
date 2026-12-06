"""The shared store's rejection in the scenarios (items r120, r121, b1177), beside world_store.py: the rejection
`work` names is what its run printed after `not pushed: <remote>: `, up to a remedy it adds; the store has that
rejection when it holds the store's own words, the pre-receive hook's message of a store that takes no push, git's
`fetch first` of a store that holds a kept change this repository does not. A store holds a kept change as a commit
written into it directly, past its hook, once the repository is in git; this repository does not hold it by
construction. Each a `local` of its template, passing on any other step."""
import os
import re
import subprocess
import sys

W = sys.modules["shop_work_queue_world"]
STORE = sys.modules[next(n for n, m in list(sys.modules.items())
                         if getattr(m, "__file__", None) and m.__file__.endswith("/world_store.py"))]
FETCH_FIRST = "fetch first"


def _hook_words():
    remote = next(m for m in list(sys.modules.values())
                  if getattr(m, "__file__", None) and m.__file__.endswith("/backlog_handlers_remote.py"))
    return re.search(r"echo '([^']+)'", remote.PRE_RECEIVE["unpushable"]).group(1)


def _written_into(bare, name):
    """A commit of an empty tree written onto the bare repository's `main`, no hook run."""
    env = dict(os.environ, **{k: "store" for k in ("GIT_AUTHOR_NAME", "GIT_COMMITTER_NAME")},
               **{k: "store@example.com" for k in ("GIT_AUTHOR_EMAIL", "GIT_COMMITTER_EMAIL")})

    def run(*args, stdin=None):
        return subprocess.run(["git", *args], cwd=bare, input=stdin, env=env, capture_output=True, text=True,
                              check=True).stdout.strip()
    tree = run("mktree", stdin="")
    commit = run("commit-tree", tree, "-m", "the kept change %s" % name)
    run("update-ref", "refs/heads/main", commit)


@W.local("GivenDoesNot")
def repository_lacks(step):
    if step.subject != "this repository" or step.term not in ("hold", "holds"):
        return False


@W.local("GivenDoes")
def store_holds(step):
    if step.subject != "this shared store" or step.term not in ("hold", "holds"):
        return False
    name = step.names[-1]
    step.context["store says"] = FETCH_FIRST

    def written(step):
        url = W.git(step.repo, "remote", "get-url", STORE.SHARED).strip()
        _written_into(url, name)
    step.context.setdefault("before_run", []).append(written)


def _rejection(step):
    done = step.context["result"]
    found = re.search(r"^not pushed: %s: (.*)$" % re.escape(STORE.SHARED), done.stderr, re.MULTILINE)
    assert found, (step.text, done.stderr)
    return found.group(1).split("; pull first", 1)[0].strip()


@W.local("ThenDoes")
def names_rejection(step):
    if step.term != "name" or len(step.nps) != 1 or not step.nps[0].startswith("the rejection "):
        return False
    rejection = _rejection(step)
    assert rejection, (step.text, step.context["result"].stderr)
    step.context.setdefault("rejections", {})[step.names[-1]] = rejection


@W.local("ThenDoes")
def store_has_rejection(step):
    if step.subject != "this shared store" or step.term not in ("have", "has") or not step.nps[-1].startswith("the rejection "):
        return False
    rejection = step.context.get("rejections", {}).get(step.names[-1])
    assert rejection, ("no rejection named before", step.text)
    words = step.context.get("store says") or _hook_words()
    assert words in rejection, (step.text, words, rejection)
