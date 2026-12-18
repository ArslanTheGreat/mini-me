"""Play walk-around faults: Grade III prompt seam core and Shards, and the Mica card over the spawn board.

Focused tests for the two faults still open on main after the walk-around report.
TEST ONLY, 0 Studio Play frames.
"""

from __future__ import annotations

import pathlib
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SERVER = SRC / "server"
SHARED = SRC / "shared"
MINING_SERVICE = SERVER / "MiningService.luau"
COMPANIONS = SRC / "client" / "GirlCompanions.luau"
MAP_COMPANIONS = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


SHIM = r"""
local _G = {}
local Color3 = {}
function Color3.fromRGB(r, g, b) return { R = r / 255, G = g / 255, B = b / 255 } end
local Vector3 = {}
function Vector3.new(x, y, z) return { X = x or 0, Y = y or 0, Z = z or 0 } end
local CFrame = {}
function CFrame.new(...) return { new = true } end
function CFrame.Angles(...) return { angles = true } end
local function proxy()
  return setmetatable({}, { __index = function(t, k) local v = proxy(); rawset(t, k, v); return v end })
end
Enum = proxy()
local CLOCK = 0
os = { clock = function() return CLOCK end, time = function() return 0 end }
typeof = function(v)
  if type(v) == "table" and v._attrs ~= nil then return "Instance" end
  return type(v)
end
require = function(mod) return mod end
local SHARDS = 0
local DUST_ADD = {}
local SEAM_BROKE = {}
local TOASTS = {}
local PROFILES = {}
local SaveMock = {}
function SaveMock.profile(player)
  if not PROFILES[player.UserId] then PROFILES[player.UserId] = { cores = {}, pick = 9 } end
  return PROFILES[player.UserId]
end
function SaveMock.push(player) end
function SaveMock.save(player) return true end
function SaveMock.toast(player, text) table.insert(TOASTS, text) end
function SaveMock.summary(player) return "ok" end
local NodesMock = { build = function() return {}, 0 end }
local DeepWellMock = {}
function DeepWellMock.addDust(player, amount)
  table.insert(DUST_ADD, amount)
  SHARDS += amount
  player:SetAttribute("BETA_Shards", SHARDS)
  return SHARDS
end
local GuidanceMock = {}
function GuidanceMock.seamBroke(player, tier) table.insert(SEAM_BROKE, tier) end
local parent = { Save = SaveMock, Nodes = NodesMock }
function parent:WaitForChild(name)
  if name == "Save" then return SaveMock end
  if name == "Nodes" then return NodesMock end
  if name == "DeepWell" then return DeepWellMock end
  if name == "Guidance" then return GuidanceMock end
  if name == "Wallet" then return { add = function() return true, SHARDS end } end
  error("no sibling " .. tostring(name))
end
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


def mining_spec() -> str:
    ladder = text(SHARED / "PickaxeLadder.luau")
    config = text(SHARED / "Config.luau").replace(
        "local PickaxeLadder = require(script.Parent.PickaxeLadder)",
        "local PickaxeLadder = PickaxeLadderMod",
    )
    mining = text(SHARED / "Mining.luau").replace(
        "local Config = require(script.Parent.Config)",
        "local Config = ConfigMod",
    )
    service = text(MINING_SERVICE)
    service = service.replace(
        "local Shared = game:GetService('ReplicatedStorage'):WaitForChild(\"Shared\")\n"
        "local Config = require(Shared.Config)\n"
        "local Mining = require(Shared.Mining)\n"
        "local Save = require((script.Parent :: any).Save)\n"
        "local Nodes = require((script.Parent :: any).Nodes)",
        "local Config = ConfigMod\n"
        "local Mining = MiningMod\n"
        "local Save = SaveMock\n"
        "local Nodes = NodesMock",
    )
    body = f"""
local PickaxeLadderMod = (function()
{ladder}
end)()
local ConfigMod = (function()
{config}
end)()
local MiningMod = (function()
{mining}
end)()
script = {{ Parent = parent }}
local MiningService = (function()
{service}
end)()
local seam = newModel("Seam_dark_1", {{ Cavern = true, Kind = "seam", SeamTier = "dark", Grade = 3, GradeName = "III", Pick = 2, Hits = 3, Regrow = 30, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false }})
addPart(seam, "Cut face")
addPrompt(seam)
local p = newPlayer("Miner", 7)
for i = 1, 3 do
  CLOCK = i
  MiningService._hit(p, seam, false)
end
local cores = MiningService.cores(p)
want(#cores == 1, "prompt break pays one core, got " .. tostring(#cores))
local core = cores[1]
want(core.gradeName == "III", "seam grade III core says grade III, got " .. tostring(core.gradeName))
want(string.find(core.label, "%(III%)") ~= nil, "core label names grade III, got " .. tostring(core.label))
want(#DUST_ADD == 1 and DUST_ADD[1] == 5, "dark seam pays its tier Shards once (5), got " .. tostring(DUST_ADD[1]))
want(p:GetAttribute("BETA_Shards") == 5, "BETA_Shards updates to 5, got " .. tostring(p:GetAttribute("BETA_Shards")))
want(#SEAM_BROKE == 1 and SEAM_BROKE[1] == "dark", "Guidance.seamBroke called once for dark")
want(seam:GetAttribute("PaidDust") == true, "PaidDust set after payout")
want(TOASTS[#TOASTS] ~= nil and string.find(TOASTS[#TOASTS], "III") ~= nil, "toast names grade III, got " .. tostring(TOASTS[#TOASTS]))
print("PLAY FAULT GRADE3 PROMPT OK")
"""
    return SHIM + "\n" + body


class PlayFaultFixes(unittest.TestCase):
    def test_grade_three_prompt_seam_core_and_shards(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "grade3.spec.luau"
            path.write_text(mining_spec(), encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("PLAY FAULT GRADE3 PROMPT OK", run.stdout)

    def test_mica_lead_card_clears_the_spawn_board(self) -> None:
        beta = text(COMPANIONS)
        mapped = text(MAP_COMPANIONS)
        self.assertEqual(beta, mapped, "BETA and map GirlCompanions.luau must be byte-identical")
        self.assertIn("local cardsOn = true", beta)
        match = re.search(r"\[1\]\s*=\s*CFrame\.new\(([0-9.]+),\s*([0-9.]+),\s*([0-9.]+)\)", beta)
        self.assertIsNotNone(match, "lead companion card offset must exist")
        x, y, z = (float(v) for v in match.groups())
        # The lead Mica card used to sit at (3.2, 3.4, 4.4) and cover the FOLLOW THE BEAMS board
        # at spawn. It now sits further right and lower, clear of the board while the card stays on.
        self.assertGreaterEqual(x, 5.6, f"lead card x {x} still covers the spawn board")
        self.assertLessEqual(y, 1.2, f"lead card y {y} still covers the spawn board")
        self.assertAlmostEqual(z, 4.4, places=3)


if __name__ == "__main__":
    unittest.main()
