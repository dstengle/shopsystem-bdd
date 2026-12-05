"""The world release/publish.py is tested in: a shop repository whose context folder shopfloor/ holds plugin/ with
its manifest and CHANGELOG.md, tagged releases on main (`World.release`), a local bare repository as the published
repository (`remote`), and a fake gh first on PATH that records each call with whether GH_TOKEN reached it and keeps
the releases it made as files (`calls`, `releases`). No network."""
import json
import os
import pathlib
import subprocess
import sys

RELEASE = pathlib.Path(__file__).resolve().parents[2] / "release"     # release/publish.py, run as its module
FAKE_GH = """#!%s
import json, os, pathlib, sys
home = pathlib.Path(os.environ["FAKE_GH_HOME"])
with open(home / "calls.jsonl", "a") as log:
    log.write(json.dumps({"args": sys.argv[1:], "token": "GH_TOKEN" in os.environ}) + "\\n")
releases = home / "releases"
releases.mkdir(exist_ok=True)
if sys.argv[1:3] == ["release", "view"]:
    sys.exit(0 if (releases / sys.argv[3]).exists() else 1)
if sys.argv[1:3] == ["release", "create"]:
    (releases / sys.argv[3]).write_text(sys.argv[sys.argv.index("--notes") + 1])
"""
IDENTITY = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com", "GIT_COMMITTER_NAME": "t",
            "GIT_COMMITTER_EMAIL": "t@example.com"}


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True, text=True,
                          env={**os.environ, **IDENTITY}).stdout.strip()


def changelog(versions):
    sections = "".join("## %s: release %s\n\n- What %s changed.\n\n" % (v, v, v) for v in reversed(versions))
    return "# Changelog\n\nNewest first.\n\n## Unreleased\n\n" + sections


class World:
    def __init__(self, tmp):
        self.tmp = tmp
        self.root = tmp / "shop"
        self.context = self.root / "shopfloor"
        self.plugin = self.context / "plugin"
        self.remote = tmp / "published.git"
        self.gh_home = tmp / "gh"
        (self.plugin / ".claude-plugin").mkdir(parents=True)
        (self.context / "spec.md").write_text("not published\n")
        (self.plugin / "README.md").write_text("the plugin\n")
        git(tmp, "init", "-q", "-b", "main", str(self.root))
        git(tmp, "init", "-q", "--bare", str(self.remote))
        bin_dir = tmp / "bin"
        bin_dir.mkdir()
        (bin_dir / "gh").write_text(FAKE_GH % sys.executable)
        (bin_dir / "gh").chmod(0o755)
        self.gh_home.mkdir()
        self.env = {**os.environ, **IDENTITY, "PATH": "%s:%s" % (bin_dir, os.environ["PATH"]),
                    "FAKE_GH_HOME": str(self.gh_home), "GH_TOKEN": "a-token"}
        self.versions = []

    def commit(self, version, message="release"):
        """The plugin at `version`: its manifest says it and its CHANGELOG has a section for each release so far."""
        (self.plugin / ".claude-plugin" / "plugin.json").write_text(json.dumps({"name": "p", "version": version}))
        (self.plugin / "CHANGELOG.md").write_text(changelog(self.versions + [version]))
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "%s %s" % (message, version))

    def release(self, version, tag=None):
        """A release of `version` committed on main and tagged v<version> (or `tag`)."""
        self.commit(version)
        self.versions.append(version)
        git(self.root, "tag", "-a", tag or "v" + version, "-m", "v" + version)

    def publish(self, *args):
        """release/publish.py run in the context folder against the bare remote and repo o/shopfloor, as the module
        `publish` of the release folder: the program of the shop's own release, no shop program for shop_run."""
        return subprocess.run([sys.executable, "-m", "publish", *args, "--remote", str(self.remote),
                               "--repo", "o/shopfloor"], cwd=self.context, capture_output=True, text=True,
                              env={**self.env, "PYTHONPATH": str(RELEASE)})

    def remote_refs(self):
        """Each ref of the published repository with the commit it names (a tag peeled)."""
        out = git(self.tmp, "ls-remote", str(self.remote))
        return dict(reversed(line.split("\t")) for line in out.splitlines())

    def calls(self):
        log = self.gh_home / "calls.jsonl"
        return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []

    def releases(self):
        folder = self.gh_home / "releases"
        return {p.name: p.read_text() for p in folder.iterdir()} if folder.exists() else {}


def outcome(result):
    """The one line of what the script printed that begins `outcome:`."""
    lines = [line for line in result.stdout.splitlines() if line.startswith("outcome:")]
    assert len(lines) == 1, (result.stdout, result.stderr)
    return lines[0]
