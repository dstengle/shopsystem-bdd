"""What a batch's change is published through, checked before `work batch start` opens a batch (b394, batches r229,
r230): the shared store its branch is pushed to, the remote the base branch pushes to (its upstream's, else `origin`),
and the issue host its pull request is opened on, reached through gh (plumbing.batch_gh), whose access is denied when
gh is not at hand or `gh auth status` fails. Either missing refuses the opening before anything is written, naming
what is missing and the reason, so a new repository learns it at the start and not at `work batch review`; a shared
store that does not answer a read, or does not exist, refuses it too (`shared store unreachable`, r235)."""
from plumbing import batch_gh, shop_files
from plumbing.shop_files import Refused

COMMAND = "work batch start"


def check(root, base):
    """None when the batch can be published; else Refused naming the shared store or the issue host."""
    remote = shop_files.remote(root, base)
    if remote not in shop_files.git(root, "remote").split():
        raise Refused("%s: no shared store: this repository has no remote `%s` to push the batch's branch to; add one "
                      "(`git remote add %s <url>`) before opening a batch" % (COMMAND, remote, remote))
    silence = unanswered(root, remote)
    if silence:
        raise Refused("%s: shared store unreachable: the remote `%s` the batch's branch is pushed to does not answer "
                      "(%s); check its URL (`git remote -v`) and the network before opening a batch" % (
                          COMMAND, remote, silence))
    try:
        batch_gh.gh(root, "auth", "status", command=COMMAND)
    except Refused as refused:
        raise Refused("%s: issue host denying access: the issue host the batch's pull request is opened on cannot be "
                      "reached from this session (%s); log in to it (`gh auth login`) before opening a batch" % (
                          COMMAND, str(refused).split(": ", 1)[-1])) from None


DENIED = ("denied", "permission", "authentication", "username", "password", "403")


def unanswered(root, remote):
    """Why the remote does not answer a read (`git ls-remote`, bounded by the push's timeout, never prompting), else
    None: no answer in time, or git's not found (no such repository, an unknown host); a store that answers but denies
    access or would reject a push answers (batches r235)."""
    seconds = shop_files.push_timeout()
    done = shop_files.bounded(["git", "ls-remote", "-q", "--heads", remote], root, shop_files.push_env(root), seconds)
    if done is None:
        return "no answer after %d s" % seconds
    said = (done.stderr.strip() or done.stdout.strip()).splitlines()
    if done.returncode == 0 or any(word in line.lower() for line in said for word in DENIED):
        return None
    return said[0] if said else "exit %d" % done.returncode
