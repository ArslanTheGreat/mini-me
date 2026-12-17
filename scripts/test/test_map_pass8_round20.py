"""Pass 8 round 20: a new pull cancels the old DeepWell dust counter tick."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass7_round13 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEEP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"

SPEC_RACE = r"""
GETSTATE_FAIL = true
local function single(dust)
  return { ok = true, rank = "A", duplicate = false, refund = 0,
    girl = { id = "miner", name = "Mica Vale", role = "MINER", line = "A steady hand." },
    dust = dust, cost = 50, pityAfter = { A = 1, S = 0 } }
end
PULL_RESULTS[1] = single(900)
table.clear(SPAWNED)
pull1.Activated:Fire()
want(#SPAWNED == 1, "first pull queues one dust tick, got " .. tostring(#SPAWNED))
local first = SPAWNED[1]
local co1 = coroutine.create(first.fn)
local ok1, err1 = coroutine.resume(co1, table.unpack(first.args or {}))
want(ok1, "first tick step ok: " .. tostring(err1))
table.clear(SPAWNED)
PULL_RESULTS[1] = single(700)
pull1.Activated:Fire()
want(#SPAWNED == 1, "second pull queues one dust tick, got " .. tostring(#SPAWNED))
local second = SPAWNED[1]
local co2 = coroutine.create(second.fn)
while coroutine.status(co2) ~= "dead" do
  local okB, errB = coroutine.resume(co2, table.unpack(second.args or {}))
  want(okB, "new tick ok: " .. tostring(errB))
end
while coroutine.status(co1) ~= "dead" do
  local okA, errA = coroutine.resume(co1)
  want(okA, "old tick stops cleanly: " .. tostring(errA))
end
want(dustLabel.Text == "700 SHARDS", "newest pull balance wins, got " .. tostring(dustLabel.Text))
print("PASS8 R20 RACE OK")
"""


class MapPass8Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")
        self.tick = self.raw[self.raw.index("local function tickDust"):self.raw.index("local function applyState")]

    def test_tick_dust_uses_a_token(self) -> None:
        self.assertIn("local dustToken = 0", self.raw)
        self.assertIn("dustToken += 1", self.tick)
        self.assertIn("local token = dustToken", self.tick)
        self.assertLess(self.raw.index("local dustToken = 0"), self.raw.index("local function tickDust"))

    def test_old_tick_stops_before_the_loop_and_before_the_final_write(self) -> None:
        self.assertEqual(2, self.tick.count("if token ~= dustToken then return end"))
        guard = self.tick.index("if token ~= dustToken then return end")
        self.assertLess(self.tick.index("while n < 12 do"), guard)
        self.assertLess(guard, self.tick.index("n += 1", guard))
        self.assertLess(self.tick.rindex("if token ~= dustToken then return end"), self.tick.index('dustLabel.Text = string.format("%d SHARDS", to)'))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__DEEP_SOURCE__", self.raw.rstrip().removesuffix('return "DeepWellClient ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "deep820.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_late_old_tick_does_not_overwrite_the_newest_balance(self) -> None:
        self.run_headless(SPEC_RACE, "PASS8 R20 RACE OK")


if __name__ == "__main__":
    unittest.main()
