"""Pass 6 round 16: Guidance.sweepCheck counts every seam from Seams.all once."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round18 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDANCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"

HELPERS = r"""
local function seamModel(tier, spent, cavern)
  return {
    IsA = function(_, class) return class == "Model" end,
    GetAttribute = function(_, key)
      if key == "Cavern" then return cavern == true end
      if key == "Pocket" then return false end
      if key == "SeamTier" then return tier end
      if key == "Spent" then return spent end
      return nil
    end,
  }
end
local function sweepProfile()
  local g = guideProfile(9, true)
  g.daily = {
    { win = math.floor(os.time() / 900), have = 0, paid = false },
    { win = math.floor(os.time() / 1200), have = 0, paid = false },
    { win = math.floor(os.time() / 1800), have = 0, paid = false },
  }
  return g
end
"""

SPEC_SEAMS = HELPERS + r"""
local m1 = seamModel("timber", true, false)
local m2 = seamModel("timber", true, false)
local m3 = seamModel("timber", true, false)
local entries = { { model = m1 }, { model = m2 }, { model = m3 }, { model = m1 } }
local RS = {
  WaitForChild = function(_, name)
    if name == "Shared" then
      return { WaitForChild = function(_, n)
        if n == "Seams" then return { all = function() return entries end } end
        error("no shared " .. tostring(n))
      end }
    end
    error("no replicated " .. tostring(name))
  end,
}
local oldGet = game.GetService
game.GetService = function(self, name)
  if name == "ReplicatedStorage" then return RS end
  return oldGet(self, name)
end
local p = newPlayer("SweepAll", 621)
PROFILES[621] = { guide = sweepProfile() }
PlayersMock.list = { p }
Guidance.start()
runTick()
want(PROFILES[621].guide.daily[3].have == 1, "seams outside BETA_Nodes count, got " .. tostring(PROFILES[621].guide.daily[3].have))
want(PROFILES[621].guide.sweepTier == "timber", "sweep tier is timber, got " .. tostring(PROFILES[621].guide.sweepTier))
print("PASS6 R16 SEAMS OK")
"""

SPEC_DUPLICATE = HELPERS + r"""
local m1 = seamModel("timber", true, false)
local m2 = seamModel("timber", true, false)
local entries = { { model = m1 }, { model = m1 }, { model = m1 }, { model = m2 } }
local RS = {
  WaitForChild = function(_, name)
    if name == "Shared" then
      return { WaitForChild = function(_, n)
        if n == "Seams" then return { all = function() return entries end } end
        error("no shared " .. tostring(n))
      end }
    end
    error("no replicated " .. tostring(name))
  end,
}
local oldGet = game.GetService
game.GetService = function(self, name)
  if name == "ReplicatedStorage" then return RS end
  return oldGet(self, name)
end
local p = newPlayer("SweepDup", 622)
PROFILES[622] = { guide = sweepProfile() }
PlayersMock.list = { p }
Guidance.start()
runTick()
want(PROFILES[622].guide.daily[3].have == 0, "two unique seams repeated do not clear a tier, got " .. tostring(PROFILES[622].guide.daily[3].have))
print("PASS6 R16 DUP OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GUIDANCE.read_text(encoding="utf-8")

    def test_sweep_check_reads_seams_all_with_a_seen_guard(self) -> None:
        sweep = self.raw[self.raw.index("local function sweepCheck"):self.raw.index("local function payDaily")]
        self.assertIn("local seen = {}", sweep)
        self.assertIn('WaitForChild("Seams")', sweep)
        self.assertIn("SeamList.all", sweep)
        self.assertIn("gotAll = true", sweep)
        self.assertIn("note(entry.model or entry)", sweep)
        self.assertIn('workspace:FindFirstChild("BETA_Nodes")', sweep)
        self.assertIn("if changed then", sweep)
        self.assertIn("stash(player, s, true)", sweep)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__GUIDE_SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "guide16.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_seams_outside_beta_nodes_clear_a_tier(self) -> None:
        self.run_headless(SPEC_SEAMS, "PASS6 R16 SEAMS OK")

    def test_repeated_entries_do_not_count_as_extra_seams(self) -> None:
        self.run_headless(SPEC_DUPLICATE, "PASS6 R16 DUP OK")


if __name__ == "__main__":
    unittest.main()
