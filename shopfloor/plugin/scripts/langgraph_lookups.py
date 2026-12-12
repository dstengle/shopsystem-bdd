"""The read-only shell lookups of a graph `spec compile --target langgraph` writes, kept read-only (graph-runner r28,
decision 0199, i1461): a node whose grants allow `Bash(sed -n:*)` runs its plugin agent with a guard named `sed` first
on its PATH (`guarded`), which denies a call that writes, moves or deletes a file or runs a command, sed's in-place
option (-i, --in-place), a script file it cannot read (-f, --file), an option it does not know, and a script holding a
w, W or e command or an s command's w or e flag (`sed_writes`, `sed_script_writes`), and runs the sed found on the
PATH before it with the call's own words otherwise. The grant matches the words of a call, so it cannot tell a w
command from a p; the guard reads the script. Embedded in the graph's source before langgraph_nodes' by
langgraph_source; the guard's own source is these two functions' and QUIET's (`GUARD`), so the check is written once.

A grant gives an agent no tool its definition does not declare: one that declares no Bash, as pr-reviewer, which has no
shell in the batch workflow, is given its definition again for the run with Bash added, which its grants narrow to the
lookups (`defined`, i1469); one held to a reply schema, with the tool the schema is held by (i1495)."""
import inspect
import json
import os
import shutil
import sys
import tempfile

SLICE = "Bash(sed -n:*)"     # the read-only grant a call can write a file with
LOOKUPS = {"Bash(grep:*)": "grep", SLICE: "sed -n", "Bash(head:*)": "head"}     # each read-only shell grant, its name
NARROWED = ("\n\nIn this run you also have Bash, for the read-only lookups %s alone, whatever is said above of a shell: "
            "every other shell command is denied.\n")
GUARDED = {}     # the folder of the guard, written once a run
QUIET = ("quiet", "silent", "regexp-extended", "separate", "unbuffered", "null-data", "zero-terminated", "posix",
         "debug", "sandbox", "follow-symlinks", "binary", "help", "version")     # sed's long options that write nothing
GUARD = """#!%s
import os, sys
QUIET = %r
%s
%s
why = sed_writes(sys.argv[1:])
if why:
    print("sed: denied: a read-only lookup writes no file, and this call holds %%s (decision 0199)" %% why,
          file=sys.stderr)
    sys.exit(2)
os.execv(%r, [%r] + sys.argv[1:])
"""


def sed_script_writes(script):
    """What in a sed script writes a file or runs a command, as words (`the w command`), else None: a w, W or e
    command, an s command's w or e flag; a command it does not know, which it cannot read, too. Addresses, regular
    expressions, labels and text are passed over."""
    n, i = len(script), 0

    def past(i, chars):
        while i < n and script[i] in chars:
            i += 1
        return i

    def delimited(i):     # script[i] the delimiter: the index after its closing one, escapes passed over
        d, i = script[i] if i < n else "", i + 1
        while i < n and script[i] != d:
            i += 2 if script[i] == "\\" else 1
        return i + 1

    def line_end(i, ends="\n"):
        while i < n and script[i] not in ends:
            i += 2 if script[i] == "\\" else 1
        return i

    while i < n:
        i = past(i, " \t\n;")
        if i >= n:
            return None
        for _ in range(2):     # an address, then a second after a comma
            c = script[i] if i < n else ""
            if c.isdigit() or c in "+~":
                i = past(i, "0123456789+~")
            elif c == "$":
                i += 1
            elif c in "/\\":
                i = past(delimited(i + (c == "\\")), "IM")
            else:
                break
            i = past(i, " \t")
            if i < n and script[i] == ",":
                i = past(i + 1, " \t")
                continue
            break
        i = past(i, " \t!")
        if i >= n:
            return None
        c, i = script[i], i + 1
        if c in "wWe":
            return "the %s command" % c
        if c in "sy":
            i = delimited(delimited(i) - 1)
            if c == "s":
                flags = script[i:line_end(i, ";\n}#")]
                found = [f for f in "we" if f in flags]
                if found:
                    return "the s command's %s flag" % found[0]
                i += len(flags)
        elif c in "aicrR#":
            i = line_end(i)
        elif c in "btTv:":
            i = line_end(i, ";\n}")
        elif c in "lLqQ":
            i = past(past(i, " \t"), "0123456789")
        elif c not in "{}=dDgGhHnNpPxzF":
            return "the %s command, which it does not know" % c
    return None


