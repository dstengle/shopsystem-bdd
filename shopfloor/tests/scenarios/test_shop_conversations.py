"""features/shop-conversations.feature, generated from spec/capabilities/shop-conversations.md: every scenario, bound by world_four's `bind`. Its steps are re-keyed for the CLI adapter by requested.py; their handlers are shop_conversations_handlers' (`work converse` run with a stand-in `claude` as the shop agent). An id still in the capability's `unbuilt:` runs as an expected failure."""
from pytest_bdd import scenarios

from .conftest import ROOT
from .world_four import bind

bind(globals(), ROOT)

scenarios("shop-conversations.feature")
