"""Pass 7 round 13: DeepWellClient draws the ten-pull result when getState fails after a bulk."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round15 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEEP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"

SHIM = base.SHIM.replace(
    "getState.InvokeServer = function() return STATE end",
    """local GETSTATE_FAIL = false
local GETSTATE_CALLS = 0
getState.InvokeServer = function()
  GETSTATE_CALLS += 1
  if GETSTATE_FAIL then error("state unavailable") end
  return STATE
end""",
)

SETUP = base.SETUP + r"""
local function findText(root, prefix)
  for _, c in ipairs(root:GetChildren()) do
    if type(c.Text) == "string" and c.Text:sub(1, #prefix) == prefix then return c end
  end
  return nil
end
local balanceLabel = findText(screen, "SHARDS")
local pityLabel = findText(screen, "PITY")
local costLabel = findText(screen, "COST")
want(balanceLabel ~= nil and pityLabel ~= nil and costLabel ~= nil, "Deep Well labels exist")
"""

SPEC_FALLBACK = r"""
GETSTATE_FAIL = true
pull10.Activated:Fire()
want(summary.Visible == true, "bulk summary opens")
want(balanceLabel.Text == "SHARDS 550", "fallback draws 550 dust, got " .. tostring(balanceLabel.Text))
want(string.find(pityLabel.Text, "2/40", 1, true) ~= nil, "fallback draws pityA 2/40: " .. tostring(pityLabel.Text))
want(string.find(pityLabel.Text, "0/200", 1, true) ~= nil, "fallback draws pityS 0/200: " .. tostring(pityLabel.Text))
want(GETSTATE_CALLS >= 1, "bulk tried getState")
print("PASS7 R13 FALLBACK OK")
"""

SPEC_FRESH = r"""
GETSTATE_FAIL = false
STATE = { dust = 777, cost = 50, pityA = 9, pityS = 2, collection = { miner = 2 } }
pull10.Activated:Fire()
want(summary.Visible == true, "bulk summary opens")
want(balanceLabel.Text == "SHARDS 777", "fresh getState wins when it answers, got " .. tostring(balanceLabel.Text))
want(string.find(pityLabel.Text, "9/40", 1, true) ~= nil, "fresh pityA drawn: " .. tostring(pityLabel.Text))
print("PASS7 R13 FRESH OK")
"""


class MapPass7Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")

    def test_bulk_getstate_failure_has_a_result_fallback(self) -> None:
        pull10 = self.raw[self.raw.index("pull10.Activated:Connect"):self.raw.index("summary.Activated:Connect")]
        self.assertIn("local after = result.pityAfter or {}", pull10)
        self.assertIn("applyState({ dust = result.dust, cost = 450, pityA = after.A or 0, pityS = after.S or 0, collection = result.collection or state.collection })", pull10)
        self.assertLess(pull10.index("if okState then"), pull10.index("local after = result.pityAfter or {}"))
        self.assertLess(pull10.index("local after = result.pityAfter or {}"), pull10.index("tickDust(before, result.dust)"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__DEEP_SOURCE__", self.raw.rstrip().removesuffix('return "DeepWellClient ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "deep713.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_bulk_getstate_failure_still_draws_dust_and_pity(self) -> None:
        self.run_headless(SPEC_FALLBACK, "PASS7 R13 FALLBACK OK")

    def test_bulk_getstate_success_draws_the_fresh_state(self) -> None:
        self.run_headless(SPEC_FRESH, "PASS7 R13 FRESH OK")


if __name__ == "__main__":
    unittest.main()
