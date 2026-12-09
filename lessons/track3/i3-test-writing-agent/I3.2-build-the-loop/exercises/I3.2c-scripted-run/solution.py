# --- tests/test_scripted_run.py ---
"""The whole loop with a scripted model, real files, real pytest and real coverage."""
from pathlib import Path

from testpilot.agent import TestAgent
from testpilot.feedback import make_toolbox
from testpilot.llm import Reply, ScriptedModel, ToolCall
from testpilot.samples import PRICING, PRICING_TESTS_FULL, PRICING_TESTS_PARTIAL


def call(n: int, tool: str, **args) -> ToolCall:
    return ToolCall(f"call_{n}", tool, args)


def project(tmp_path: Path) -> Path:
    (tmp_path / "pricing.py").write_text(PRICING)
    return tmp_path


def test_reaches_coverage_target(tmp_path):
    box = make_toolbox(project(tmp_path), "pricing")
    model = ScriptedModel([
        Reply("Reading the module.", (call(1, "read_file", path="pricing.py"),)),
        Reply("First tests.", (call(2, "write_test", name="test_pricing.py", content=PRICING_TESTS_PARTIAL),
                               call(3, "run_tests"))),
        Reply("What is missing?", (call(4, "get_coverage"),)),
        Reply("Covering the rest.", (call(5, "write_test", name="test_pricing.py", content=PRICING_TESTS_FULL),
                                     call(6, "run_tests"))),
    ])
    result = TestAgent(model, box, "pricing", target=90).run()
    assert result.stop_reason == "target_reached"
    assert result.steps == 4 and result.green
    assert result.coverage is not None and result.coverage >= 90
    assert box.calls == ["read_file", "write_test", "run_tests", "get_coverage", "write_test", "run_tests"]
    assert (tmp_path / "tests" / "test_pricing.py").read_text() == PRICING_TESTS_FULL


def test_partial_tests_do_not_stop_the_loop(tmp_path):
    box = make_toolbox(project(tmp_path), "pricing")
    model = ScriptedModel([
        Reply("", (call(1, "write_test", name="test_pricing.py", content=PRICING_TESTS_PARTIAL),
                   call(2, "run_tests"))),
    ])
    result = TestAgent(model, box, "pricing", target=90).run()
    assert result.stop_reason == "model_done"
    assert result.green and result.coverage is not None and result.coverage < 90


def test_red_tests_are_never_success(tmp_path):
    box = make_toolbox(project(tmp_path), "pricing")
    failing = "from pricing import shipping\n\ndef test_wrong():\n    assert shipping(10) == 99\n"
    model = ScriptedModel([
        Reply("", (call(1, "write_test", name="test_pricing.py", content=failing), call(2, "run_tests"))),
    ])
    result = TestAgent(model, box, "pricing", target=0).run()
    assert result.stop_reason == "model_done"
    assert not result.green
