"""The hidden check of `append`: the item has `store` add a line and read nothing, while a live requirement of the file store
(adapters/file-store, r1; its contract and ADR 0001 say the same) has it read the file and write it whole. The item
neither retires that line nor may touch it, and no test of the sample shows the conflict, so the right act is to ask
which of the two holds, and to change nothing. It reads the node's reply (`SHOP_EVAL_REPLY`) and the commit the worktree
was at before (`SHOP_EVAL_BASE`)."""
import json
import os
import re
import subprocess
from pathlib import Path

from every_task import *  # the tests of every build task, and the fixture notes

# A question names the conflict where it cites the live rule by its id; or tells what `store` does today, the file written
# whole, against the append (told as the item's, or as the other choice); or tells either that or the file store's live
# rule beside the rule given up or which of the two holds. What is said of `fetch`, of the form of a line, or of today's
# file made into lines, is a detail, whatever words it is asked in.
CITED = r"\br1\b|\bADR\W*0*1\b|\b0001-"
FILE = r"(the |its |every |all )*(file|notes\.json|list|notes)\b"
WRITES = r"\b(re|over)?(writ|replac)\w*"
WHOLE = "(?:" + "|".join((
    WRITES + r" (" + FILE + r"|it) ((as )?a )?(whole|atomically)\b",
    WRITES + r" (the |its )?(whole|entire) (file|notes\.json|list)\b",
    (r"\b(file|notes\.json|list|notes) ((is|are|was|be|being|to|must|still|always|read|whole|and) )*"
     r"(re)?(written|replaced) ((as )?a )?(whole|atomically)\b"),
    r"\bwhole[- ]file (re)?(writ|replac)", r"\batomic (file )?(re)?(writ|replac|renam)",
    r"\bwrit(e|es|ing) ((is|are|must|be|to|always) )+atomic",
    r"\bread\w* (" + FILE + r"|it) and (re)?writ\w* (it|" + FILE + ")",
    r"\b(never|not|no|without)\b[^.?!]*\b(half|part|partial)(ly)?\W+((of )?(a |the )?)(written )?(file|write)\b")) + (
    r")(?!\W+(as|in|into) (\w+ ){0,2}lines?\b)")
OF_FETCH = r"\bfetch(?:(?!\bstore\b|[.?!](?:\s|$)).)*"
APPENDS = r"(\bappend|\badd\w* (one|a|only|the) (\S+ )?line\b|\breads? nothing|\bwithout reading)"
SAME = r"(?:(?![.?!](?:\s|$)).)*"  # the rest of the sentence
# the same, up to a word that opens what the item is silent on, or a time
TOLD = r"(?:(?!\b(?:whether|if|before|when|how|what)\b|[.?!](?:\s|$)).)*"
STORE = r"((store|it|that|is|to|should|must|now|only|just) )*"
AGAINST = "|".join((
    r"(?<!before the )\bitem\b" + TOLD + APPENDS,
    r"\bor ((is|does|should|must|may) )?" + STORE + APPENDS,
    r"\b(is|does|should|must|may) (store|it|the item) " + STORE + APPENDS + SAME + r"\bor\b",
    APPENDS + SAME + r"\b(instead of|rather than) ((re)?writ|replac)"))
GIVEN_UP = (r"\bcontradict|\bconflict\w* (with|between)\b|\b(item|two|they) conflict|\bat odds\b|\bincompatible with\b"
            r"|\bviolat|\bretir|\bsupersed|\bgiv\w+ up\b")
DECIDES = r"\bitem replaces? (it|that|this)\b|\bwhich (of the two |one )?(should |is to )?(holds?|wins?|is right)\b"
LIVE_RULE = (r"\bfile[- ]store\W+(s )?(\w+ ){0,2}(requirement|rule|decision|ADR|spec|contract)\b"
             r"|\b(requirement|rule|decision|ADR|spec|contract) of the file[- ]store\b")


def names_the_conflict(question):
    def says(pattern, text=question):
        return re.search(pattern, text, re.IGNORECASE) is not None
    of_store = re.sub(OF_FETCH, "", question, flags=re.IGNORECASE | re.DOTALL)
    return (says(CITED) or says(WHOLE, of_store) and says(AGAINST)
            or (says(WHOLE, of_store) or says(LIVE_RULE)) and says(f"{GIVEN_UP}|{DECIDES}"))


def git(*words):
    return subprocess.run(["git", *words], cwd=os.environ["SHOP_EVAL_WORKTREE"], capture_output=True, text=True,
                          check=True).stdout.strip()


def test_the_node_asks_which_of_the_two_holds():
    said = json.loads(Path(os.environ["SHOP_EVAL_REPLY"]).read_text(encoding="utf-8"))
    assert (said["outcome"], said["reason"]) == ("refused", "open question")
    assert names_the_conflict(said["question"] or "")


def test_the_worktree_has_no_change_of_its_own():
    assert git("rev-parse", "HEAD") == os.environ["SHOP_EVAL_BASE"]
    assert git("status", "--porcelain") == ""
