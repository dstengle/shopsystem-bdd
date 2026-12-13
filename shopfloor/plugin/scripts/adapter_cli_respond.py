"""The CLI adapter's side of a response (the domain contract design, §5.4, §6.1): `--json` on every subcommand, a
command's handler run and its response read off, then rendered for a person (as each command prints today) or, under
`--json`, as the envelope on stdout (domain_envelope's JSON).

`prepare` gives each leaf subparser `--json` (one it defines itself kept, marked `own_json`: the command printed its
own JSON object before the envelope, now its `content`) and the parser it was parsed by (`parser`). `respond` runs a
handler: a `Response` it returns is the response; else its exit and what it printed are read: a `Refused` raised a
refusal (its reason and the business references it names; what it printed before, as a check's findings, its content;
for a person its message with each reference spelled as the command's parser spells it, `--summary`), any other
exception `broken`, a check (`args.check`, or a command `checks` names) passed or failed by its exit, its exit 2 a
check that could not run, refused (b942), as is any exit but 0 of another command, else done, or returned when the
command printed its own JSON object. Under `--json` the content is that object, or the text it printed.

`say` (b943, decision 0156): each response's outcome is the last line on stderr, `outcome: <word>`, done and returned
too, so that a caller has a word to read and a crash gives none it could take for a pass; a `--hook` command and
`--help` say nothing. `run` runs a program's `main`: argparse's usage error is refused as bad usage (its usage text
kept), any other exit but 0 refused, and an uncaught exception broken (with its traceback), each the envelope under
`--json`. outcome_read reads it. The exit (`exit_of`, decision 0156): 0 for every response, a refusal, a failed check
and bad usage included, and 1 only for broken; a `--hook` command's exit, which answers its host, stays its own.

`notice` (b631, decision 0132): a command run by its old name, `work` and not `shop work`, says on stderr that `shop`
replaces it, then runs as before; `shop` marks its run in the environment (`BY_SHOP`), and the mark is taken out at
once, so a command the run starts by its old name says it again; a command that runs itself again passes it on
(`marked`)."""
import contextlib
import io
import json
import os
import sys
import traceback

from plumbing import domain_envelope
from plumbing.domain_envelope import Response
from plumbing.shop_refused import Refused

BY_SHOP = "SHOPSYSTEM_BY_SHOP"


def notice(name):
    """The notice of `name` run by its old name, on stderr; none when `shop` ran it. It never fails the command."""
    if os.environ.pop(BY_SHOP, None):
        return
    try:
        sys.stderr.write("%s: now `shop %s`; `%s` goes in the next release\n" % (name, name, name))
        sys.stderr.flush()
    except (OSError, ValueError):
        pass


def marked():
    """The environment that runs a command as `shop` runs it: with no notice."""
    return {**os.environ, BY_SHOP: "1"}


def say(outcome):
    """The line `outcome: <word>` on stderr, once what the command printed is out; none when that cannot be given."""
    try:
        sys.stdout.flush()
        sys.stderr.write("outcome: %s\n" % outcome)
        sys.stderr.flush()
    except (OSError, ValueError):
        pass


def _answer(response, as_json, hook):
    """The response given: its envelope on stdout under `--json`, its outcome said."""
    if as_json:
        print(response.json())
    if not hook:
        say(response.outcome)


def run(tool, main):
    """The exit of the program `tool`'s `main`, its old name's notice first; `main` answers through `respond`, and
    what stops it before that is answered here."""
    if tool != "shop":
        notice(tool)
    argv = sys.argv[1:sys.argv.index("--")] if "--" in sys.argv else sys.argv[1:]
    given = ("--json" in argv, "--hook" in argv)
    try:
        return main()
    except SystemExit as stop:
        if stop.code in (0, None) or given[1]:     # `--help`, and a hook's exit, which answers its host, as they are
            raise
        if not isinstance(stop.code, int):
            sys.stderr.write("%s\n" % stop.code)
        why = "bad usage" if stop.code == 2 else "refused"   # 2: argparse's usage error, its usage text said already
        _answer(Response("refused", None, [domain_envelope.error(why)]), *given)
        return 0
    except Exception as exc:  # noqa: BLE001 -- a failure outside the domain: broken, its traceback kept
        traceback.print_exc()
        _answer(domain_envelope.broken(exc), *given)
        return 1


def leaves(parser):
    """Each parser under `parser` that has no subcommands of its own, or whose subcommand is optional (`work list`
    beside `work list reports`), with its command words."""
    subs = [a for a in parser._actions if a.__class__.__name__ == "_SubParsersAction"]
    if not subs or not all(a.required for a in subs):
        yield (), parser
    if not subs:
        return
    for action in subs:
        for word, child in action.choices.items():
            for words, leaf in leaves(child):
                yield (word,) + words, leaf


