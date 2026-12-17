"""Pass 4 round 10: a carried SeamRush heavy core banks once on death or respawn."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end
  function s:Fire(...) for _, fn in ipairs(self.handlers) do fn(...) end end
  return s
end

local Vector3 = {}
local function vec(x, y, z)
  local o = { X = x or 0, Y = y or 0, Z = z or 0 }
  setmetatable(o, {
    __add = function(a, b) return vec(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end,
    __sub = function(a, b) return vec(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end,
  })
  return o
end
Vector3.new = vec

local Color3 = {}
function Color3.fromRGB(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end

local CFrame = {}
local function newCF(x, y, z)
  local o = { X = x or 0, Y = y or 0, Z = z or 0 }
  setmetatable(o, { __mul = function(a, b) return a end })
  return o
end
CFrame.new = function(x, y, z)
  if type(x) == "table" then return newCF(x.X, x.Y, x.Z) end
  return newCF(x, y, z)
end
CFrame.Angles = function() return newCF(0, 0, 0) end

local UDim2 = { fromScale = function(x, y) return { X = x, Y = y } end, new = function() return {} end }
local Vector2 = { new = function(x, y) return { X = x, Y = y } end }
local Enum = setmetatable({}, { __index = function() return setmetatable({}, { __index = function() return {} end }) end })

local function newInstance(class, name)
  local o = { _class = class, Name = name or "", _children = {}, _attrs = {}, Parent = nil, destroyed = false }
  function o:IsA(c) return self._class == c end
  function o:GetChildren() return self._children end
  function o:FindFirstChild(n)
    for _, child in ipairs(self._children) do if child.Name == n then return child end end
    return nil
  end
  function o:FindFirstChildOfClass(c)
    for _, child in ipairs(self._children) do if child:IsA(c) then return child end end
    return nil
  end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetPivot() return newCF(0, 0, 0) end
  function o:Destroy()
    self.destroyed = true
    self.Parent = nil
  end
  setmetatable(o, {
    __newindex = function(t, k, v)
      if k == "Parent" then
        rawset(t, "_parent", v)
        if v and v._children then table.insert(v._children, t) end
      else
        rawset(t, k, v)
      end
    end,
    __index = function(t, k)
      if k == "Parent" then return rawget(t, "_parent") end
      return nil
    end,
  })
  return o
end
Instance = { new = newInstance }

local function newCharacter(name)
  local ch = newInstance("Model", name)
  local root = newInstance("Part", "HumanoidRootPart")
  root.CFrame = newCF(0, 0, 0)
  root.Parent = ch
  local humanoid = newInstance("Humanoid", "Humanoid")
  humanoid.WalkSpeed = 18
  humanoid.Died = signal()
  humanoid.Parent = ch
  function ch:FindFirstChild(n)
    if n == "HumanoidRootPart" then return root end
    return nil
  end
  function ch:FindFirstChildOfClass(c)
    if c == "Humanoid" then return humanoid end
    return nil
  end
  return ch, root, humanoid
end

local function newPlayer(name, userId)
  local p = { Name = name, UserId = userId, _attrs = {} }
  function p:SetAttribute(k, v) self._attrs[k] = v end
  function p:GetAttribute(k) return self._attrs[k] end
  return p
end

local function newSeam(tier)
  local attrs = { Rush = true, RushPaid = false, SeamTier = tier }
  local seam = {}
  function seam:GetAttribute(k) return attrs[k] end
  function seam:SetAttribute(k, v) attrs[k] = v end
  return seam
end

local PROFILES = {}
local SAVES = 0
local PUSHES = 0
local TOASTS = 0
local SaveMock = {}
function SaveMock.profile(player) return PROFILES[player.UserId] end
function SaveMock.push(player) PUSHES += 1 end
function SaveMock.toast(player, text) TOASTS += 1 end
function SaveMock.save(player) SAVES += 1 end

local DROPS = {}
local GirlGearMock = {
  dropFromBank = function(player, tier) table.insert(DROPS, tier) end,
}
local DUST = 0
local DeepWellMock = {
  addDust = function(player, amount) DUST += amount; return DUST end,
}
local WALLET_ADDS = 0
local WalletMock = {
  add = function(player, kind, amount, source) WALLET_ADDS += 1; return true, amount end,
}
local SEAMS = 0
local GuidanceMock = {
  seamBroke = function(player, tier) SEAMS += 1 end,
}
local MiningMock = {
  makeCore = function(kind, a, b) return { label = "Tier 1 core", kind = kind } end,
}
local Config = {
  economy = {
    rushPay = { timber = 30, dark = 45, vault = 75, village = 30 },
    glimmerPerSeamCut = 3,
  },
}
local Shared = {
  WaitForChild = function(_, name)
    if name == "Config" then return Config end
    if name == "Mining" then return MiningMock end
    error("no shared child " .. tostring(name))
  end,
}
local RS = newInstance("ReplicatedStorage", "ReplicatedStorage")
RS.WaitForChild = function(_, name)
  if name == "Shared" then return Shared end
  return RS:FindFirstChild(name)
end
local ServerStorage = newInstance("ServerStorage", "ServerStorage")
local workspace = newInstance("Workspace", "Workspace")
workspace.FindFirstChild = function() return nil end

local PlayersMock = {
  list = {},
  PlayerRemoving = signal(),
  GetPlayers = function(self) return self.list end,
}
game = {
  GetService = function(_, name)
    if name == "Players" then return PlayersMock end
    if name == "ReplicatedStorage" then return RS end
    if name == "ServerStorage" then return ServerStorage end
    if name == "TweenService" then return { Create = function() return { Play = function() end } end } end
    return {}
  end,
}
script = {
  Parent = {
    WaitForChild = function(_, name)
      if name == "Save" then return SaveMock end
      if name == "GirlGear" then return GirlGearMock end
      if name == "DeepWell" then return DeepWellMock end
      if name == "Wallet" then return WalletMock end
      if name == "Guidance" then return GuidanceMock end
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
"""

