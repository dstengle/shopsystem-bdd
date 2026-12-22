"""A text given in parts (capability pages, i1865): one too long for the answer limit, the characters of an answer that an
agent is shown whole, is given part by part, each with the words that say how to ask for the next. `answer(text, command,
number)` gives the part `number` of what `command` answers, or with no number the whole when it fits, else its first
part. The parts one after another make the text as it is: a part ends at the end of a line, or of a word where one
line is longer than a part, or else at the limit. A part fits as it is printed and as the JSON of its response alike, so
that its number means the same part in both (i1892). `shortened(content, command)` is the response of content that is
fields, not a text: over the limit its long texts and lists are cut, and a notice names the command of the whole."""
import bisect
import json
from dataclasses import dataclass

from plumbing.domain_envelope import Response, error
from plumbing.shop_refused import Refused

LIMIT = 30000


@dataclass
class Part:
    text: str
    number: int
    count: int
    command: str        # what the part is of the answer to, as it is written in a shell

    @property
    def following(self):
        """The command that gives the next part, or None of the last."""
        return "%s --part %d" % (self.command, self.number + 1) if self.number < self.count else None

    def notice(self):
        return "\n[part %d of %d. The next part: %s]\n" % (self.number, self.count, self.following)

    def shown(self):
        """The part as it is printed, its notice below it unless it is the last."""
        return self.text + (self.notice() if self.following else "")

    def as_dict(self):
        return {"text": self.text, "part": self.number, "parts": self.count, "next": self.following}


def printed(content, notices=()):
    """How many characters the JSON of the response that gives `content` is printed in, the end of its line included."""
    return len(Response("returned", content, notices=list(notices)).json()) + 1


def written(text):
    """How many characters `text` is written in inside a JSON text."""
    return len(json.dumps(text)) - 2


def cut(text, room):
    """`text` in parts each `written` in at most `room` characters."""
    parts, at = [], 0
    while written(text[at:]) > room:
        fits = bisect.bisect_right(range(room + 1), room, key=lambda n: written(text[at:at + n])) - 1
        half, full = at + fits // 2, at + fits
        end = text.rfind("\n", half, full) + 1 or text.rfind(" ", half, full) + 1 or full
        parts.append(text[at:end])
        at = end
    return [*parts, text[at:]]


def trimmed(value, most):
    """`value` with no text of more than `most` characters, `…` where one is cut, and no list of more entries."""
    if isinstance(value, dict):
        return {key: trimmed(each, most) for key, each in value.items()}
    if isinstance(value, list):
        return [trimmed(each, most) for each in value[:most]]
    return value[:most] + "…" if isinstance(value, str) and len(value) > most else value


def shortened(content, command):
    """The response that gives `content`, the fields that `command` answers, within the answer limit."""
    if printed(content) <= LIMIT:
        return Response("returned", content)
    notices = [error("shortened to the answer limit", ["text part:%s --part 1" % command])]
    least, over = 0, LIMIT
    while over - least > 1:
        most = (least + over) // 2
        least, over = (most, over) if printed(trimmed(content, most), notices) <= LIMIT else (least, most)
    return Response("returned", trimmed(content, least), notices=notices)


def answer(text, command, number=None, in_json=False):
    """The `Part` of `text` asked for, to be given as it is or `in_json`; refused, naming it, when the text has no part
    of that number."""
    whole = Part(text, 1, 1, command)
    if (printed(whole.as_dict()) if in_json else len(text)) <= LIMIT:
        parts = [text]
    else:       # room is left for what the response holds beside the text, which is more than the notice
        longest = Part("", 10 ** 6, 10 ** 7, command).as_dict()
        parts = cut(text, max(LIMIT - printed(longest), LIMIT // 2))
    number = 1 if number is None else number
    if not 1 <= number <= len(parts):
        raise Refused("there is no text part {names}: `%s` has %d" % (command, len(parts)),
                      reason="no such text part", names=["text part:%d" % number])
    return Part(parts[number - 1], number, len(parts), command)
