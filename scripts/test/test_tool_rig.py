"""Pass 111: the tool rig must never touch a real player, and must cover all five tools.

The rig runs in a place with no player in it, on an R6 dummy it builds itself. These tests read the rig source
and run its refusal path through the runner with the bridge stubbed out, so they need no Studio.
"""

from __future__ import annotations

import re
import subprocess
import sys
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RIG_DIR = ROOT / "projects" / "hidden-gems-beta" / "scripts" / "rig"
RIG = RIG_DIR / "tool_tests.luau"
RUNNER = RIG_DIR / "run_tool_tests.py"

TOOLS = ("sack", "lantern", "spyglass", "shield", "bandage")
TEST_NAMES = ("1 shape", "2 equip", "3 cooldown", "4 ownership", "5 no button")


class ToolRigSource(unittest.TestCase):
    def setUp(self) -> None:
        self.text = RIG.read_text(encoding="utf-8")

    def test_rig_exists_and_is_a_single_luau_script(self) -> None:
        self.assertTrue(RIG.exists())
        self.assertIn('local MODE = "__MODE__"', self.text)

    def test_guard_line_is_exact(self) -> None:
        self.assertIn(
            "[%s] REFUSED: %d player(s) in the server (%s); the tool rig only runs in a place with no player",
            self.text,
        )
        self.assertIn("refuseIfPlayers", self.text)
        self.assertIn("102583151469622", self.text, "the rig must name the BETA place it refuses to test in")

    def test_refusal_happens_before_any_change(self) -> None:
        guard_call = self.text.index("if refuseIfPlayers(")
        dummy_build = self.text.index("local function buildDummy")
        self.assertLess(guard_call, dummy_build, "the guard must run before the dummy is built")

    def test_builds_its_own_dummy(self) -> None:
        self.assertIn('model.Name = "RigDummy"', self.text)
        self.assertIn("RigType = Enum.HumanoidRigType.R6", self.text)

    def test_no_real_player_is_touched(self) -> None:
        code = "\n".join(
            line for line in self.text.splitlines() if not line.strip().startswith("--")
        )
        self.assertNotIn("GetPlayers()[1]", code)
        self.assertNotIn("LocalPlayer", code.split("local localPlayer = Players.LocalPlayer")[0])

    def test_all_five_tools_and_five_tests(self) -> None:
        self.assertIn('local IDS = { "sack", "lantern", "spyglass", "shield", "bandage" }', self.text)
        for tool in TOOLS:
            self.assertIn(f'"{tool}"', self.text)
        for name in TEST_NAMES:
            self.assertIn(f'"{name}', self.text)
        for tool in TOOLS:
            self.assertIn(f'watch = {{ sack = "Haul", lantern = "LanternOn"', self.text)
            break

    def test_reads_the_five_job_attributes(self) -> None:
        for attribute in ("Haul", "LanternOn", "SpyglassOn", "Blocking", "Bandaged"):
            self.assertRegex(self.text, rf'\w+ = "{attribute}"')

    def test_checks_shape_rules_from_the_brief(self) -> None:
        for rule in ("RequiresHandle", "CanCollide", "Massless", "< 600", "Handle"):
            self.assertIn(rule, self.text, f"the shape test must check {rule}")

    def test_skips_instead_of_faking(self) -> None:
        self.assertIn('skip(string.format("%s %s", name, id), "Tools module not in the place")', self.text)
        self.assertIn('skip(string.format("3 cooldown %s", id)', self.text)


class ToolRigRunner(unittest.TestCase):
    """Run the runner in-process with the bridge stubbed, so no Studio is needed."""

    @staticmethod
    def _run_runner(refusal: str) -> int:
        import importlib.util
        import types

        package = types.ModuleType("playtest")
        bridge = types.ModuleType("playtest.mcp_http_bridge")

        def call(*_a, **_k):
            return {}

        def result_text(_payload):
            return refusal

        bridge.call = call
        bridge.result_text = result_text
        package.mcp_http_bridge = bridge
        saved = {name: sys.modules.get(name) for name in ("playtest", "playtest.mcp_http_bridge")}
        sys.modules["playtest"] = package
        sys.modules["playtest.mcp_http_bridge"] = bridge
        import os

        saved_env = {k: os.environ.get(k) for k in ("ROBLOX_MCP_BRIDGE_URL", "ROBLOX_MCP_BRIDGE_TOKEN", "HG_STUDIO_ID")}
        os.environ["ROBLOX_MCP_BRIDGE_URL"] = "http://localhost:1"
        os.environ["ROBLOX_MCP_BRIDGE_TOKEN"] = "stub"
        os.environ["HG_STUDIO_ID"] = "stub"
        saved_argv = sys.argv
        sys.argv = [str(RUNNER)]
        try:
            spec = importlib.util.spec_from_file_location("hg_run_tool_tests", RUNNER)
            module = importlib.util.module_from_spec(spec)
            assert spec.loader is not None
            spec.loader.exec_module(module)
            return module.main()
        finally:
            sys.argv = saved_argv
            for key, value in saved_env.items():
                if value is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = value
            for name, value in saved.items():
                if value is None:
                    sys.modules.pop(name, None)
                else:
                    sys.modules[name] = value

    def test_runner_exits_three_on_a_refusal(self) -> None:
        refusal = (
            "[ToolRig] REFUSED: 1 player(s) in the server (Master); "
            "the tool rig only runs in a place with no player"
        )
        self.assertEqual(self._run_runner(refusal), 3)

    def test_runner_counts_skip_as_not_a_failure(self) -> None:
        text = RUNNER.read_text(encoding="utf-8")
        self.assertIn("return 0 if not failed else 1", text)
        self.assertIn("skip_line", text)
        self.assertNotIn("assert False", text)


if __name__ == "__main__":
    unittest.main()
