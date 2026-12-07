"""Handlers of a batch step that names the agent model of its role (batches r248-r252, i1224): an agent model given is
a variant the role's default is not, in the order given (`VARIANTS`: sonnet, then haiku), an agent role has the
agent model its last Given says (it has one), and the settings file holding the role is the world's `.shop/delivery.toml`
with an `[agents]` table naming the role's model; `no settings file holds an implementer`, one with no `[agents]`.
The Thens read the step `work batch advance` returned: its `agent model`, the variant of the model the scenario names,
or, of a model no Given gave, the variant the step names, which `the variant of the agent model a1 is ...` then reads."""
import sys

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
VARIANTS = ("sonnet", "haiku")
ROLES = ("implementer", "fixer", "reviewer", "shaper", "judge", "runner")


def first(template, term):
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _world(step):
    return step.context.setdefault("agent_models", {"models": {}, "roles": {}, "kinds": {}, "held": []})


def _settings(step):
    """The settings file: the world's, with `[agents]` naming each held role's model."""
    w = _world(step)
    rows = ['%s = "%s"\n' % (w["kinds"][name], w["models"][w["roles"][name]]) for name in w["held"] if w["roles"].get(name)]
    step.context["delivery"] = T.DELIVERY + ("[agents]\n" + "".join(rows) if rows else "")


@four("GivenK", "agent model", *BOTH)
def given_model(step):
    models = _world(step)["models"]
    models[step.names[0]] = VARIANTS[len(models) % len(VARIANTS)]


for _role in ROLES:
    @four("GivenK", _role, *BOTH)
    def given_role(step):
        _world(step)["roles"].setdefault(step.names[0], None)
        _world(step)["kinds"][step.names[0]] = step.kind


def _role_of(step, kind, name):
    return kind if kind in ROLES and name in _world(step)["roles"] else None


@first("GivenDoes", "has")
def role_has_model(step):
    """`the implementer i2 has the agent model a1`: the role's one model, the last given."""
    found = parts(step)
    if len(found) != 2 or found[1][0] != "agent model" or not _role_of(step, *found[0]):
        return False
    w = _world(step)
    w["roles"][found[0][1]] = found[1][1]
    _settings(step)


@first("GivenDoes", "holds")
def settings_holds_role(step):
    """`the settings file s1 holds the implementer i2`; `no settings file holds an implementer`: the world's own."""
    if step.text.startswith("no settings file holds an ") and step.text.split()[-1] in ROLES:
        step.context["delivery"] = T.DELIVERY
        return
    found = parts(step)
    if len(found) != 2 or found[0][0] != "settings file" or not _role_of(step, *found[1]):
        return False
    _world(step)["held"].append(found[1][1])
    _settings(step)


@first("ThenPrints", "`work`")
def returns_model(step):
    """`the batches service returns the agent model a2`: the step's `agent model` is its variant."""
    kind, name = parts(step)[-1]
    if kind != "agent model" or "polled" not in step.context:
        return False
    content = step.context["polled"]["content"]
    models = _world(step)["models"]
    if name in models:
        assert content.get("agent model") == models[name], (step.text, models, content)
    else:
        assert content.get("agent model"), (step.text, content)
        models[name] = content["agent model"]


@four("ThenK_A", "agent model", *BOTH)
def variant_is(step):
    """`the variant of the agent model a1 is `opus``."""
    assert _world(step)["models"].get(step.names[0]) == step.values[0].strip("`"), (step.text, _world(step))
