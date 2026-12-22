"""The front end (decision 0231): its own check, `npm run check` in web/, passes: the types, the lint, the tests, and the
build the same as the one kept in the plugin's web/. The locked packages are installed first when they are missing or
older than the lock file."""
import shutil
import subprocess

import pytest


def _npm(web, *args):
    done = subprocess.run(["npm", *args], cwd=web, capture_output=True, text=True)
    if done.returncode:
        pytest.fail("`npm %s` failed in %s:\n%s%s" % (" ".join(args), web, done.stdout, done.stderr), pytrace=False)


def _installed(web):
    """Whether the packages were installed, npm's own list of them written last, since the lock file changed."""
    listed = web / "node_modules" / ".package-lock.json"
    return listed.is_file() and listed.stat().st_mtime >= (web / "package-lock.json").stat().st_mtime


def test_the_front_end_passes_its_check(pytestconfig):
    if not (shutil.which("node") and shutil.which("npm")):
        pytest.fail("Node is not installed: the front end's check needs Node 26 with its npm on PATH", pytrace=False)
    web = pytestconfig.rootpath / "web"
    if not _installed(web):
        _npm(web, "ci", "--ignore-scripts")
    _npm(web, "run", "check")
