"""Pass 5 round 18: an early visit to the dark tier does not pre-complete dark_tier."""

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
local function vec(x, y, z) return { X = x or 0, Y = y or 0, Z = z or 0 } end
local Vector3 = { new = vec }
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end
  function s:Fire(...) for _, fn in ipairs(self.handlers) do fn(...) end end
  return s
end
local function newPlayer(name, userId, y)
  local attrs = {}
  local root = { Position = vec(0, y or 0, 0) }
  local ch = { FindFirstChild = function(_, n) if n == "HumanoidRootPart" then return root end return nil end }
  local p = { Name = name, UserId = userId, _attrs = attrs, Character = ch, _root = root }
  function p:GetAttribute(key) return attrs[key] end
  function p:SetAttribute(key, value) attrs[key] = value end
  return p
end
local PlayersMock = {
  list = {},
  PlayerAdded = signal(),
  PlayerRemoving = signal(),
  GetPlayers = function(self) return self.list end,
}
workspace = { FindFirstChild = function() return nil end }
game = { GetService = function(_, name)
  if name == "Players" then return PlayersMock end
  return {}
end }
local SAVES = 0
local PROFILES = {}
local saveMock = {
  profile = function(player) return PROFILES[player.UserId] end,
  save = function(player) SAVES += 1 end,
}
local deepMock = {
  addDust = function(player, amount)
    local n = (player:GetAttribute("DW_Shards") or 0) + amount
    player:SetAttribute("DW_Shards", n)
    return n
  end,
}
script = { Parent = { WaitForChild = function(_, name, timeout)
  if name == "Save" then return saveMock end
  if name == "DeepWell" then return deepMock end
  error("no sibling " .. tostring(name))
end } }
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
local function guideProfile(step, accepted)
  local awarded = {}
  for i = 1, step - 1 do awarded[i] = true end
  return {
    version = 1, step = step, accepted = accepted, awarded = awarded,
    breaks = 0, stepBreaks = 0, taken = 0, cut = 0, bought = true,
    dark = 0, earned = 0, pulls = 0, kills = 0, lastDust = 0,
    daily = {}, sweepTier = "",
  }
end
"""

SPEC_EARLY = r"""
local p = newPlayer("EarlyDark", 501, -70)
PROFILES[501] = { guide = guideProfile(6, false) }
PlayersMock.list = { p }
Guidance.start()
runTick()
want(p:GetAttribute("Q_Step") == 6, "early dark visit keeps step 6, got " .. tostring(p:GetAttribute("Q_Step")))
want(p:GetAttribute("Q_Prog") == "0 of 1", "early visit does not count dark progress, got " .. tostring(p:GetAttribute("Q_Prog")))
want(p:GetAttribute("Q_State") == "offer", "dark_tier is still offered")
want(Guidance.accept(p) == true, "dark_tier can be accepted")
want(p:GetAttribute("Q_Step") == 6, "accepting after an early visit does not finish the step, got " .. tostring(p:GetAttribute("Q_Step")))
want(p:GetAttribute("Q_State") == "step", "accepted dark_tier is active")
want(p:GetAttribute("Q_Prog") == "0 of 1", "accepted dark_tier starts at 0 of 1, got " .. tostring(p:GetAttribute("Q_Prog")))
want(PROFILES[501].guide.dark == 0, "saved dark count stays 0 after accept, got " .. tostring(PROFILES[501].guide.dark))
print("PASS5 R18 EARLY OK")
"""

SPEC_ACCEPTED = r"""
local p = newPlayer("DeepAfterAccept", 502, -70)
PROFILES[502] = { guide = guideProfile(6, true) }
PlayersMock.list = { p }
Guidance.start()
runTick()
want(p:GetAttribute("Q_Step") == 7, "accepted dark visit advances to step 7, got " .. tostring(p:GetAttribute("Q_Step")))
want(p:GetAttribute("Q_Title") == "SUMMON YOUR FIRST GIRL", "next step is the Deep Well girl")
want(PROFILES[502].guide.dark == 1, "saved dark count becomes 1, got " .. tostring(PROFILES[502].guide.dark))
want(PROFILES[502].guide.awarded[6] == true, "dark_tier is marked paid")
print("PASS5 R18 ACCEPTED OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GUIDANCE.read_text(encoding="utf-8")

    def test_tick_only_counts_dark_for_the_accepted_dark_step(self) -> None:
        tick = self.raw[self.raw.index("local function tick()"):self.raw.index("function Guidance.report")]
        self.assertIn('local step = STEPS[s.step]', tick)
        self.assertIn('step.key == "dark_tier" and s.accepted', tick)
        self.assertIn("s.dark = 1", tick)
        self.assertLess(tick.index('step.key == "dark_tier" and s.accepted'), tick.index("s.dark = 1"))
        self.assertNotIn("if root and (root :: BasePart).Position.Y < -55 then\n\t\t\tif s.dark < 1 then", tick)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__GUIDE_SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "guide.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_early_dark_visit_does_not_complete_on_accept(self) -> None:
        self.run_headless(SPEC_EARLY, "PASS5 R18 EARLY OK")

    def test_dark_visit_after_accept_still_completes_the_step(self) -> None:
        self.run_headless(SPEC_ACCEPTED, "PASS5 R18 ACCEPTED OK")


if __name__ == "__main__":
    unittest.main()
