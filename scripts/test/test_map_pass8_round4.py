"""Pass 8 round 4: a failed refusal refresh retries getState once after a short delay."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass7_round13 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEEP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"

SPEC_RETRY = r"""
PULL_RESULTS[10] = { ok = false, cost = 450, dust = 90 }
GETSTATE_FAIL = true
table.clear(DELAYED)
pull10.Activated:Fire()
want(#DELAYED >= 1, "failed refusal refresh schedules a retry timer")
GETSTATE_FAIL = false
STATE.dust = 120
STATE.pityA = 7
STATE.pityS = 1
runDelay(1)
want(balanceLabel.Text == "SHARDS 120", "retry applies fresh balance, got " .. tostring(balanceLabel.Text))
want(string.find(pityLabel.Text, "7/40", 1, true) ~= nil, "retry applies fresh pityA: " .. tostring(pityLabel.Text))
want(string.find(pityLabel.Text, "1/200", 1, true) ~= nil, "retry applies fresh pityS: " .. tostring(pityLabel.Text))
-- Pass 10 round 5 (7beb725a): applyState resets the cost line to the default after a refusal.
want(costLabel.Text == "COST 50 PER PULL", "fresh state resets the cost line, got " .. tostring(costLabel.Text))
print("PASS8 R4 RETRY OK")
"""


class MapPass8Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")

    def test_retry_helper_rechecks_state_after_a_delay(self) -> None:
        helper = self.raw[self.raw.index("local function retryRefresh()"):self.raw.index("pull1.Activated:Connect")]
        self.assertIn("refreshToken += 1", helper)
        self.assertIn("local token = refreshToken", helper)
        self.assertIn("task.delay(1, function()", helper)
        self.assertIn("if token ~= refreshToken then return end", helper)
        self.assertIn("return getState:InvokeServer()", helper)
        self.assertIn("applyState(fresh)", helper)

    def test_both_refusal_paths_call_the_retry_helper(self) -> None:
        single = self.raw[self.raw.index("pull1.Activated:Connect"):self.raw.index("pull10.Activated:Connect")]
        bulk = self.raw[self.raw.index("pull10.Activated:Connect"):self.raw.index("summary.Activated:Connect")]
        self.assertIn("retryRefresh()", single)
        self.assertIn("retryRefresh()", bulk)
        refused_bulk = bulk[bulk.index("if not result.ok then"):bulk.index("local before = state.dust or 0")]
        self.assertIn("return getState:InvokeServer()", refused_bulk)
        self.assertIn("applyState(fresh)", refused_bulk)
        self.assertIn('costLabel.Text = "NEED "', refused_bulk)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__DEEP_SOURCE__", self.raw.rstrip().removesuffix('return "DeepWellClient ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "deep84.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_failed_refusal_refresh_retries_and_draws_fresh_state(self) -> None:
        self.run_headless(SPEC_RETRY, "PASS8 R4 RETRY OK")


if __name__ == "__main__":
    unittest.main()
