"""Pass 5 round 7: mixed-player seam hits share one break count and the seam always spends and regrows."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SERVICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MiningService.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local _G = {}
local CLOCK = 0
local os = { clock = function() return CLOCK end, time = function() return 0 end }
local TOASTS = {}
local PROFILES = {}
local SaveMock = {}
function SaveMock.profile(player)
  if not PROFILES[player.UserId] then PROFILES[player.UserId] = { cores = {}, pick = 5 } end
  return PROFILES[player.UserId]
end
function SaveMock.push(player) end
function SaveMock.save(player) return true end
function SaveMock.summary(player) return "ok" end
function SaveMock.toast(player, text) table.insert(TOASTS, text) end
local ConfigMock = { picks = {}, hitInterval = 0.4 }
local MiningShared = { makeCore = function() return { label = "Tier 1 core (I)" } end }
local SEAMS = { list = {} }
local SeamsMock = {}
function SeamsMock.all()
  local out = {}
  for _, model in ipairs(SEAMS.list) do table.insert(out, { model = model }) end
  return out
end
local Shared = { Config = ConfigMock, Mining = MiningShared, Seams = SeamsMock }
local ReplicatedStorage = { Shared = Shared, WaitForChild = function(self, name) return self[name] end }
game = { GetService = function(_, name)
  if name == "ReplicatedStorage" then return ReplicatedStorage end
  return {}
end }
local HOLDER = nil
workspace = { FindFirstChild = function(_, name) if name == "BETA_Nodes" then return HOLDER end return nil end }
local NodesMock = { build = function() return {}, 0 end }
script = { Parent = { Save = SaveMock, Nodes = NodesMock } }
require = function(mod) return mod end
warn = function() end
task = { spawn = function() end, wait = function() end, delay = function() end }
local function newPlayer(name, id)
  local p = { Name = name, UserId = id, _attrs = {} }
  function p:GetAttribute(k) return self._attrs[k] end
  function p:SetAttribute(k, v) self._attrs[k] = v end
  return p
end
local function newModel(name, attrs)
  local m = { Name = name, _attrs = {}, _children = {}, Parent = false }
  for k, v in pairs(attrs or {}) do m._attrs[k] = v end
  function m:IsA(c) return c == "Model" end
  function m:GetAttribute(k) return self._attrs[k] end
  function m:SetAttribute(k, v) self._attrs[k] = v end
  function m:FindFirstChild(n)
    for _, c in ipairs(self._children) do if c.Name == n then return c end end
    return nil
  end
  function m:FindFirstChildWhichIsA(c)
    for _, ch in ipairs(self._children) do
      if ch.IsA and ch:IsA(c) then return ch end
    end
    return nil
  end
  function m:GetDescendants()
    local out = {}
    for _, c in ipairs(self._children) do table.insert(out, c) end
    return out
  end
  return m
end
local function addPart(m, name)
  local p = { Name = name, Transparency = 0, CanCollide = false, Color = "pale", Parent = m }
  function p:IsA(c) return c == "BasePart" end
  table.insert(m._children, p)
  return p
end
local function addPrompt(m)
  local pr = { Name = "ProximityPrompt", Enabled = true, ActionText = "Mine", Parent = m }
  function pr:IsA(c) return c == "ProximityPrompt" end
  table.insert(m._children, pr)
  return pr
end
local function want(ok, what) if not ok then error("BAD " .. what) end end
"""

SETUP = r"""
MiningService = (function()
__SOURCE__
end)()
"""

