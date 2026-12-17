"""Pass 9 round 2: DeepWellClient retries a failed refusal refresh more than once."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass7_round13 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEEP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"

SHIM = base.SHIM.replace(
    """  if GETSTATE_FAIL then error("state unavailable") end""",
    """  if GETSTATE_FAIL then error("state unavailable") end
  if GETSTATE_FAIL_MORE > 0 then
    GETSTATE_FAIL_MORE -= 1
    error("state unavailable")
  end""",
).replace(
    "local GETSTATE_FAIL = false",
    "local GETSTATE_FAIL = false\nlocal GETSTATE_FAIL_MORE = 0",
)

SPEC_RETRY_TWICE = r"""
PULL_RESULTS[10] = { ok = false, cost = 450, dust = 90 }
GETSTATE_FAIL_MORE = 2
STATE.dust = 120
STATE.pityA = 7
STATE.pityS = 1
table.clear(DELAYED)
pull10.Activated:Fire()
want(GETSTATE_CALLS >= 1, "first refusal refresh tried getState")
want(#DELAYED == 1, "first failed refresh queues one retry, got " .. tostring(#DELAYED))
runDelay(1)
want(#DELAYED == 2, "second failed refresh queues a third try, got " .. tostring(#DELAYED))
want(balanceLabel.Text ~= "SHARDS 120", "balance waits while getState still fails")
runDelay(2)
want(balanceLabel.Text == "SHARDS 120", "third refresh applies the fresh balance, got " .. tostring(balanceLabel.Text))
want(string.find(pityLabel.Text, "7/40", 1, true) ~= nil, "fresh pityA drawn: " .. tostring(pityLabel.Text))
want(#DELAYED == 2, "retry stops after the successful refresh")
print("PASS9 R2 RETRY TWICE OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")
        self.helper = self.raw[self.raw.index("local function retryRefresh()"):self.raw.index("pull1.Activated:Connect")]

    def test_retry_helper_repeats_until_a_state_table_lands(self) -> None:
        self.assertNotIn("local attempt = 0", self.helper)
        self.assertNotIn("attempt += 1", self.helper)
        self.assertNotIn("if attempt < 10 then", self.helper)
        self.assertIn('if ok and type(fresh) == "table" then', self.helper)
        self.assertIn("step()", self.helper)
        self.assertLess(self.helper.index('if ok and type(fresh) == "table" then'), self.helper.index("applyState(fresh)"))
        self.assertLess(
            self.helper.index("applyState(fresh)"),
            self.helper.index("step()", self.helper.index("applyState(fresh)")),
        )

    def test_retry_keeps_the_token_guard_and_pass8_phrases(self) -> None:
        for phrase in (
            "local function retryRefresh()",
            "refreshToken += 1",
            "local token = refreshToken",
            "task.delay(1, function()",
            "if token ~= refreshToken then return end",
            "return getState:InvokeServer()",
            "applyState(fresh)",
        ):
            self.assertIn(phrase, self.helper, phrase)
        self.assertIn("local function step()", self.helper)
        self.assertLess(self.helper.index("local function step()"), self.helper.index("step()\nend"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__DEEP_SOURCE__", self.raw.rstrip().removesuffix('return "DeepWellClient ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "deep92.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_failed_refusal_refresh_retries_twice_then_draws(self) -> None:
        self.run_headless(SPEC_RETRY_TWICE, "PASS9 R2 RETRY TWICE OK")


if __name__ == "__main__":
    unittest.main()
