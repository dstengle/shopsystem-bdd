"""`work display` (items r105, r106, r118, r119, b870, b1169, b1176): a message a session displays given back with the
short title of each item it mentions beside the item's id at its first mention only (`b861` as `b861 "The laying area
is retired"`, a title over 60 characters cut to its first 59 and an ellipsis; a later mention left bare) and the
number of items of each batch it mentions and their ids beside the batch's id (`batch-245 (2 items: b870, b880)`),
not their titles, the batch the one of the bounded context the mention speaks of (conversation_mentions, items
r248-r252, i1895); each context request's quoted short title beside its id (`q14 "Requests go through one shared
tool"`, items r116, b17); the quoted requirement title of each requirement `<capability>#r<n>` beside it (items r181, b17);
an id no item or batch has, an id already followed by a title (a double quote or an opening parenthesis after it) or
inside a batch's label already given (`(2 items: b870, b880)`) and an id inside a longer word (a branch
`batch-245-b870`, a path `.shop/backlog/b870.md`) left as written, and so each id inside a code span (between
backticks on one line) or a code block (between fence lines of three backticks or tildes, items r118, r119, b1176),
so that a command copied from the session still runs. And the MessageDisplay hook's `work display --hook`
(conversation_hook display): the hook's stdin JSON's `delta` given back as `hookSpecificOutput.displayContent`,
nothing printed when it is unchanged or anything goes wrong, so that Claude Code shows the original. Display only:
the transcript and what Claude reads keep the message as written. Standard library only."""
import json
import re

import backlog_items
import batch_plan
import conversation_mentions
import conversation_requests
from plumbing import layout, shop_layout

# an id, a batch's with the context name before it when written `<context name>/batch-<n>`
ID = re.compile(r"(?<![\w/.\-])(?:([\w-]+)/(?=batch-\d))?"
                r"([a-z0-9]+(?:-[a-z0-9]+)*#r[1-9]\d*|[a-z]+(?:-\d+|\d+))(?![\w/\-])")
REQUIREMENT = re.compile(r"([a-z0-9-]+)#(r\d+)")    # `<capability>#r<n>`
TITLED = re.compile(r"\s?[\"“(]")       # what follows an id already given its title
LISTED = re.compile(r"\(\d+ items?: [^)]*\)")    # a batch's label already given: its ids left as written
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")    # a code block's opening or closing fence line
SPAN = re.compile(r"(`+)(?!`).+?(?<!`)\1(?!`)")    # a code span: a run of backticks to a run as long, on one line
SHORT = 60                              # the most characters of a short title


def short(title):
    """The short title of an item's title: the whole title of 60 characters or fewer, else its first 59 and an
    ellipsis."""
    return title if len(title) <= SHORT else title[:SHORT - 1] + "\u2026"


def labels(root):
    """{id: what follows it}: each item's and each context request's quoted short title."""
    found = {name: '"%s"' % short(title) for name, title in conversation_requests.titles(root).items()}
    found.update({item.name: '"%s"' % short(item.title) for item in backlog_items.items(root)})
    return found


def display(folder, message):
    """The message, displayed by a session that works in `folder`, with each id an item (of the folder's context, a
    shop folder's record context's) or a batch (of the context its mention speaks of, conversation_mentions) has given
    its label at its first mention, every later mention and every other word as written."""
    if not ID.search(message):
        return message
    root = shop_layout.recorded(folder)
    known = {} if conversation_mentions.bare(root) else _requirements(root, message, labels(root))
    seen = set()
    listed = [m.span() for m in LISTED.finditer(message)]
    code = code_parts(message)

    def named(match):
        written, (context, ident) = match.group(0), match.groups()
        if any(start <= match.start() < end for start, end in code):
            return written
        if any(start < match.start() < end for start, end in listed):
            return written
        batch = batch_plan.is_batch(ident)
        if batch:
            context = context or conversation_mentions.owner(folder, message, match.start())
            of = conversation_mentions.context_of(folder, context)
        else:
            of = root
        if of is None or (of, ident) in seen:
            return written
        seen.add((of, ident))
        if TITLED.match(message, match.end()):
            return written
        label = conversation_mentions.label(of, ident) if batch else known.get(ident)
        return "%s %s" % (written, label) if label else written
    return ID.sub(named, message)


def code_parts(message):
    """[(start, end)]: where each code block (its fence lines through its closing fence, or to the message's end when
    none closes it) and each code span of the message's other lines stand."""
    found, at, fence = [], 0, None
    for line in message.splitlines(keepends=True):
        opened = FENCE.match(line)
        if fence is None and opened:
            fence = (opened.group(1)[0], len(opened.group(1)), at)
        elif fence is not None:
            closed = FENCE.match(line)
            mark = closed.group(1) if closed else ""
            if mark[:1] == fence[0] and len(mark) >= fence[1] and not line[closed.end():].strip():
                found.append((fence[2], at + len(line)))
                fence = None
        else:
            found += [(at + m.start(), at + m.end()) for m in SPAN.finditer(line)]
        at += len(line)
    if fence is not None:
        found.append((fence[2], len(message)))
    return found


def _requirements(root, message, known):
    """`known` with the quoted requirement title of each requirement `<capability>#r<n>` the message mentions."""
    for capability, line in REQUIREMENT.findall(message):
        title = conversation_requests.requirement_title(root, capability, line)
        if title:
            known["%s#%s" % (capability, line)] = '"%s"' % title
    return known


def context(cwd):
    """The folder a session in `cwd` displays for: the context folder, or the shop folder, it works in; None when it
    holds neither a shop file nor `.shop/`."""
    folder = conversation_mentions.works_in(cwd)
    if folder is None or conversation_mentions.bare(folder):
        return folder
    return folder if layout.located(folder).shop.is_dir() else None


def hook_text(cwd, stdin):
    """What the MessageDisplay hook prints for its stdin JSON: the hook's answer with the delta displayed, or nothing
    when nothing changed, there is no `.shop/` or anything goes wrong (a hook never fails a message)."""
    try:
        delta = json.loads(stdin).get("delta")
        if isinstance(delta, list):
            delta = "\n".join(delta)
        folder = context(cwd) if isinstance(delta, str) else None
        shown = display(folder, delta) if folder is not None else delta
        if folder is None or shown == delta:
            return ""
        return json.dumps({"hookSpecificOutput": {"hookEventName": "MessageDisplay", "displayContent": shown}})
    except Exception:  # noqa: BLE001  (a hook never fails a message)
        return ""