SPEC_PROMPT_MIXED = r"""
local seam = newModel("W03_Seam", { SeamTier = 1, Hits = 3, Regrow = 5, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
addPart(seam, "Cut face")
addPrompt(seam)
SEAMS.list = { seam }
local a = newPlayer("Alpha", 11)
local b = newPlayer("Beta", 12)
-- A hits twice, B lands the third hit on the same seam.
CLOCK = 1
MiningService._hit(a, seam, false)
want(seam:GetAttribute("Spent") == false and seam:GetAttribute("MineStr") == 1, "A first hit shares count 1")
CLOCK = 2
MiningService._hit(b, seam, false)
want(seam:GetAttribute("Spent") == false and seam:GetAttribute("MineStr") == 2, "B hit shares count 2")
CLOCK = 3
MiningService._hit(a, seam, false)
want(seam:GetAttribute("Spent") == true, "third mixed hit spends the seam")
want(seam:GetAttribute("StageName") == "BROKEN" and seam:GetAttribute("PaidDust") == true, "third hit breaks and pays")
want(#MiningService.cores(a) == 1, "prompt break pays the core once")
CLOCK = 8
MiningService.regrow()
want(seam:GetAttribute("Spent") == false, "mixed-player seam regrows")
want(seam:GetAttribute("MineStr") == 0 and seam:GetAttribute("StageName") == "INTACT", "mixed seam resets")
print("PASS5 R7 PROMPT MIXED OK")
"""

SPEC_QUIET_MIXED = r"""
local seam = newModel("W03_Physical", { SeamTier = 1, Hits = 2, Regrow = 4, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
addPart(seam, "Cut face")
SEAMS.list = { seam }
local a = newPlayer("Alpha", 21)
local b = newPlayer("Beta", 22)
CLOCK = 10
-- PhysicalMining writes the shared MineStr before calling the quiet hook.
seam:SetAttribute("MineStr", 1)
MiningService._hit(a, seam, true)
want(seam:GetAttribute("Spent") == false, "first quiet hit leaves seam open")
want(#MiningService.cores(a) == 0, "quiet hit adds no hidden core")
CLOCK = 11
seam:SetAttribute("MineStr", 2)
MiningService._hit(b, seam, true)
want(seam:GetAttribute("Spent") == true, "mixed quiet hits spend the seam on the shared count")
want(seam:GetAttribute("MineStr") == 2, "quiet path keeps PhysicalMining shared count")
CLOCK = 15
MiningService.regrow()
want(seam:GetAttribute("Spent") == false, "mixed quiet seam regrows")
want(seam:GetAttribute("MineStr") == 0 and seam:GetAttribute("Stage") == 0, "mixed quiet seam resets")
print("PASS5 R7 QUIET MIXED OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.source = SERVICE.read_text(encoding="utf-8")
        self.on_prompt = self.source[self.source.index("local function onPrompt("):self.source.index("local started = false")]

    def test_prompt_and_quiet_hits_read_one_shared_count(self) -> None:
        for phrase in (
            "if quiet then",
            "hits = tonumber(model:GetAttribute('MineStr')) or 0",
            "local hits",
            "hits = math.min((tonumber(model:GetAttribute('MineStr')) or 0) + 1, needed)",
            "model:SetAttribute('MineStr', hits)",
            "local regrow = tonumber(model:GetAttribute('Regrow')) or 45",
            "s.respawnAt = os.clock() + regrow",
            "setSpent(model, true)",
        ):
            self.assertIn(phrase, self.on_prompt, phrase)
        self.assertNotIn("s.hits[player.UserId]", self.on_prompt)
        self.assertNotIn("s.hits[player.UserId]", self.source)
        self.assertIn("if s.respawnAt > os.clock() then", self.on_prompt)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SOURCE__", self.source.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "mixed.spec.luau"
            path.write_text(SHIM + "\n" + source + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_mixed_players_break_prompt_seam_and_it_regrows(self) -> None:
        self.run_spec(SPEC_PROMPT_MIXED, "PASS5 R7 PROMPT MIXED OK")

    def test_mixed_players_break_quiet_seam_and_it_regrows(self) -> None:
        self.run_spec(SPEC_QUIET_MIXED, "PASS5 R7 QUIET MIXED OK")


if __name__ == "__main__":
    unittest.main()
