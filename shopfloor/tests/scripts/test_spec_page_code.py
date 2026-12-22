"""The pages of the Python files (capability pages, i1538): the links alone lead from a block of code to the person's
words and back to the file, a line of no commit has no link, a name of no tracked Python file opens none, a long list
of files is folded; and what git says of them (spec_code_files): a file by its path from the context folder or from
the top of the repository, and the files of an item where they are now, also when a branch changed one under the name
it had before."""
import html
import re
import subprocess

import pages_testing as P
import pytest
import spec_code_files
import spec_page_code
import spec_page_html
from plumbing import layout
from plumbing.shop_refused import Refused


def git(root, *args):
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


@pytest.fixture
def shop(tmp_path):
    """The shop in a folder of its repository."""
    git(tmp_path, "init", "-q", "-b", "main")
    root = tmp_path / "kitchens"
    root.mkdir()
    P.write(root)
    P.commit(tmp_path)
    P.history(root)
    return root


def opened(shop, name):
    return spec_page_html.opened(shop, name)


def rows(page):
    """[(the items linked beside it, the numbers of its lines, its lines)] of each passage shown."""
    return [(re.findall(r">([^<]+)</a>", by), at.split("\n"), said.split("\n")) for by, at, said in re.findall(
        r'<tr><td class="by">(.*?)</td><td class="at">(.*?)</td><td>(.*?)</td></tr>', page.html, re.DOTALL)]


def test_the_links_lead_from_a_block_of_code_to_the_person_s_words_and_back(shop):
    page = opened(shop, "utensils/spoon.py")
    assert rows(page)[:2] == [
        ([], ["1", "2"], ["# quote-5 is said here, and is no mention", "STIRRED = True"]),
        (["i1"], ["3", "4"], ["a = &#x27;&lt;i&gt;&#x27;", "b = 20"])]
    item = opened(shop, page.links[0]["opens"])
    said = [link["opens"] for link in item.links]
    assert "quote-5" in said and "utensils/spoon.py" in said
    assert "Python files" in opened(shop, "kitchen#r2").html and "<details>" not in opened(shop, "kitchen#r2").html


def test_an_item_beside_a_passage_is_titled_by_its_plain_title(shop):
    """An item with a plain title gives it as its link's tooltip, not its long title (i1621)."""
    path = layout.default(shop).backlog / "i1.md"
    path.write_text(path.read_text().replace("\nkind: item\n", '\nkind: item\nplain_title: "Short <i1> & co"\n', 1))
    page = opened(shop, "utensils/spoon.py")
    assert '<span title="%s">' % html.escape("Short <i1> & co") in page.html
    assert html.escape("The drawer opens <quietly>") not in page.html


def test_a_line_of_no_commit_yet_has_no_link(shop):
    path = shop / "utensils/spoon.py"
    path.write_text(path.read_text().replace("b = 20", "b = 21"))
    P.code(shop, "utensils/new.py", "NEW = 1")
    with pytest.raises(Refused):
        opened(shop, "utensils/new.py")
    git(shop, "add", "utensils/new.py")
    assert [(by, at) for by, at, _ in rows(opened(shop, "utensils/spoon.py"))][1:3] == [
        (["i1"], ["3"]), ([], ["4", "5"])]
    assert rows(opened(shop, "utensils/new.py")) == [([], ["1"], ["NEW = 1"])]


def test_only_a_tracked_python_file_there_is_opens(shop):
    (shop / "utensils/link.py").symlink_to("/etc/hostname")
    P.code(shop, "utensils/empty.py")
    git(shop, "add", "-A")
    assert rows(opened(shop, "utensils/empty.py")) == []
    (shop / "utensils/whisk").unlink()
    for name in ("utensils/link.py", "utensils/whisk", "../kitchens/utensils/spoon.py", str(shop / "utensils/spoon.py")):
        with pytest.raises(Refused):
            opened(shop, name)


def test_a_file_is_named_from_the_context_folder_or_the_top(shop):
    P.code(shop.parent, "utensils/spoon.py", "ANOTHER = 1")     # the context's has the name
    P.code(shop.parent, "outside.py", "OUT = 1")
    P.commit(shop.parent, "i1")
    assert opened(shop, "kitchens/utensils/spoon.py").artifact.name == "utensils/spoon.py"
    assert "STIRRED" in opened(shop, "utensils/spoon.py").html and "OUT = 1" in opened(shop, "outside.py").html
    assert spec_code_files.Code(shop, {}).changed("i1") == ["outside.py", "utensils/spoon.py"]


def test_the_files_of_an_item_are_where_they_are_now(shop):
    git(shop, "checkout", "-q", "-b", "beside", "HEAD~1")
    P.code(shop, "utensils/ladle.py", *P.LADLE[:-1], "LADLE = 10")
    P.commit(shop, "i2")        # changed under its old name, beside the move
    git(shop, "checkout", "-q", "main")
    git(shop, "-c", "user.name=s", "-c", "user.email=s@example.com", "merge", "-q", "-s", "ours", "beside")
    memory = {}
    assert spec_code_files.Code(shop, memory).changed("i2") == ["drawer/ladle.py"]
    P.code(shop, "utensils/cup.py", "CUP = 1")
    P.commit(shop, "i2")
    assert spec_code_files.Code(shop, memory).changed("i2") == ["drawer/ladle.py", "utensils/cup.py"]


def test_a_long_list_of_files_is_folded(shop):
    for n in range(spec_page_code.FOLD):
        P.code(shop, "many/m%d.py" % n, "M = %d" % n)
    P.commit(shop, "i1")
    assert "<details><summary>%d Python files</summary>" % (spec_page_code.FOLD + 1) in opened(
        shop, "kitchen#r2").html      # i1 brought it


def test_a_byte_that_is_not_utf_8_is_shown(shop):
    (shop / "utensils/old.py").write_bytes(b"# -*- coding: latin-1 -*-\nCAF\xc9 = 1\n")
    P.commit(shop, "i1")
    assert rows(opened(shop, "utensils/old.py"))[0][2][1] == "CAF� = 1"


def test_the_paths_a_text_mentions(shop):
    found = spec_page_html.reading(shop).shop()

    def said(text):
        return [(text[a:b], to.name) for a, b, to in found.mentions(text)]
    assert said("see utensils/spoon.py:3, (utensils/whisk) and kitchens/utensils/whisk.") == [
        ("utensils/spoon.py", "utensils/spoon.py"), ("utensils/whisk", "utensils/whisk"),
        ("kitchens/utensils/whisk", "utensils/whisk")]
    assert said("/srv/utensils/spoon.py, utensils/spoon.pyc, utensils/whisk/, https://x.org/utensils/whisk") == []
