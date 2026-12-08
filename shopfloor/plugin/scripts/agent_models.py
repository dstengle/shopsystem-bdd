"""The agent model of each agent role (i1224, batches r248-r252, shop r23, measurement r17): the table `[agents]` of the
delivery settings names the model each role's agent runs on, `implementer = "haiku"`, one of `VARIANTS`; a role it does
not name runs on what the plugin's agent definitions say (`DEFAULTS`: opus, the runner haiku). `models`, the model of
every role a settings file's data gives; `ROLE_OF`, the role of the agent a batch step dispatches (the judgement steps
the judge's, a refused `finish task` the fixer's, `fix task` the implementer's: its task's own agent merges a
conflicting branch or amends an uncited commit, i1239); `problems`, the agent roles of `[agents]` whose model is outside the
delivery settings form, each named with what is wrong."""
import tomllib

from plumbing import layout

VARIANTS = ("haiku", "sonnet", "opus")
DEFAULTS = {"implementer": "opus", "fixer": "opus", "reviewer": "opus", "shaper": "opus", "judge": "opus",
            "runner": "haiku"}
ROLE_OF = {"build task": "implementer", "fix finding": "fixer", "finish task": "fixer", "review change": "reviewer",
           "park item": "judge", "fix task": "implementer", "look at failure": "judge", "abandon batch": "judge",
           "prepare task": "judge", "submit batch": "judge"}


def conforms(value):
    return value in VARIANTS


def table(data):
    found = data.get("agents")
    return found if isinstance(found, dict) else {}


def models(data):
    """{role: model} of every agent role: the settings' model where it conforms, else the role's default."""
    given = table(data)
    return {role: given[role] if conforms(given.get(role)) else model for role, model in DEFAULTS.items()}


def read(root):
    """The settings file's data of `root`'s context, {} when it has none or it is no TOML."""
    path = layout.located(root).delivery
    try:
        return tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    except (tomllib.TOMLDecodeError, UnicodeDecodeError):
        return {}


def of_root(root):
    return models(read(root))


def problems(data):
    """[(role, message)] of each agent role `[agents]` holds whose model is none of `VARIANTS` (shop r23); a key that is no
    agent role is no part of it."""
    return [(role, "the agent model %r of %s is none of %s" % (model, role, ", ".join(VARIANTS)))
            for role, model in table(data).items() if role in DEFAULTS and not conforms(model)]
