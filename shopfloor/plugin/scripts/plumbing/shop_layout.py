"""Where a shop keeps its bounded contexts (decision 0165, b1011, shop r18-r21): the shop file `shop.toml` of a shop
folder (the top level of a repository), which lists each bounded context of the shop by its name and its context
folder, relative to the shop folder (`[contexts]`, `<name> = "<folder>"`); the context folders of a shop folder
(`contexts`: every one its shop file lists, else the shop folder itself, its one context folder); and the refusal of
locating a context at a shop folder whose shop file lists a context folder while it holds no bounded context
(`refuse_bare`, which plumbing/layout's `located` asks); and the folder what is said at a shop folder is kept in, the
context folder of the record context its shop file names as its `record` (`recorded`, b1042). A shop file out of the
shop file form (TOML in UTF-8 whose optional `contexts` is a table of relative folders, and whose optional `record` is
a name, nothing else) is refused naming it. The pytest configuration of a context folder is named here too (`PYTEST`),
as a project folder is founded with one. Standard library and the plumbing's shop_refused."""
from pathlib import Path

from plumbing.shop_refused import Refused

FILE = "shop.toml"
PYTEST = "pytest.ini"
KEYS = ("contexts", "record")
FORM = "TOML in UTF-8 whose optional contexts is a table of folders relative to the shop folder, by name"
REASON = "shop file not in the shop file form"
BARE = "shop file of a shop folder with no context"
RECORD = "record not a bounded context of the shop file"
HEADER = ("# The bounded contexts of this shop, each by its name and its context folder; written by `work context keep "
          "--project`.\n")


def file(folder):
    """The shop file of the shop folder `folder`."""
    return Path(folder) / FILE


def _refused(path, why):
    return Refused("{names} is not in the shop file form (%s): %s" % (FORM, why), reason=REASON,
                   names=["shop file:%s" % path])


def _relative(value):
    return isinstance(value, str) and value.strip() != "" and not Path(value).is_absolute()


def read(folder):
    """The entries of the shop file of `folder` ({} with none); refused naming a shop file out of its form."""
    import tomllib
    path = file(folder)
    if not path.is_file():
        return {}
    try:
        data = tomllib.loads(path.read_bytes().decode("utf-8"))
    except UnicodeDecodeError:
        raise _refused(path, "it is not UTF-8") from None
    except tomllib.TOMLDecodeError as why:
        raise _refused(path, "it is not TOML: %s" % why) from None
    other = sorted(set(data) - set(KEYS))
    if other:
        raise _refused(path, "it has no entry %s" % ", ".join(other))
    held = data.get("contexts", {})
    if not isinstance(held, dict) or not all(_relative(v) for v in held.values()):
        raise _refused(path, "contexts is not a table of relative folders")
    if not isinstance(data.get("record", ""), str):
        raise _refused(path, "record is not a name")
    return data


def listed(folder):
    """{name: context folder} of every bounded context the shop file of `folder` lists, in its order."""
    return {name: Path(folder) / rel for name, rel in read(folder).get("contexts", {}).items()}


def contexts(folder):
    """The context folders of the shop folder `folder`: every one its shop file lists, else `folder` alone."""
    folder = Path(folder)
    return list(listed(folder).values()) or [folder]


def recorded(folder):
    """The folder what is said in the folder `folder` is kept in (b1042, quotes r5, directives r8): the context folder
    of the record context its shop file names as its `record`, else `folder` itself; refused naming the shop file when
    its record is no bounded context it lists."""
    name = read(folder).get("record")
    if not name:
        return Path(folder)
    held = listed(folder)
    if name not in held:
        raise Refused("{names} names %s as its record, and lists no bounded context of that name" % name,
                      reason=RECORD, names=["shop file:%s" % file(folder)])
    return held[name]


def refuse_bare(folder, holds_context):
    """Refused, naming the shop file, when the folder `folder` holds no bounded context (`holds_context(folder)`, asked
    only of a folder that holds a shop file, is false) and its shop file lists a context folder."""
    if file(folder).is_file() and not holds_context(folder) and listed(folder):
        raise Refused("{names} lists the bounded contexts of this shop, and %s holds none of its own: locate one of "
                      "its context folders (`work locate contexts`)" % folder, reason=BARE,
                      names=["shop file:%s" % file(folder)])


def render(entries, record=None):
    """The shop file of `entries` ({name: folder as text}), with its `record` when given."""
    lines = [HEADER] + (['record = "%s"\n' % record] if record else []) + ["\n[contexts]\n"]
    return "".join(lines + ['%s = "%s"\n' % (_key(name), folder) for name, folder in entries.items()])


def _key(name):
    bare = name.replace("-", "").replace("_", "").isalnum() and name.isascii()
    return name if bare else '"%s"' % name.replace("\\", "\\\\").replace('"', '\\"')
