"""`work batch findings --reply <file>` (reviews.read, review-guarantees r23, r24, i1658): a reply of a review read
alone in the findings form (batch_findings_form's `reply`), with no batch to check it against. A reply in the form
returns each of its review findings with its grade, triage, title, item and place (`- where:`), with its verdict and
its earlier findings' statuses, each finding printed `<triage>: <title> (<place>)`; a reply out of it is refused at
once with the `reply outside the findings form` reason, naming the reply (`file:<path>`) and every slip in it, as
`work batch reviewed` refuses one (r19). A reply that is not a readable UTF-8 file is refused naming it."""
from dataclasses import asdict
from pathlib import Path

import batch_findings_form as form
from plumbing.domain_envelope import Response
from plumbing.shop_files import Refused


def read(reply):
    """The response of the reply file `reply`, a relative one read from the current directory."""
    path = Path(reply).resolve()
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as why:
        raise Refused("{names}: no reply can be read: %s" % why, reason="reply not readable",
                      names=["file:%s" % path]) from None
    slip = form.Slips()
    verdict, findings, earlier = form.reply(text, slip)
    slip.refuse(str(path))
    for f in findings:
        print("%s: %s (%s)" % (f.triage, f.title, f.where or "-"))
    return Response("returned", {"reply": str(path), "verdict": verdict, "earlier": earlier,
                                 "findings": [{k: v for k, v in asdict(f).items() if k != "fid"} for f in findings]})


def cmd_findings(args):
    return read(args.reply)


def add_parser(cmds):
    s = cmds.add_parser("findings", help="read a review's reply in the findings form: the triage and the place of each "
                                         "of its findings, or every slip of a reply outside the form")
    s.add_argument("--reply", required=True, help="the reply's file, its text as pr-reviewer gave it")
