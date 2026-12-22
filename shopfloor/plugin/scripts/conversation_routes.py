"""The route rules of the shop's conversation graph (shop-conversations r5-r7, i1871, decision 0221): which conversation
route a message takes where its words, or the question its conversation handoff leaves open, make it clear.

A rule is a destination, the words a clause of the message starts with and, for an answer, the words of the open
question it answers. The rules match only a clear message: every clause of each sentence is one a rule names, or
only leads to one (`go ahead and`), and all of them name one destination; a message that asks for two things, or adds
words no rule knows, is matched by none and left to the shop agent's judgement (`matching`). A mistaken rule is
worse than none, so a rule is kept narrow. The question left open is the handoff's last paragraph, where it asks
something (`open_question`)."""
import re
from typing import NamedTuple

ANSWER = "answer"
DESTINATIONS = {        # each destination and what its message does, as the vocabulary means it, for the judging agent
    "recall": "it asks about the state of the shop",
    "keep": "it gives an idea, a correction or a standing direction to keep",
    "discuss": "it asks why, how or what, or says how the system should be",
    "decide": "it answers the question, or assents to the proposal, that the handoff leaves open",
    "shape": "it asks for items to be shaped",
    "build": "it asks for items to be built, or assents to a proposal that names building",
    "investigate": "it asks for an analysis or research",
    "reports": "it is about the reports users of the product file",
    "release": "it asks for a release",
    "session": "it picks up or writes a handoff, or stops or holds the work of the shop",
    "ask": "it needs a question put to the person before it is taken forward",
    ANSWER: "no other destination can be told for it",
}


class Rule(NamedTuple):
    destination: str
    words: re.Pattern           # what a clause of the message starts with; of an answer, the whole message
    question: re.Pattern = None     # of an answer: what the open question holds


def words(pattern):
    return re.compile(pattern, re.IGNORECASE | re.DOTALL)


LEAD = r"(?:(?:yes|okay|ok|now|also|just|please|let'?s|do|go ahead and),? +)*"
WORK = r"(?:(?:epic|slice|batch)[- ]?\d+|[ib]\d+|them\b|(?:the )?next batch\b|the [\w-]+ (?:slice|epic)\b)"
RULES = [Rule(destination, words(LEAD + pattern)) for destination, pattern in (
    ("session", r"(?:pick up|check|take) (?:the |the last |the session |last )?handoff"),
    ("session", r"(?:write|prepare|set up) (?:a |the )?(?:handoff|handover)\b"),
    ("session", r"(?:we need to )?(?:stop|pause) here\b"),
    ("session", r"(?:don'?t|do not) start any(?: new| more)? batch(?:es)?\b"),
    ("keep", r"backlog(?: item)?:"),
    ("keep", r"(?:add|put in|file) (?:a |an )(?:[\w-]+ )?backlog item\b"),
    ("keep", r"(?:from now on\b|you have my permission to\b)"),
    ("release", r"(?:cut|do|make) (?:a |the )?(?:new |next )?(?:release\b(?! note)|\d+\.\d+\.\d+)"),
    ("reports", r"(?:review|check|take a look at|look at|close) (?:the )?(?:github )?issues\b"),
    ("shape", r"shape (?:it|that|this|them|now|[ib]\d+)\b"),
    ("build", r"(?:build|batch|start|restart) " + WORK),
    ("recall", r"what(?: is|'s) the status of\b"),
    ("recall", r"what(?: is|'s) (?:the )?next\b"),
    ("recall", r"is (?:there )?any(?:thing| \w+) (?:running|under ?way|in progress)\b"),
    ("recall", r"where are we with\b"),
    ("recall", r"(?:which|what) items are ready\b"),
    ("investigate", r"(?:do|run) (?:some |an )?(?:analysis|research)\b"),
    ("investigate", r"(?:analy[sz]e|research)\b"),
    ("investigate", r"why did batch-\d+ (?:cost|take)\b"),
    ("discuss", r"what (?:is|does) the term\b"),
    ("discuss", r"(?:why (?:is|are)|(?:how|why) (?:does|do|would|should)) (?!you\b)"),  # `how is` may ask the state
)]
LEAD_ALONE = words(r"(?:(?:yes|okay|ok|now|also|just|please|go ahead)\b[,.!]? *)+")     # a clause that asks for nothing
DIRECTION = words(LEAD + r"(?:from now on\b|you have my permission to\b)")      # the rest of its sentence is its text

