"""Pass 5 round 6: every seam in the place regrows, not only direct children of BETA_Nodes."""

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
local SIBLINGS = { Save = SaveMock, Nodes = NodesMock }
script = { Parent = SIBLINGS }
require = function(mod) return mod end
warn = function() end
task = { spawn = function() end, wait = function() end, delay = function() end }
local function newPlayer(name, id, pick)
  local p = { Name = name, UserId = id, _attrs = {} }
  function p:IsA(c) return c == "Player" end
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
local function addPart(m, name, transparency, collide, color)
  local p = { Name = name, Transparency = transparency or 0, CanCollide = collide or false, Color = color or "c", Parent = m }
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
local rawTypeof = typeof
typeof = function(v) if type(v) == "table" and (v._class or type(v.IsA) == "function") then return "Instance" end return rawTypeof(v) end
local function want(ok, what) if not ok then error("BAD " .. what) end end
"""

SETUP = r"""
MiningService = (function()
__SOURCE__
end)()
"""

SPEC_STATIC = r"""
print("STATIC_OK")
"""

SPEC_OUTSIDE = r"""
local seam = newModel("W03_Seam", { SeamTier = 1, Hits = 1, Regrow = 2, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
seam.Parent = { Name = "HG_Ore_W03" }
addPart(seam, "Cut face", 0, false, "pale")
addPrompt(seam)
SEAMS.list = { seam }
HOLDER = nil
local p = newPlayer("Miner", 1)
want(not workspace:FindFirstChild("BETA_Nodes"), "no BETA_Nodes folder in this place")
CLOCK = 10
MiningService._hit(p, seam, false)
want(seam:GetAttribute("Spent") == true, "outside seam breaks and is spent")
CLOCK = 13
MiningService.regrow()
want(seam:GetAttribute("Spent") == false, "outside seam regrows without BETA_Nodes")
want(seam:GetAttribute("MineStr") == 0 and seam:GetAttribute("StageName") == "INTACT", "outside seam attributes reset")
want(seam:GetAttribute("PaidDust") == nil, "outside seam paid flag clears")
print("PASS5 R6 OUTSIDE OK")
"""

SPEC_BOTH = r"""
local holderModel = newModel("HolderSeam", { SeamTier = 1, Hits = 1, Regrow = 1, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
addPart(holderModel, "Cut face", 0, false, "pale")
addPrompt(holderModel)
local outsideModel = newModel("MapSeam", { SeamTier = 1, Hits = 1, Regrow = 1, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
outsideModel.Parent = { Name = "HG_Ore_W02" }
addPart(outsideModel, "Cut face", 0, false, "pale")
addPrompt(outsideModel)
HOLDER = { Parent = true, GetChildren = function() return { holderModel } end }
SEAMS.list = { outsideModel }
local p = newPlayer("Miner", 1)
CLOCK = 20
MiningService._hit(p, holderModel, false)
MiningService._hit(p, outsideModel, false)
want(holderModel:GetAttribute("Spent") and outsideModel:GetAttribute("Spent"), "both seams spent")
CLOCK = 22
MiningService.regrow()
want(holderModel:GetAttribute("Spent") == false, "BETA_Nodes child regrows")
want(outsideModel:GetAttribute("Spent") == false, "outside seam regrows in same pass")
print("PASS5 R6 BOTH OK")
"""


class MapPass5Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.source = SERVICE.read_text(encoding="utf-8")

    def test_regrow_walks_every_seam_and_keeps_holder_fallback(self) -> None:
        regrow = self.source[self.source.index("local function seamModels()"):self.source.index("-- Called by the physical strike")]
        for phrase in (
            "require(Shared.Seams)",
            "Seams.all",
            "for _, model in ipairs(seamModels()) do",
            "if holder and holder.Parent then",
            "for _, model in ipairs(holder:GetChildren()) do",
            "if not holder or not holder.Parent then",
            "s.respawnAt = 0",
            "model:SetAttribute('MineStr', 0)",
            "model:SetAttribute('PaidDust', nil)",
            "setSpent(model, false)",
        ):
            self.assertIn(phrase, regrow, phrase)
        self.assertNotIn("if not holder then return end", regrow)
        self.assertNotIn("for _, model in ipairs(holder:GetChildren()) do\n\t\tlocal s = nodeState(model)", regrow)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SOURCE__", self.source.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "regrow.spec.luau"
            path.write_text(SHIM + "\n" + source + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_outside_seam_regrows_with_no_beta_nodes_folder(self) -> None:
        self.run_spec(SPEC_OUTSIDE, "PASS5 R6 OUTSIDE OK")

    def test_beta_nodes_and_map_seams_regrow_in_one_pass(self) -> None:
        self.run_spec(SPEC_BOTH, "PASS5 R6 BOTH OK")


if __name__ == "__main__":
    unittest.main()