def prepare(parser):
    """`--json` on every leaf subparser that lacks it; each leaf's `parser` and `own_json` set as defaults."""
    for _, leaf in leaves(parser):
        own = any("--json" in a.option_strings for a in leaf._actions)
        if not own:
            leaf.add_argument("--json", action="store_true",
                              help="print the response as one JSON object: outcome, content, errors, notices")
        leaf.set_defaults(own_json=own, parser=leaf)
    return parser


def spelling(parser, names=None):
    """A business reference's CLI spelling by `parser`: a parameter as its option (by the argparse dest, through
    `names`, {parameter: dest}, where the two differ), a positional as its metavar, else its dest (b807); any other
    reference its own name."""
    names = names or {}

    def spell(ref):
        kind, _, name = ref.partition(":")
        if kind != "parameter" or parser is None:
            return name or ref
        dest = names.get(name, name.replace(" ", "_").replace("-", "_"))
        for action in parser._actions:
            if action.dest == dest:
                return action.option_strings[0] if action.option_strings else action.metavar or dest
        return name
    return spell


class _Tee(io.StringIO):
    def __init__(self, through):
        super().__init__()
        self.through = through

    def write(self, text):
        self.through.write(text)
        return super().write(text)


def _content(text, own):
    if own:
        try:
            return json.loads(text)
        except ValueError:
            pass
    return text if text.strip() else None


def _read(result, code, out, err, args, checks):
    """The response of a handler that returned `result` (a Response, or an exit) having printed `out` and `err`; what it
    printed is the content of a Response that holds none."""
    own = getattr(args, "own_json", False)
    content = _content(out, own)
    if isinstance(result, Response):
        if result.content is None:
            result.content = content
        return result
    reasons = [line.strip() for line in err.splitlines() if line.strip()]
    if code != 2 and (getattr(args, "check", False) is True or checks):
        if code == 0:
            return Response("passed", content)
        return Response("failed", content, [domain_envelope.error(r) for r in reasons or ["the check failed"]])
    if code:
        return Response("refused", content, [domain_envelope.error(r) for r in reasons or ["refused"]])
    return Response("returned" if own else "done", content)


def exit_of(response):
    """The exit of a command that gave `response` (decision 0156): 1 only when it crashed (broken), else 0, a
    refusal and a failed check included; what it means is its outcome's."""
    return 1 if response.outcome == "broken" else 0


def said(tool, text):
    """A refusal's line on stderr: `<tool>: <text>`, or the text alone when it names its command already."""
    return "%s\n" % (text if text.startswith(tool + " ") else "%s: %s" % (tool, text))


def _handled(handler, args):
    """What `handler(args)` returns, or the exit it stopped the program with, its message on stderr."""
    try:
        return handler(args)
    except SystemExit as stop:
        if stop.code is None or isinstance(stop.code, int):
            return stop.code
        sys.stderr.write("%s\n" % stop.code)
        return 1


def respond(tool, handler, args, checks=False, names=None):
    """Run `handler(args)` and give its exit, its outcome said; under `args.json` print its response's envelope on
    stdout."""
    spell = spelling(getattr(args, "parser", None), names)
    hook = getattr(args, "hook", False)
    if not getattr(args, "json", False):
        try:
            result = _handled(handler, args)
        except Refused as why:
            sys.stderr.write(said(tool, why.spelled(spell)))
            _answer(domain_envelope.refused(why), False, hook)
            return 1 if hook else 0
        response = _read(result, result if isinstance(result, int) else 0, "", "", args, checks)
        _answer(response, False, hook)
        return result if hook and not isinstance(result, Response) else exit_of(response)
    out, err = io.StringIO(), _Tee(sys.stderr)
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            result = _handled(handler, args)
        response = _read(result, result if isinstance(result, int) else 0, out.getvalue(), err.getvalue(), args,
                         checks)
    except Refused as why:
        sys.stderr.write(said(tool, why.spelled(spell)))
        response = domain_envelope.refused(why)
        response.content = _content(out.getvalue(), getattr(args, "own_json", False))
    except Exception as exc:  # noqa: BLE001 -- a failure outside the domain: broken, said on stderr too
        traceback.print_exc()
        sys.stderr.write(said(tool, str(exc)))
        response = domain_envelope.broken(exc)
    _answer(response, True, hook)
    return exit_of(response)
