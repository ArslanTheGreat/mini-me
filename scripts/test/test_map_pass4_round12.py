"""Pass 4 round 12: guidance daily progress and paid flags save and load with the profile."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDANCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local Vector3 = {}
local function vec(x, y, z)
  return { X = x or 0, Y = y or 0, Z = z or 0 }
end
Vector3.new = vec

local function signal()
  local s = { handlers = {} }
  function s:Connect(fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end
  function s:Fire(...) for _, fn in ipairs(self.handlers) do fn(...) end end
  return s
end

local workspace = { nodes = nil }
function workspace:FindFirstChild(name)
  if name == "BETA_Nodes" then return self.nodes end
  return nil
end

local function newPlayer(name, userId)
  local p = { Name = name, UserId = userId, _attrs = {} }
  function p:GetAttribute(key) return self._attrs[key] end
  function p:SetAttribute(key, value) self._attrs[key] = value end
  return p
end

local PlayersMock = {
  list = {},
  PlayerAdded = signal(),
  PlayerRemoving = signal(),
  GetPlayers = function(self) return self.list end,
}
game = {
  GetService = function(_, name)
    if name == "Players" then return PlayersMock end
    return {}
  end,
}

local SAVES = 0
local DUST_ADDS = 0
local PROFILES = {}
local saveMock = {
  profile = function(player) return PROFILES[player.UserId] end,
  save = function(player) SAVES += 1 end,
}
local deepMock = {
  addDust = function(player, amount)
    DUST_ADDS += 1
    local n = (player:GetAttribute("DW_Shards") or 0) + amount
    player:SetAttribute("DW_Shards", n)
    return n
  end,
}
script = {
  Parent = {
    WaitForChild = function(_, name, timeout)
      if name == "Save" then return saveMock end
      if name == "DeepWell" then return deepMock end
      error("no sibling " .. tostring(name))
    end,
  },
}
require = function(mod) return mod end
warn = function() end

local SPAWNED = {}
task = {
  spawn = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  defer = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  delay = function(_, fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  wait = function(seconds) return coroutine.yield(seconds or 0) end,
}

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end

local function seamModel(tier, spent)
  return {
    IsA = function(_, class) return class == "Model" end,
    GetAttribute = function(_, key)
      if key == "Cavern" then return true end
      if key == "Pocket" then return false end
      if key == "SeamTier" then return tier end
      if key == "Spent" then return spent end
      return nil
    end,
  }
end

local function setSweepNodes()
  workspace.nodes = {
    GetChildren = function()
      return { seamModel("timber", true), seamModel("timber", true), seamModel("timber", true) }
    end,
  }
end
"""

SETUP = r"""
local Guidance = (function()
__GUIDE_SOURCE__
end)()
Guidance.start()
local tickLoop = SPAWNED[2].fn
local function runTick()
  local co = coroutine.create(tickLoop)
  local ok, wait = coroutine.resume(co)
  want(ok, "tick loop started: " .. tostring(wait))
  want(wait == 0.5, "tick loop waits 0.5, got " .. tostring(wait))
  local ok2, wait2 = coroutine.resume(co)
  want(ok2, "tick ran: " .. tostring(wait2))
  want(wait2 == 0.5, "tick loop waits again, got " .. tostring(wait2))
end
local function guideProfile(step, daily)
  return {
    version = 1, step = step, accepted = true, awarded = {},
    breaks = 0, stepBreaks = 0, taken = 0, cut = 0, bought = true,
    dark = 0, earned = 0, pulls = 0, kills = 0, lastDust = 0,
    daily = daily or {}, sweepTier = "",
  }
end
"""

SPEC_DAILY = r"""
local p = newPlayer("Daily", 301)
PROFILES[301] = { guide = guideProfile(8) }
PlayersMock.list = { p }
Guidance.start()
want(SAVES == 0, "join with current windows does not save, got " .. tostring(SAVES))
Guidance.seamBroke(p, "timber")
want(PROFILES[301].guide.daily[1].have == 1, "seam count saved, got " .. tostring(PROFILES[301].guide.daily[1].have))
want(SAVES == 1, "seam count saves once, got " .. tostring(SAVES))
Guidance.creatureDown(p)
want(PROFILES[301].guide.daily[2].have == 1, "beast count saved, got " .. tostring(PROFILES[301].guide.daily[2].have))
want(SAVES == 2, "beast count saves once, got " .. tostring(SAVES))
setSweepNodes()
runTick()
want(PROFILES[301].guide.daily[3].have == 1, "sweep count saved, got " .. tostring(PROFILES[301].guide.daily[3].have))
want(PROFILES[301].guide.sweepTier == "timber", "sweep tier saved, got " .. tostring(PROFILES[301].guide.sweepTier))
want(PROFILES[301].guide.daily[3].paid == true, "sweep paid flag saved")
want(SAVES == 4, "sweep count and pay save twice, got " .. tostring(SAVES))
PlayersMock.PlayerRemoving:Fire(p)
PlayersMock.list = {}
local p2 = newPlayer("Daily", 301)
PlayersMock.list = { p2 }
PlayersMock.PlayerAdded:Fire(p2)
want(p2:GetAttribute("Q_D1_Prog") == "1/20", "seam progress restored, got " .. tostring(p2:GetAttribute("Q_D1_Prog")))
want(p2:GetAttribute("Q_D2_Prog") == "1/3", "beast progress restored, got " .. tostring(p2:GetAttribute("Q_D2_Prog")))
want(p2:GetAttribute("Q_D3_Prog") == "1/1", "sweep progress restored, got " .. tostring(p2:GetAttribute("Q_D3_Prog")))
local report = Guidance.report(p2)
want(string.find(report, "seams 1/20", 1, true), "report shows restored seams: " .. report)
want(string.find(report, "beasts 1/3", 1, true), "report shows restored beasts: " .. report)
want(string.find(report, "sweep 1/1", 1, true), "report shows restored sweep: " .. report)
want(string.find(report, "paid", 1, true), "report shows restored sweep paid flag: " .. report)
print("PASS4 R12 DAILY OK")
"""

