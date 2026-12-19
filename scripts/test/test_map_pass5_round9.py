"""Pass 5 round 9: prompt-driven seams publish MineStr, Stage, StageName and PaidDust."""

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
workspace = { FindFirstChild = function() return nil end }
local NodesMock = { build = function() return {}, 0 end }
script = { Parent = { Save = SaveMock, Nodes = NodesMock } }
require = function(mod) return mod end
warn = function() end
task = { spawn = function() end, wait = function() end, delay = function() end }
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

SPEC_PROMPT_ATTRS = r"""
local seam = newModel("W03_PromptSeam", { SeamTier = 2, Hits = 3, Regrow = 6, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
addPart(seam, "Cut face")
local prompt = addPrompt(seam)
SEAMS.list = { seam }
local p = newPlayer("Miner", 31)
CLOCK = 1
MiningService._hit(p, seam, false)
want(seam:GetAttribute("MineStr") == 1, "first prompt hit publishes MineStr 1")
want(seam:GetAttribute("Stage") == 1 and seam:GetAttribute("StageName") == "CRACKED", "first prompt hit publishes stage")
want(seam:GetAttribute("PaidDust") == nil and seam:GetAttribute("Spent") == false, "first hit is not paid or spent")
want(prompt.ActionText == "Mine (2)", "prompt text shows two hits left, got " .. tostring(prompt.ActionText))
CLOCK = 2
MiningService._hit(p, seam, false)
want(seam:GetAttribute("MineStr") == 2, "second prompt hit publishes MineStr 2")
want(seam:GetAttribute("Stage") == 2 and seam:GetAttribute("StageName") == "CHIPPED", "second prompt hit publishes stage")
want(seam:GetAttribute("PaidDust") == nil, "second hit is not paid yet")
CLOCK = 3
MiningService._hit(p, seam, false)
want(seam:GetAttribute("MineStr") == 3 and seam:GetAttribute("Stage") == 3, "third prompt hit publishes MineStr 3 and Stage 3")
want(seam:GetAttribute("StageName") == "BROKEN", "third prompt hit publishes StageName BROKEN")
want(seam:GetAttribute("PaidDust") == true, "prompt break publishes PaidDust true")
want(seam:GetAttribute("Spent") == true, "prompt break spends the seam")
want(#MiningService.cores(p) == 1, "prompt break pays one core")
CLOCK = 10
MiningService.regrow()
want(seam:GetAttribute("MineStr") == 0 and seam:GetAttribute("Stage") == 0, "regrow clears the published hit fields")
want(seam:GetAttribute("StageName") == "INTACT" and seam:GetAttribute("PaidDust") == nil, "regrow clears stage name and paid flag")
print("PASS5 R9 PROMPT ATTRS OK")
"""

SPEC_QUIET_ATTRS = r"""
local seam = newModel("W03_PhysicalSeam", { SeamTier = 1, Hits = 2, Regrow = 5, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
addPart(seam, "Cut face")
SEAMS.list = { seam }
local p = newPlayer("Miner", 32)
-- PhysicalMining has already written the shared fields for a break before calling the quiet hook.
seam:SetAttribute("MineStr", 2)
seam:SetAttribute("Stage", 2)
seam:SetAttribute("StageName", "CHIPPED")
CLOCK = 20
MiningService._hit(p, seam, true)
want(seam:GetAttribute("MineStr") == 2 and seam:GetAttribute("Stage") == 2, "quiet hook keeps PhysicalMining hit fields")
want(seam:GetAttribute("StageName") == "CHIPPED", "quiet hook keeps PhysicalMining stage name")
want(seam:GetAttribute("Spent") == true, "quiet break still spends the seam")
want(seam:GetAttribute("PaidDust") == nil, "quiet hook leaves PaidDust for PhysicalMining's payout")
seam:SetAttribute("PaidDust", true)
CLOCK = 26
MiningService.regrow()
want(seam:GetAttribute("Spent") == false, "quiet seam regrows")
want(seam:GetAttribute("PaidDust") == nil and seam:GetAttribute("MineStr") == 0, "quiet regrow clears paid and hit fields")
print("PASS5 R9 QUIET ATTRS OK")
"""


class MapPass5Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.source = SERVICE.read_text(encoding="utf-8")
        self.on_prompt = self.source[self.source.index("local function onPrompt("):self.source.index("local started = false")]

    def test_prompt_hits_publish_all_four_fields_and_quiet_leaves_paid_dust(self) -> None:
        for phrase in (
            'local STAGES = { "INTACT", "CRACKED", "CHIPPED", "BROKEN" }',
            "model:SetAttribute('MineStr', hits)",
            "local stage = math.clamp(hits, 0, 3)",
            "model:SetAttribute('Stage', stage)",
            "model:SetAttribute('StageName', STAGES[stage + 1])",
            "if not quiet then",
            "model:SetAttribute('PaidDust', true)",
        ):
            self.assertIn(phrase, self.source, phrase)
        paid_at = self.on_prompt.index("model:SetAttribute('PaidDust', true)")
        guard_at = self.on_prompt.rindex("if not quiet then", 0, paid_at)
        self.assertLess(guard_at, paid_at, "PaidDust is only set on the prompt path")
        self.assertLess(self.on_prompt.index("reward(player, model, quiet)"), paid_at)
        for phrase in (
            "model:SetAttribute('MineStr', 0)",
            "model:SetAttribute('Stage', 0)",
            "model:SetAttribute('StageName', 'INTACT')",
            "model:SetAttribute('PaidDust', nil)",
        ):
            self.assertIn(phrase, self.source, phrase)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SOURCE__", self.source.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "attrs.spec.luau"
            path.write_text(SHIM + "\n" + source + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_prompt_hits_publish_attrs_each_hit_and_break_pays(self) -> None:
        self.run_spec(SPEC_PROMPT_ATTRS, "PASS5 R9 PROMPT ATTRS OK")

    def test_quiet_break_does_not_set_paid_dust_early_and_regrow_clears(self) -> None:
        self.run_spec(SPEC_QUIET_ATTRS, "PASS5 R9 QUIET ATTRS OK")


if __name__ == "__main__":
    unittest.main()