SETUP = r"""
local SeamRush = (function()
__RUSH_SOURCE__
end)()
SeamRush.start({ TIERS = { { id = "timber" }, { id = "dark" }, { id = "vault" } } })
local carryLoop = SPAWNED[3].fn
local function runCarryOnce()
  local co = coroutine.create(carryLoop)
  local ok, wait = coroutine.resume(co)
  want(ok, "carry loop started: " .. tostring(wait))
  want(wait == 0.5, "carry loop waits 0.5, got " .. tostring(wait))
  local ok2, wait2 = coroutine.resume(co)
  want(ok2, "carry loop ran: " .. tostring(wait2))
  want(wait2 == 0.5, "carry loop waits again, got " .. tostring(wait2))
end
"""

SPEC_DEATH = r"""
local player = newPlayer("Tester", 101)
PROFILES[101] = { cores = {} }
local oldChar, oldRoot, oldHumanoid = newCharacter("Old")
player.Character = oldChar
SeamRush.paid(player, newSeam("vault"))
want(oldHumanoid.WalkSpeed == 14.4, "carry slows the old body, got " .. tostring(oldHumanoid.WalkSpeed))
want(player:GetAttribute("Rush_Carry") == true, "carry attribute is on")
oldHumanoid.Died:Fire()
want(#PROFILES[101].cores == 1, "death banks one core, got " .. tostring(#PROFILES[101].cores))
want(#DROPS == 1 and DROPS[1] == "vault", "death drops one bank charm")
want(SAVES == 1, "death saves once, got " .. tostring(SAVES))
want(player:GetAttribute("Rush_Carry") == false, "carry attribute is off after death")
want(oldHumanoid.WalkSpeed == 18, "death restores the old body speed, got " .. tostring(oldHumanoid.WalkSpeed))
local newChar, newRoot, newHumanoid = newCharacter("New")
player.Character = newChar
runCarryOnce()
want(#PROFILES[101].cores == 1, "respawn does not bank the same core twice, got " .. tostring(#PROFILES[101].cores))
want(#DROPS == 1, "respawn does not drop a second charm")
want(SAVES == 1, "respawn does not save again")
want(newHumanoid.WalkSpeed == 18, "new body is not slowed, got " .. tostring(newHumanoid.WalkSpeed))
print("PASS4 R10 DEATH RESPAWN OK")
"""

SPEC_RESPAWN = r"""
local player = newPlayer("Tester", 102)
PROFILES[102] = { cores = {} }
local oldChar, oldRoot, oldHumanoid = newCharacter("Old")
player.Character = oldChar
SeamRush.paid(player, newSeam("dark"))
want(#PROFILES[102].cores == 0, "no core banked while carrying")
local newChar, newRoot, newHumanoid = newCharacter("New")
player.Character = newChar
runCarryOnce()
want(#PROFILES[102].cores == 1, "respawn banks one core, got " .. tostring(#PROFILES[102].cores))
want(#DROPS == 1 and DROPS[1] == "dark", "respawn drops one bank charm")
want(SAVES == 1, "respawn saves once, got " .. tostring(SAVES))
want(player:GetAttribute("Rush_Carry") == false, "carry attribute is off after respawn")
want(newHumanoid.WalkSpeed == 18, "new body is not slowed, got " .. tostring(newHumanoid.WalkSpeed))
runCarryOnce()
want(#PROFILES[102].cores == 1, "second loop pass does not bank twice, got " .. tostring(#PROFILES[102].cores))
want(#DROPS == 1, "second loop pass does not drop twice")
print("PASS4 R10 RESPAWN OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass4Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = RUSH.read_text(encoding="utf-8")
        self.bank = self.raw[self.raw.index("local function bankHeld"):self.raw.index("local function giveHeavyCore")]
        self.give = self.raw[self.raw.index("local function giveHeavyCore"):self.raw.index("bankCore = function(player: Player)")]
        self.loop = self.raw[self.raw.index("-- carrying: a bank at the shop"):self.raw.index("-- a small hook so a Studio session")]

    def test_death_and_respawn_share_one_bank_path(self) -> None:
        for phrase in (
            "local function bankHeld(player: Player, held, reason: string)",
            "if not held or carrier[player] ~= held then",
            "carrier[player] = nil",
            "CoreReward(player, held.tier)",
            "dropFromBank(player, held.tier)",
            "humanoid.Died:Connect(function()",
            "bankCore(player)",
            "bankCore = function(player: Player)",
            "bankHeld(player, carrier[player], \"banked\")",
        ):
            self.assertIn(phrase, self.raw, phrase)
        self.assertLess(self.bank.index("CoreReward(player, held.tier)"), self.bank.index("carrier[player] = nil"),
                        "bank the core before clearing the carrier so a full bag keeps it for retry")
        self.assertIn("bankCore(player)", self.give)
        self.assertIn("bankCore(player)", self.loop)
        self.assertNotIn("carrier[player] = nil", self.loop)
        self.assertNotIn("held.part:Destroy()", self.loop)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__RUSH_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "rush.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_death_banks_once_and_respawn_does_not_bank_again(self) -> None:
        self.run_spec(SPEC_DEATH, "PASS4 R10 DEATH RESPAWN OK")

    def test_respawn_banks_once_without_a_died_event(self) -> None:
        self.run_spec(SPEC_RESPAWN, "PASS4 R10 RESPAWN OK")


if __name__ == "__main__":
    unittest.main()
