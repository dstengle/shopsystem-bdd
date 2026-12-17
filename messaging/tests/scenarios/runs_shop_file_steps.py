"""The steps of features/runs.feature on the repository a run on a conversation with the shop runs in (test_runs.py
binds them): the shop file that lists this bounded context, written in the context's folder with its record context's
folder beside it, and the shop's registered repository, which wins over the shop file's record context."""
from pytest_bdd import given, parsers, then

from runs_world import mailboxes

RECORD, FOLDER = "records", "record-context"


def shop_file():
    import shop_file as found
    return found


def keep_shop_file(rw):
    """A shop.toml in the context's folder, listing this bounded context as that folder and naming the record
    context, whose context folder is a folder beside it."""
    (rw["dir"] / FOLDER).mkdir(exist_ok=True)
    (rw["dir"] / "shop.toml").write_text('record = "%s"\n\n[contexts]\nmessaging = "."\n%s = "%s"\n'
                                         % (RECORD, RECORD, FOLDER))


@given(parsers.parse("a shop file {s}"))
def a_shop_file(rw, s):
    rw["named"][s] = rw["dir"] / "shop.toml"


@given(parsers.parse("the shop file {s} lists this bounded context"))
def lists_this_context(rw, s):
    keep_shop_file(rw)


@given("the shop has no registered repository")
def no_registered_repository(rw):
    rw["shop"]["unregistered"] = True


@given(parsers.parse("a registered repository {r}"))
def a_registered_repository(rw, r):
    pass


@given(parsers.parse("the shop has the registered repository {r}"))
def has_registered_repository(rw, r):
    """The shop is kept with a registered repository, and a shop file lists this bounded context, so the registered
    repository is shown to win over the shop file's record context."""
    rw["shop"]["is"] = True
    keep_shop_file(rw)


@then(parsers.parse("the shop file {s} has the record context {r}"))
def has_record_context(rw, s, r):
    assert shop_file().of(rw["dir"]) == rw["named"][s].resolve()
    rw["named"][r] = RECORD


@then(parsers.parse("the record context {r} has the context folder {c}"))
def has_context_folder(rw, r, c):
    assert rw["named"][r] == RECORD
    rw["named"][c] = (rw["dir"] / FOLDER).resolve()
    assert shop_file().record_folder(rw["dir"]) == rw["named"][c]


@then(parsers.parse("the context folder {c} holds the run {run}"))
def context_folder_holds(rw, c, run):
    assert rw["named"][c] in rw["runs"][run].resolve().parents


@then(parsers.parse("the shop has the registered repository {r}"))
def shop_registered_repository(rw, r):
    assert mailboxes().repository(rw["dir"], "shop") == rw["shop"]["repository"].resolve()
    rw["named"][r] = rw["shop"]["repository"].resolve()


@then(parsers.parse("the registered repository {r} holds the run {run}"))
def registered_repository_holds(rw, r, run):
    assert rw["named"][r] in rw["runs"][run].resolve().parents
    assert (rw["dir"] / FOLDER).resolve() not in rw["runs"][run].resolve().parents