ASSENT = words(r"(?:(?:yes|okay|ok|sure),? *)?(?:please )?(?:yes|okay|ok|sure|go ahead|proceed|do it|i approve|approved"
               r"|go with (?:the |your )?recommendations?)?(?: as (?:you )?proposed| with (?:it|that))?")
OFFER = r"\b(?:(?:shall|should|may|can) (?:i|we)|want me to|i propose(?: to| that we| we)?)\b"
BUILT = (r"(?:(?:a|the|another)(?: new| next)? batch|(?:epic|slice|batch)[- ]?\d+|[ib]\d+|them"
         r"|the [\w-]+ (?:slice|epic))")
BUILDING = (r"(?:build(?:ing)?\b|(?:(?:re)?start|batch)(?:ing)? " + BUILT      # the verb of an offer to build, and what
            + r"(?= (?:on|of|for|with|now|next|and)\b| *[?.,;:]| *$))")        # it starts or batches
OTHER = r"(?:(?!building\b|batching\b|\w*thing\b)\w+ing\b|(?:the|an?) (?:analysis|research|review|release)\b)"
UNTOLD = (OFFER + r"(?:.*\b(?:re)?start(?:ing)?\b(?! " + OTHER + ")"        # an offer to start what is not clearly
          + r"|(?:.*\b(?:and|then))?(?: (?:now|also|then))? batch(?:ing)?\b(?!-?\d))")     # OTHER work, or to batch
NAMED = r"\b(?:build|building|batch|start)\b"       # words that may name building, where nothing is clearly offered
ONE = r"(?!.*\bor\b)"           # a question of two choices: an assent alone does not say which
ANSWERS = [
    Rule("build", ASSENT, words(ONE + ".*" + OFFER + " " + BUILDING)),
    Rule("decide", ASSENT, words(ONE + r"(?!.*\b(?:" + BUILDING + r"|a (?:new )?batch\b)|.*" + UNTOLD + ")"
                                 + "(?:.*" + OFFER + "|(?!.*" + NAMED + "))")),
    Rule("decide", words(r"no|no,? (?:thanks|leave it|not now)"), words("")),
    Rule("decide", words(r"(?:let'?s go with|go with) [\w' -]+|i think [\w' -]+ is the way to go"), words("")),
]


def open_question(handoff):
    """The question or proposal a conversation handoff leaves open: its last paragraph where it asks or proposes
    something, else None. An earlier one was answered since, or is not clearly open."""
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", handoff or "") if p.strip()]
    last = paragraphs[-1] if paragraphs else ""
    return last if "?" in last or re.search(r"\bI propose\b", last, re.IGNORECASE) else None


def sentences(message):
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+|\n+", message) if s.strip()]


def clauses(sentence):
    """A sentence, and what follows each `and`, `then`, `;` or ` - ` in it, where it may ask for a second thing."""
    return [c.strip() for c in re.split(r",? and (?:then )?|,? then |; ?| - ", sentence) if c.strip()]


def matching(message, handoff=""):
    """The route rule that matches the message read with the question its handoff leaves open, or None (see the
    module)."""
    said, question = message.strip(), open_question(handoff)
    reply = said.rstrip(".!")
    if question and reply:
        for rule in ANSWERS:
            if rule.words.fullmatch(reply) and rule.question.match(question):
                return rule
    found = [sentence_rules(sentence) for sentence in sentences(said)]
    named = [rule for rules, _ in found for rule in rules]
    labelled = bool(re.match(r"backlog(?: item)?:", said, re.IGNORECASE))       # the rest is the idea
    if len({rule.destination for rule in named}) == 1 and (labelled or all(rules and known for rules, known in found)):
        return named[0]
    return None


def sentence_rules(sentence):
    """The rules the clauses of a sentence match, and whether each clause is known: it matches a rule, is only lead
    words (`go ahead`), or is the text of the standing direction the sentence opens with."""
    parts = clauses(sentence)
    matched = [[rule for rule in RULES if rule.words.match(clause)] for clause in parts]
    known = bool(DIRECTION.match(sentence)) or all(
        rules or LEAD_ALONE.fullmatch(clause) for rules, clause in zip(matched, parts))
    return [rule for rules in matched for rule in rules], known
