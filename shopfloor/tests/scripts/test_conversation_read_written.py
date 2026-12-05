"""A transcript still being written (b258): its messages are those of one read of the file, however it grows
meanwhile, and a last line still half written is left out; a malformed line before it is still refused."""
import json
from pathlib import Path

import backlog_testing  # noqa: F401  (the scripts directory on the path)
import conversation_read as C
import pytest
import transcript_testing as T
from plumbing.transcripts import Refused


class Growing(type(Path())):
    """A transcript that gains a row each time it is read, as Claude Code appends to it while a session works."""
    reads = 0

    def read_text(self, *args, **kwargs):
        Growing.reads += 1
        more = [T.session_text("more %d" % Growing.reads, "g%d" % Growing.reads, T.at(9))]
        return super().read_text(*args, **kwargs) + "".join(json.dumps(r) + "\n" for r in more)


def test_a_transcript_that_grows_between_reads_gives_the_messages_of_one_read(tmp_path):
    Growing.reads = 0
    path = Growing(T.write(tmp_path, "s-1", T.CONVERSATION))
    found = C.messages(path)
    assert Growing.reads == 1
    assert [m.text for m in found] == T.TEXTS[:-1] + [T.TEXTS[-1] + "\n\nmore 1"]


def cut(tmp_path, rows, last):
    path = T.write(tmp_path, "s-1", rows)
    path.write_text(path.read_text(encoding="utf-8") + last, encoding="utf-8")
    return path


def test_a_half_written_last_line_is_left_out(tmp_path):
    row = json.dumps(T.person("not yet", "u9", T.at(9)))
    found = C.messages(cut(tmp_path, T.CONVERSATION, row[:len(row) // 2]))
    assert [m.text for m in found] == T.TEXTS


def test_a_half_written_line_before_the_last_is_still_refused(tmp_path):
    row = json.dumps(T.person("cut", "u9", T.at(9)))
    path = cut(tmp_path, [T.person("a", "u1", T.at(1))], row[:10] + "\n" + json.dumps(T.person("b", "u2", T.at(2))))
    with pytest.raises(Refused) as why:
        C.messages(path)
    assert str(path) in str(why.value) and ":2" in str(why.value)
