"""The table of the conversation routes (shop-conversations r30, r31, i1872, decision 0221): what the node run that
answers a conversation message on each route is told and permitted, beside the node bindings of shop.converse. A row
is the agent the answer runs, its permission mode, the tools its route permits and its instructions to the agent; the
node run denies every tool call its route does not permit (`binding`). On `build` the message is not answered but
picked, so its row is the picking node's, read-only, and its instructions are never sent.

A route that only reads (recall, release) is permitted shop's reading commands; one that keeps the person's words
(keep, discuss, ask, decide, session) those of the shop that keep them too, its agent shop-conversant, which declares
no tool that edits or writes a file; investigate the shop's commands that write a record, and Write in the context's
scratch folder alone, for the body of its record: granted as Edit(<scratch>/**), since Claude Code gives a path to Edit
rules alone, which hold for every tool that edits a file, the Write tool its agent declares too, and a Write(<path>)
rule permits no write at all. That folder is given by its absolute path, in Claude Code's form for one, //<path>, of
the context folder the run is of (`granted`): Claude Code reads a relative rule against the folder its agent stands in,
so an agent that had changed folder was denied every write there. decide gives no go-ahead: a go-ahead is the build route's to give
(decision 0221). answer, shape and reports run as the shop agent always has, bypassing permissions: no allow-list, so
their node run denies no tool call."""
from plumbing import layout, plugin_home

READS = ["Read", "Glob", "Grep"]
SHOP = "python3 %s" % (plugin_home.SCRIPTS / "shop")
READING = ["work batch status", "work show", "work listing", "work names", "work backlog", "work directives",
           "work epic roadmap", "work epic show", "work context paths", "measure show", "spec read", "spec explain"]
KEEPING = ["work quote", "work idea", "work directive", "work annotate"]
SCRATCH = "<scratch>"     # the context's scratch folder, its absolute path put in by `granted`


def shop(*commands):
    """The Bash grant of each shop command, its arguments any."""
    return ["Bash(%s %s:*)" % (SHOP, command) for command in commands]


def reads(*more, agent="shop-conversant"):
    """Grants that read, and the more given; its agent one that declares no tool that edits or writes a file."""
    return {"agent": agent, "permission_mode": "dontAsk", "allowed_tools": READS + shop(*READING) + list(more)}


FREE = {"agent": "shop-agent", "permission_mode": "bypassPermissions"}
RELEASE = ("Release nothing: a release is not made from a conversation until it is settled how a conversation asks for "
           "one (item i1894). Say so, and why, and what the person can do instead: run the release in a session.")
ROUTES = {      # {destination: (its grants, its instructions)}
    "recall": (reads(), ("Answer from what the shop's reading commands give (work batch status, work show, work "
                         "listing --search, spec read, work epic roadmap). Change nothing: you are permitted to read "
                         "alone.")),
    "keep": (reads(*shop(*KEEPING)), ("Keep the person's words and no more: first as a quote, then as an idea with "
                                      "the quote for its origin, a directive where they set a standing direction, or "
                                      "a note on the item they speak of. Say what you kept, say where an item covers "
                                      "it already, and ask at most one question.")),
    "discuss": (reads(*shop("work quote")), ("Answer with your recommendation and end in the one question the person "
                                             "has to choose, where there is one. Write at most the quote of their "
                                             "words.")),
    "ask": (reads(*shop("work quote")), ("Put the one question the person has to answer before the message can be "
                                         "taken forward, with your recommendation. Write at most the quote of their "
                                         "words.")),
    "decide": (reads(*shop("work quote", "work annotate", "work decision", "work directive", "work idea")),
               ("Read the reply against the question or proposal the handoff leaves open. Keep the choice as a quote "
                "and write it where it belongs; where it fits none of what was open, ask which it answers.")),
    "shape": (FREE, ("Shape the items the message is about: refine, shape and ready them as the skill shaping-items "
                     "says (%s), and nothing else. Say what became ready, by id and title, or ask your one question.")
              % (plugin_home.SKILLS / "shaping-items" / "SKILL.md")),
    "build": ({"agent": "item-picker", "permission_mode": "dontAsk", "allowed_tools": READS},
              "Pick the items the message asks to be built."),
    "investigate": (reads("Edit(%s/**)" % SCRATCH, *shop("work record", "work idea"), agent="shop-agent"),
                    ("Investigate as asked. Write the body of your record in %s, the only place you may write, and "
                     "keep it with work record --body <that file>. File at most three ideas, the most worth doing, "
                     "and name the rest in the record; answer with what you found and the ideas." % SCRATCH)),
    "reports": (FREE, "Take in or answer the open reports of the product's users, as the message asks."),
    "session": (reads(*shop("work directive")), ("Tell what is in flight and what waits on the person; where they "
                                                 "stop or hold the work, keep that as a directive.")),
    "release": (reads(), RELEASE),
    "answer": (FREE, "Act on the shop as the message asks."),
}


def granted(route, root):
    """The route's grants and instructions for a run of the context folder `root`: its scratch folder by its absolute
    path, the grant in Claude Code's form for one (`Edit(//<path>/**)`), so it holds wherever the agent stands."""
    grants, told = ROUTES[route]
    folder = layout.located(root).scratch.resolve().as_posix()
    if "allowed_tools" in grants:
        tools = [tool.replace("(%s/" % SCRATCH, "(/%s/" % folder) for tool in grants["allowed_tools"]]
        grants = {**grants, "allowed_tools": tools}
    return dict(grants), told.replace(SCRATCH, folder)


def binding(route, node, root):
    """The binding a node run of the context folder `root` answering on the route runs with: the node's own binding,
    its grants the route's."""
    grants, _instructions = granted(route, root)
    held = {key: value for key, value in node.items() if key not in ("permission_mode", "allowed_tools")}
    return {**held, **grants}


TOLD = ("\n\nRun each shop command as `%s <command> ...`, spelled exactly so: your grants permit that spelling alone, and "
        "deny any other.") % SHOP
SEARCH = ('To look for what covers something already, run `work listing shop --search "<words>"`; `work --help` and '
          "any command not named here are denied.")


def commands(grants):
    """The shop commands the grants permit, in their order."""
    prefix = "Bash(%s " % SHOP
    return [tool[len(prefix):-len(":*)")] for tool in grants.get("allowed_tools", []) if tool.startswith(prefix)]


def instructions(route, root):
    """What the route tells its agent in a run of the context folder `root`; where its grants permit shop's commands,
    the one spelling they permit, the commands they permit, taken from them, and how to search."""
    grants, told = granted(route, root)
    permitted = commands(grants)
    if not permitted:
        return told
    listed = ", ".join("`%s`" % command for command in permitted)
    return told + TOLD + " You may run these shop commands alone: %s.\n%s" % (listed, SEARCH)
