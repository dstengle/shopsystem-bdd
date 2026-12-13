"""When the batches of the shop were merged (capability pages, i1573): `last(shop, batches, count)` gives the `count` of
`batches` merged last, the newest first, each with its merge date. A batch's plan says that it is merged and not when:
the merge date is the day of the commit that wrote `status: merged` in the plan, as the committer's clock had it. What
git says is kept in the shop's memory until there is another commit; nothing is written."""
import posixpath

from spec_code_files import git

MERGED = "-G^status: *merged"       # the commits that wrote or took out the line of a merged batch's status
WHEN = "%ct %cs"        # the moment of a commit, to order by, and its day


def moments(text):
    """(the moment, the day) that `WHEN` printed, or None of nothing."""
    moment, _, day = text.strip().partition(" ")
    return (int(moment), day) if day else None


def merges(shop):
    """{the path of a batch's plan from the top of the repository, as the shop folder may be outside the context folder:
    (the moment its merge was written, the day, whether that commit added the file)}"""
    here, kept = shop.history.commit(), shop.memory.get("merges")
    if kept is None or kept[0] != here:
        lay, found = shop.layout, {}
        out = git(lay.folder, "log", MERGED, "--no-renames", "--no-relative", "--name-status", "-z",
                  "--format=%x1e" + WHEN, "--", ":(glob)%s/*/plan.md" % lay.relative(lay.batches)) if here[0] else ""
        for entry in out.split("\x1e")[1:]:
            when, _, rest = entry.partition("\0")
            words = iter(rest.lstrip("\n").split("\0"))
            for status in filter(None, words):
                found.setdefault(next(words), (*moments(when), status == "A"))      # the newest commit is the first
        kept = shop.memory["merges"] = (here, found)
    return kept[1]


def dated(shop, path, day):
    """The merge date of the batch whose plan `path` a commit of `day` added, merged already: where that commit only
    moved the file, the day of the commit that wrote its merge under its earlier name."""
    found = moments(git(shop.layout.folder, "log", "--follow", "-1", MERGED, "--format=" + WHEN, "--", path))
    return found[1] if found else day


def last(shop, batches, count):
    """[(a batch, its merge date)] of the `count` of `batches` merged last, the newest first. One whose merge is in no
    commit yet has no date, None, and is the newest; of those merged at one moment the last number is."""
    lay, when, prefix = shop.layout, merges(shop), shop.history.commit()[1]

    def place(batch):
        number = batch.name.rpartition("-")[2]
        path = lay.relative(lay.batches / number / "plan.md")
        moment, day, added = when.get(posixpath.normpath(prefix + path), (None, None, False))
        return moment is None, moment or 0, int(number), batch, path, day, added
    placed = sorted((place(batch) for batch in batches if batch.status == "merged"), key=lambda p: p[:3], reverse=True)
    return [(batch, dated(shop, path, day) if added else day) for *_, batch, path, day, added in placed[:count]]