def sed_writes(args):
    """What in a call of sed with the words `args` writes a file or runs a command, as words, else None: its in-place
    option, a script file, an option it does not know, or what its scripts hold (`sed_script_writes`), each -e's,
    else its first word that is no option's."""
    scripts, words, k, ended = [], [], 0, False
    while k < len(args):
        a, k = args[k], k + 1
        if ended or a == "-" or not a.startswith("-"):
            words.append(a)
        elif a == "--":
            ended = True
        elif a.startswith("--"):
            name, eq, value = a[2:].partition("=")
            if name in ("expression", "line-length") and not eq:
                value, k = (args[k] if k < len(args) else ""), k + 1
            if name == "expression":
                scripts.append(value)
            elif name not in QUIET and name != "line-length":
                return "the option --%s" % name
        else:
            for j, c in enumerate(a[1:], 2):
                if c in "nErsuz":
                    continue
                if c not in "el":
                    return "the option -%s" % c
                value = a[j:]
                if not value:
                    value, k = (args[k] if k < len(args) else ""), k + 1
                if c == "e":
                    scripts.append(value)
                break
    for script in scripts or words[:1]:
        why = sed_script_writes(script)
        if why:
            return why
    return None


def defined(agent, grants, plugin, more=()):
    """The words that give the plugin agent `agent` the Bash its node's read-only lookups need and each tool of `more`
    (the one its reply schema is held by), where its definition in the folder `plugin` declares its tools and leaves one
    of them out: `--agents` with that definition, its own description, model and prompt, what it lacks added to its
    tools and, with Bash, the lookups named as its only shell (`NARROWED`). It is given no Bash where its grants hold no
    such lookup or any other Bash. None where it lacks nothing or has no such definition: the file is never changed."""
    shell = [t for t in (grants or {}).get("allowed tools") or [] if t.split("(")[0] == "Bash"]
    path = os.path.join(plugin, "agents", agent + ".md")
    wanted = (["Bash"] if shell and set(shell) <= set(LOOKUPS) else []) + list(more)
    if not wanted or not os.path.isfile(path):
        return []
    with open(path, encoding="utf-8") as f:
        _, head, body = f.read().split("---\n", 2)
    held = {k: v.strip() for k, _, v in (x.partition(":") for x in head.splitlines())}
    tools = [t.strip() for t in held.get("tools", "").split(",") if t.strip()]
    added = [t for t in wanted if t not in tools]
    if not tools or not added:
        return []
    narrowed = NARROWED % ", ".join(LOOKUPS[t] for t in shell) if "Bash" in added else ""
    given = {"description": held.get("description", agent), "tools": tools + added, "prompt": body.strip() + narrowed}
    if held.get("model"):
        given["model"] = held["model"]
    return ["--agents", json.dumps({agent: given})]


def guarded(grants, path):
    """The PATH a plugin agent runs with: `path`, with the folder of the sed guard first where its node's grants
    allow sed -n (`SLICE`) and `path` holds a sed, the guard written there once a run; `path` as it is otherwise."""
    if SLICE not in ((grants or {}).get("allowed tools") or []):
        return path
    real = shutil.which("sed", path=path)
    if not real:
        return path
    if real not in GUARDED:
        folder = tempfile.mkdtemp(prefix="read-only-")
        guard = os.path.join(folder, "sed")
        with open(guard, "w", encoding="utf-8") as f:
            f.write(GUARD % (sys.executable, QUIET, inspect.getsource(sed_script_writes), inspect.getsource(sed_writes),
                             real, real))
        os.chmod(guard, 0o755)
        GUARDED[real] = folder
    return os.pathsep.join(x for x in (GUARDED[real], path) if x)
