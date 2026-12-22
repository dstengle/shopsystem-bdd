"""A text given in parts (capability pages, i1865): one too long for the answer limit, the characters of an answer that an
agent is shown whole, is given part by part, each with the words that say how to ask for the next. `answer(text, command,
number)` gives the part `number` of what `command` answers, or with no number the whole when it fits, else its first
part. The parts one after another make the text as it is: a part ends at the end of a line, or of a word where one
line is longer than a part, or else at the limit."""
from dataclasses import dataclass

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


def cut(text, room):
    """`text` in parts of at most `room` characters."""
    parts, at = [], 0
    while len(text) - at > room:
        half, full = at + room // 2, at + room
        end = text.rfind("\n", half, full) + 1 or text.rfind(" ", half, full) + 1 or full
        parts.append(text[at:end])
        at = end
    return [*parts, text[at:]]


def answer(text, command, number=None):
    """The `Part` of `text` asked for; refused, naming it, when the text has no part of that number."""
    if len(text) <= LIMIT:
        parts = [text]
    else:       # room is left for the notice, whose length is the command's
        longest = Part("", 10 ** 6, 10 ** 7, command).notice()
        parts = cut(text, max(LIMIT - len(longest), LIMIT // 2))
    number = 1 if number is None else number
    if not 1 <= number <= len(parts):
        raise Refused("there is no text part {names}: `%s` has %d" % (command, len(parts)),
                      reason="no such text part", names=["text part:%d" % number])
    return Part(parts[number - 1], number, len(parts), command)
