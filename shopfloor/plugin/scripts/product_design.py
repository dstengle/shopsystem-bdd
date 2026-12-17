"""The designers port of a slice run (product r159-r161, i1694; decision 0219): the behaviour of the entry use case of a
delegated slice designed by the plugin agent bound to designers.design slice, the call the person makes when the slice
run is involved, kept by it as a design-decision with its reasons. The agent the graph adapter contract binds to the
operation runs headless in the context folder (context_ports' `dispatched`), the slice designer with read-only grants
where the contract binds none, as the product's shop need hold no graph adapter contract; its reply ends with the line
`design-decision: <id>`. A run that ends in an error, or a reply without that line, fails the request, naming the
slice (`Refused`)."""
import context_ports

OPERATION = context_ports.DESIGN_SLICE
DEFAULT = {"agent": "slice-designer", "permission_mode": "dontAsk",
           "allowed_tools": ["Read", "Glob", "Grep", "Bash(python3:*)", "Bash(git:*)", "Bash(grep:*)", "Bash(sed -n:*)",
                             "Bash(head:*)"]}


def design_slice(root, ident, entry, run=None):
    """The design-decision a designer keeps for the behaviour of the entry use case of the slice `ident`, whose
    product entry is `entry` (its job, its use case name, the bounded context that holds it)."""
    return context_ports.dispatched(root, OPERATION, ident, (
        "Design the behaviour of the use case %s, the entry use case of the slice %s of the job %s, which the bounded "
        "context %s holds: what it does for the actor of the job, as the person would decide it, and keep that call "
        "with its reasons as a design-decision (`shop work decision`). End your reply with the line "
        "`design-decision: <its id>`.") % (entry.get("use_case"), ident, entry.get("job"), entry.get("context")),
        run=run, default=DEFAULT, kind="slice")
