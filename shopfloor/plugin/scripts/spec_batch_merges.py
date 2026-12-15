"""When the batches of the shop were merged (capability pages, i1573, i1580): `last(shop, batches, count)` gives the
`count` of `batches` merged last, the newest first, each with its merge date. A batch's plan says that it is merged and
not when: `work batch merged` writes `status: merged` in a commit whose `Merge-commit:` line names the merge commit of
the batch's branch, and the merge date is the day of that merge commit, as the committer's clock had it. Of a commit
that names none, or a merge commit not in this repository, it is the day of the commit that wrote `status: merged`.
What git says is kept in the shop's memory until there is another commit; nothing is written."""
import posixpath

from spec_code_files import git

MERGED = "-G^status: *merged"       # the commits that wrote or took out the line of a merged batch's status
WHEN = "%ct %cs"        # the moment of a commit, to order by, and its day
TRAILER = "Merge-commit"        # the line of `work batch merged`'s commit that names the merge commit it recorded
RECORD = WHEN + " %(trailers:key=" + TRAILER + ",valueonly,separator=%x20)"     # and the merge commit it names


def moments(text):
    """(the moment, the day, the merge commit named or "") that `RECORD` printed, or None of nothing."""
    moment, _, rest = text.strip().partition(" ")
    day, _, oid = rest.partition(" ")
    return (int(moment), day, oid.strip()) if day else None


def made(shop, oids):
    """{a merge commit of `oids`: (the moment it was made, its day)}, of those this repository holds."""
    out = git(shop.layout.folder, "log", "--no-walk", "--ignore-missing", "--format=%H " + WHEN, *oids) if oids else ""
    found = {}
    for line in out.splitlines():
        oid, _, when = line.partition(" ")
        moment, _, day = when.partition(" ")
        found[oid] = (int(moment), day)
    return found


def merged_at(shop, recorded):
    """(the moment, the day) of the merge `recorded` ((moment, day, merge commit) of the commit that recorded it)."""
    moment, day, oid = recorded
    return made(shop, [oid]).get(oid, (moment, day)) if oid else (moment, day)


def merges(shop):
    """{the path of a batch's plan from the top of the repository, as the shop folder may be outside the context folder:
    (the moment of its merge, the day, whether the commit that recorded it added the file)}"""
    here, kept = shop.history.commit(), shop.memory.get("merges")
    if kept is None or kept[0] != here:
        lay, found = shop.layout, {}
        out = git(lay.folder, "log", MERGED, "--no-renames", "--no-relative", "--name-status", "-z",
                  "--format=%x1e" + RECORD, "--", ":(glob)%s/*/plan.md" % lay.relative(lay.batches)) if here[0] else ""
        for entry in out.split("\x1e")[1:]:
            when, _, rest = entry.partition("\0")
            words = iter(rest.lstrip("\n").split("\0"))
            for status in filter(None, words):
                found.setdefault(next(words), (moments(when), status == "A"))      # the newest commit is the first
        times = made(shop, sorted({recorded[2] for recorded, _ in found.values() if recorded[2]}))
        found = {path: (*(times.get(recorded[2]) or recorded[:2]), added) for path, (recorded, added) in found.items()}
        kept = shop.memory["merges"] = (here, found)
    return kept[1]


def dated(shop, path, day):
    """The merge date of the batch whose plan `path` a commit of `day` added, merged already: where that commit only
    moved the file, the day of the merge the commit that wrote its merge under its earlier name recorded."""
    found = moments(git(shop.layout.folder, "log", "--follow", "-1", MERGED, "--format=" + RECORD, "--", path))
    return merged_at(shop, found)[1] if found else day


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
