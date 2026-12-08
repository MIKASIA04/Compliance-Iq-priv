"""Offline checks for the direct-run GraphRAG safety default."""
from ml.chatbot import _direct_run_uses_graph


def test_direct_run_defaults_to_flat_when_setting_is_missing():
    assert _direct_run_uses_graph({}) is False


def test_direct_run_defaults_to_flat_when_setting_is_false():
    assert _direct_run_uses_graph({"COMPLIANCEIQ_ENABLE_LIVE_GRAPHRAG": "false"}) is False


def test_direct_run_requires_exact_explicit_opt_in():
    assert _direct_run_uses_graph({"COMPLIANCEIQ_ENABLE_LIVE_GRAPHRAG": "1"}) is True
    assert _direct_run_uses_graph({"COMPLIANCEIQ_ENABLE_LIVE_GRAPHRAG": "yes"}) is False
