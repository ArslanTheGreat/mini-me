"""Pass 6 round 2: MiningService.start wires prompts for every seam, not only BETA_Nodes children."""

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
local SPAWNED = {}
task = { spawn = function(fn) table.insert(SPAWNED, fn) end, wait = function() return 0 end, delay = function() end }
local function newPlayer(name, id)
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
local function addPart(m, name)
  local p = { Name = name, Transparency = 0, CanCollide = false, Color = "pale", Parent = m }
  function p:IsA(c) return c == "BasePart" end
  table.insert(m._children, p)
  return p
end
local function addPrompt(m, prewired)
  local pr = { Name = "ProximityPrompt", Enabled = true, ActionText = "Mine", Parent = m, _attrs = {}, handlers = {} }
  if prewired then pr._attrs.HG_MinePrompt = true end
  function pr:IsA(c) return c == "ProximityPrompt" end
  function pr:GetAttribute(k) return self._attrs[k] end
  function pr:SetAttribute(k, v) self._attrs[k] = v end
  pr.Triggered = { Connect = function(_, fn) table.insert(pr.handlers, fn); return { Disconnect = function() end } end, Fire = function(_, ...) for _, fn in ipairs(table.clone(pr.handlers)) do fn(...) end end }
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

SPEC_OUTSIDE = r"""
local seam = newModel("W03_Seam", { SeamTier = 1, Hits = 99, Regrow = 5, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
seam.Parent = { Name = "HG_Ore_W03" }
addPart(seam, "Cut face")
local prompt = addPrompt(seam)
SEAMS.list = { seam }
HOLDER = nil
MiningService.start()
want(prompt:GetAttribute("HG_MinePrompt") == true, "outside seam prompt is marked wired")
want(#prompt.handlers == 1, "outside seam prompt gets one Triggered handler, got " .. tostring(#prompt.handlers))
local p = newPlayer("Miner", 1)
prompt.Triggered:Fire(p)
want(seam:GetAttribute("MineStr") == 1 and seam:GetAttribute("StageName") == "CRACKED", "firing the outside prompt runs onPrompt")
want(prompt.ActionText == "Mine (98)", "prompt text advances from the shared count, got " .. tostring(prompt.ActionText))
print("PASS6 R2 OUTSIDE OK")
"""

SPEC_DUPLICATE = r"""
local holderModel = newModel("HolderSeam", { SeamTier = 1, Hits = 99, Regrow = 5, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
addPart(holderModel, "Cut face")
local holderPrompt = addPrompt(holderModel)
local outside = newModel("W02_Seam", { SeamTier = 1, Hits = 99, Regrow = 5, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
addPart(outside, "Cut face")
local outsidePrompt = addPrompt(outside)
local already = newModel("Prewired", { SeamTier = 1, Hits = 99, Regrow = 5, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
addPart(already, "Cut face")
local prewired = addPrompt(already, true)
HOLDER = { Parent = true, GetChildren = function() return { holderModel } end }
SEAMS.list = { outside, already }
MiningService.start()
MiningService.start()
want(#holderPrompt.handlers == 1, "BETA_Nodes seam prompt wired once")
want(#outsidePrompt.handlers == 1, "outside seam prompt wired once")
want(#prewired.handlers == 0, "already wired prompt is not wired twice")
want(prewired:GetAttribute("HG_MinePrompt") == true, "duplicate guard keeps the flag")
print("PASS6 R2 DUPLICATE OK")
"""


class MapPass6Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.source = SERVICE.read_text(encoding="utf-8")

    def test_start_wires_every_seam_through_one_guarded_loop(self) -> None:
        start = self.source[self.source.index("function MiningService.start()"):self.source.index("-- Pass 5 round 6: every seam in the place can break and regrow")]
        self.assertIn("local function seamModels()", self.source)
        for phrase in (
            "for _, model in ipairs(seamModels()) do",
            "if prompt and not prompt:GetAttribute('HG_MinePrompt') then",
            "prompt:SetAttribute('HG_MinePrompt', true)",
            "prompt.Triggered:Connect(function(player)",
            "wired += 1",
            "prompts = ",
        ):
            self.assertIn(phrase, start, phrase)
        self.assertNotIn("for _, model in ipairs(holder:GetChildren()) do", start)
        self.assertLess(self.source.index("local function seamModels()"), self.source.index("function MiningService.start()"))
        self.assertNotIn("seamModels = function()", self.source)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SOURCE__", self.source.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "mining_prompts.spec.luau"
            path.write_text(SHIM + "\n" + source + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_outside_seam_prompt_is_wired_and_fires_on_prompt(self) -> None:
        self.run_spec(SPEC_OUTSIDE, "PASS6 R2 OUTSIDE OK")

    def test_duplicate_guard_skips_prewired_prompt_and_second_start(self) -> None:
        self.run_spec(SPEC_DUPLICATE, "PASS6 R2 DUPLICATE OK")


if __name__ == "__main__":
    unittest.main()
