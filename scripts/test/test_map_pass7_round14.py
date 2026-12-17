"""Pass 7 round 14: DeepWellClient refreshes state when the ten-pull is refused."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass7_round13 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEEP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"

SPEC_REFUSED = r"""
PULL_RESULTS[10] = { ok = false, cost = 450, dust = 100 }
STATE = { dust = 120, cost = 50, pityA = 7, pityS = 1, collection = { miner = 1 } }
GETSTATE_FAIL = false
GETSTATE_CALLS = 0
pull10.Activated:Fire()
want(GETSTATE_CALLS >= 1, "refused ten pull asks getState, calls " .. tostring(GETSTATE_CALLS))
want(balanceLabel.Text == "SHARDS 120", "fresh balance drawn, got " .. tostring(balanceLabel.Text))
want(string.find(pityLabel.Text, "7/40", 1, true) ~= nil, "fresh pityA drawn: " .. tostring(pityLabel.Text))
want(string.find(pityLabel.Text, "1/200", 1, true) ~= nil, "fresh pityS drawn: " .. tostring(pityLabel.Text))
want(costLabel.Text == "NEED 450 SHARDS  (100)", "cost line names the refusal, got " .. tostring(costLabel.Text))
want(summary.Visible == false, "refused bulk opens no summary")
print("PASS7 R14 REFUSED OK")
"""

SPEC_STALE = r"""
PULL_RESULTS[10] = { ok = false, cost = 450, dust = 90 }
GETSTATE_FAIL = true
GETSTATE_CALLS = 0
pull10.Activated:Fire()
want(GETSTATE_CALLS >= 1, "refused ten pull still tries getState")
want(costLabel.Text == "NEED 450 SHARDS  (90)", "cost line still shows the refusal, got " .. tostring(costLabel.Text))
want(summary.Visible == false, "failed refresh opens no summary")
print("PASS7 R14 STALE OK")
"""


class MapPass7Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")

    def test_bulk_refusal_refreshes_state_before_the_cost_line(self) -> None:
        pull10 = self.raw[self.raw.index("pull10.Activated:Connect"):self.raw.index("summary.Activated:Connect")]
        refused = pull10[pull10.index("if not result.ok then"):pull10.index("local before = state.dust or 0")]
        self.assertIn("return getState:InvokeServer()", refused)
        self.assertIn("applyState(fresh)", refused)
        self.assertIn('costLabel.Text = "NEED "', refused)
        self.assertLess(refused.index("return getState:InvokeServer()"), refused.index('costLabel.Text = "NEED "'))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__DEEP_SOURCE__", self.raw.rstrip().removesuffix('return "DeepWellClient ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "deep714.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_refused_ten_pull_applies_fresh_state(self) -> None:
        self.run_headless(SPEC_REFUSED, "PASS7 R14 REFUSED OK")

    def test_refused_ten_pull_survives_a_failed_refresh(self) -> None:
        self.run_headless(SPEC_STALE, "PASS7 R14 STALE OK")


if __name__ == "__main__":
    unittest.main()