SPEC_PAID = r"""
local p = newPlayer("Paid", 302)
PROFILES[302] = {
  guide = guideProfile(8, {
    { win = math.floor(os.time() / 900), have = 20, paid = false },
    { win = math.floor(os.time() / 1200), have = 0, paid = false },
    { win = math.floor(os.time() / 1800), have = 0, paid = false },
  }),
}
PlayersMock.list = { p }
Guidance.start()
want(SAVES == 0, "join with current windows does not save, got " .. tostring(SAVES))
runTick()
want(PROFILES[302].guide.daily[1].paid == true, "paid flag saved")
want((p:GetAttribute("DW_Shards") or 0) == 40, "paid 40 Shards once, got " .. tostring(p:GetAttribute("DW_Shards")))
want(SAVES == 1, "paid flag saves once, got " .. tostring(SAVES))
PlayersMock.PlayerRemoving:Fire(p)
PlayersMock.list = {}
local p2 = newPlayer("Paid", 302)
PlayersMock.list = { p2 }
PlayersMock.PlayerAdded:Fire(p2)
want(p2:GetAttribute("Q_D1_Prog") == "20/20", "paid progress restored, got " .. tostring(p2:GetAttribute("Q_D1_Prog")))
local report = Guidance.report(p2)
want(string.find(report, "seams 20/20", 1, true), "report shows paid seams: " .. report)
want(string.find(report, "paid", 1, true), "report shows paid flag: " .. report)
p2:SetAttribute("DW_Shards", 40)
runTick()
want((p2:GetAttribute("DW_Shards") or 0) == 40, "rejoin does not pay twice, got " .. tostring(p2:GetAttribute("DW_Shards")))
want(DUST_ADDS == 1, "rejoin tick does not add dust again, got " .. tostring(DUST_ADDS))
want(SAVES == 1, "rejoin tick does not save again, got " .. tostring(SAVES))
print("PASS4 R12 PAID OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass4Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GUIDANCE.read_text(encoding="utf-8")
        self.seam = self.raw[self.raw.index("function Guidance.seamBroke"):self.raw.index("function Guidance.coreTaken")]
        self.beast = self.raw[self.raw.index("function Guidance.creatureDown"):self.raw.index("local function sweepCheck")]
        self.sweep = self.raw[self.raw.index("local function sweepCheck"):self.raw.index("local function payDaily")]
        self.pay = self.raw[self.raw.index("local function payDaily"):self.raw.index("-- ---------------------------------------------------------------- quest givers")]
        self.daily = self.raw[self.raw.index("local function publishDaily"):self.raw.index("local function publish(")]
        self.publish = self.raw[self.raw.index("local function publish("):self.raw.index("local function reportLine")]

    def test_daily_changes_and_window_resets_save(self) -> None:
        for name, block in (
            ("seamBroke", self.seam),
            ("creatureDown", self.beast),
            ("sweepCheck", self.sweep),
            ("payDaily", self.pay),
            ("publishDaily", self.daily),
        ):
            self.assertIn("stash(player, s, true)", block, name)
        self.assertIn("if reset then", self.daily)
        self.assertIn("if changed then", self.seam)
        self.assertIn("if changed then", self.beast)
        self.assertIn("if changed then", self.sweep)
        self.assertIn("if paid then", self.pay)
        self.assertNotIn("stash(player, s, true)", self.publish, "publish itself must not save on every tick")
        for phrase in ("daily[index] = { win = slot.win, have = slot.have, paid = slot.paid }",
                       "s.daily[index].win = finiteNumber(slot.win, s.daily[index].win)",
                       "s.daily[index].have = math.max(0, math.floor(finiteNumber(slot.have, 0)))",
                       "s.daily[index].paid = slot.paid == true"):
            self.assertIn(phrase, self.raw, phrase)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__GUIDE_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "guide.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_daily_progress_survives_rejoin(self) -> None:
        self.run_spec(SPEC_DAILY, "PASS4 R12 DAILY OK")

    def test_paid_flag_survives_rejoin_same_day(self) -> None:
        self.run_spec(SPEC_PAID, "PASS4 R12 PAID OK")


if __name__ == "__main__":
    unittest.main()
