"""Pass 5 round 12: CreatureLife.collectCaps keeps a closed cap's base and shut state."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureLife.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local PRINTED = {}
local REAL_PRINT = print
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end
  function s:Fire(...) for _, fn in ipairs(self.handlers) do fn(...) end end
  return s
end

local function makeVec(x, y, z)
  return { X = x or 0, Y = y or 0, Z = z or 0, Magnitude = math.sqrt((x or 0) * (x or 0) + (y or 0) * (y or 0) + (z or 0) * (z or 0)) }
end
local VEC_MT = {}
function VEC_MT.__sub(a, b) return makeVec(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end
function VEC_MT.__add(a, b) return makeVec(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end
function VEC_MT.__mul(a, s) return makeVec(a.X * s, a.Y * s, a.Z * s) end
local function vector3(x, y, z) return setmetatable(makeVec(x, y, z), VEC_MT) end
Vector3 = { new = vector3 }
Vector2 = { new = function(x, y) return setmetatable({ X = x or 0, Y = y or 0, Z = 0 }, VEC_MT) end }

local ANGLE = 0
local function newCF(angle)
  local c = { angle = angle or 0 }
  c.Position = vector3(0, 0, 0)
  function c:ToObjectSpace(o) return newCF(self.angle - o.angle) end
  setmetatable(c, {
    __mul = function(a, b) local out = newCF(a.angle + b.angle); out.Position = a.Position; return out end,
  })
  return c
end
CFrame = {
  new = function(x, y, z) local c = newCF(0); if type(x) == "number" then c.Position = vector3(x, y, z or 0) end; return c end,
  Angles = function(x, y, z) return newCF(x or 0) end,
  lookAt = function(a, b) local c = newCF(0); c.Position = a; return c end,
}

local function newInst(class, name)
  local o = { Name = name or "", _class = class, _children = {}, _attrs = {}, _parent = nil }
  function o:IsA(c) return self._class == c or (c == "BasePart" and self._class == "Part") end
  function o:GetChildren() return self._children end
  function o:FindFirstChild(n, recursive)
    for _, c in ipairs(self._children) do
      if c.Name == n then return c end
      if recursive then local f = c:FindFirstChild(n, true); if f then return f end end
    end
    return nil
  end
  function o:FindFirstChildOfClass(c)
    for _, child in ipairs(self._children) do if child:IsA(c) then return child end end
    return nil
  end
  function o:GetDescendants()
    local out = {}
    for _, c in ipairs(self._children) do
      table.insert(out, c)
      for _, d in ipairs(c:GetDescendants()) do table.insert(out, d) end
    end
    return out
  end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetPivot() return self.CFrame or newCF(0) end
  function o:PivotTo(cf) self.CFrame = cf end
  setmetatable(o, {
    __newindex = function(t, k, v)
      if k == "Parent" then
        rawset(t, "_parent", v)
        if v and v._children then table.insert(v._children, t) end
      else rawset(t, k, v) end
    end,
    __index = function(t, k) if k == "Parent" then return rawget(t, "_parent") end return nil end,
  })
  return o
end
Instance = { new = newInst }

local MODELS = {}
workspace = { GetDescendants = function() return MODELS end }
local playerRoot = newInst("Part", "HumanoidRootPart")
playerRoot.Position = vector3(500, 0, 0)
local playerChar = newInst("Model", "Tester")
playerChar.HumanoidRootPart = playerRoot
playerChar.FindFirstChild = function(_, n) if n == "HumanoidRootPart" then return playerRoot end return nil end
local PLAYER = { Character = playerChar }
local Players = {
  GetPlayerFromCharacter = function() return nil end,
  GetPlayers = function() return { PLAYER } end,
}
local RunService = { Heartbeat = signal() }
local SeamWalk = {
  next = function(x, z, dx, dz) return x + dx, z + dz, "step", 99 end,
  clearance = function() return 99 end,
  pullOut = function(x, z) return x, z, 99 end,
}
script = { Parent = { WaitForChild = function(_, name) if name == "SeamWalk" then return SeamWalk end error("no " .. tostring(name)) end } }
local CreatureKindsMock = { ALIASES = {
  bat = "CaveBat", cavebat = "CaveBat",
  moth = "LanternMoth", glowmoth = "LanternMoth", lanternmoth = "LanternMoth",
  beetle = "GeodeGrub", rockbeetle = "GeodeGrub", grub = "GeodeGrub", geodegrub = "GeodeGrub",
  crab = "CaveCrab", cavecrab = "CaveCrab", crystalcrab = "CaveCrab",
  skitter = "SandSkitter", sandskitter = "SandSkitter",
  mundanelion = "Mundane_Lion",
} }
local SharedMock = { WaitForChild = function(_, name) if name == "CreatureKinds" then return CreatureKindsMock end error("no shared " .. tostring(name)) end }
local RSMock = { WaitForChild = function(_, name) if name == "Shared" then return SharedMock end error("no rs " .. tostring(name)) end }
game = { GetService = function(_, name)
  if name == "Players" then return Players end
  if name == "RunService" then return RunService end
  if name == "ReplicatedStorage" then return RSMock end
  return {}
end }
require = function(mod) return mod end
local DELAYED = {}
task = {
  spawn = function(fn) end,
  defer = function(fn) end,
  delay = function(seconds, fn) table.insert(DELAYED, { seconds = seconds, fn = fn }) end,
  wait = function() return 0 end,
}
print = function(...)
  local a = {}
  for i = 1, select("#", ...) do a[i] = tostring(select(i, ...)) end
  table.insert(PRINTED, table.concat(a, " "))
end
os = { clock = function() return 100 end }
local function want(ok, what) if not ok then error("BAD " .. what) end end
"""

SETUP = r"""
local CreatureLife = (function()
__SOURCE__
end)()
local function makeCap(name, x)
  local m = Instance.new("Model", name)
  local cap = Instance.new("Part", "Cap")
  cap.CFrame = CFrame.new(x, 5, 0)
  cap.Position = vector3(x, 5, 0)
  cap.Parent = m
  return m, cap
end
local function tick()
  RunService.Heartbeat:Fire(0.11)
end
local function runDelayed()
  for _, d in ipairs(DELAYED) do d.fn() end
end
local function placePlayer(x)
  playerRoot.Position = vector3(x, 0, 0)
end
"""

SPEC_CLOSE_KEEP = r"""
local m, cap = makeCap("LanternFungus_01", 0)
MODELS = { m }
CreatureLife.start()
placePlayer(0)
tick()
want(cap.CFrame.angle > 1, "player near closes the cap")
local closed = cap.CFrame.angle
runDelayed()
tick()
want(cap.CFrame.angle == closed, "closed cap stays at one 75 degree close after collectCaps, got " .. tostring(cap.CFrame.angle))
want(cap.CFrame.angle < math.rad(76), "cap is not closed twice to 150 degrees, got " .. tostring(cap.CFrame.angle))
REAL_PRINT("PASS5 R12 KEEP OK")
"""

SPEC_REOPEN = r"""
local m, cap = makeCap("LanternCap_02", 0)
MODELS = { m }
CreatureLife.start()
placePlayer(0)
tick()
local closed = cap.CFrame.angle
runDelayed()
placePlayer(500)
tick()
want(cap.CFrame.angle == 0, "after collectCaps the cap opens to its original base, got " .. tostring(cap.CFrame.angle))
want(closed > 1, "the cap did close before reopening")
REAL_PRINT("PASS5 R12 REOPEN OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.source = SRC.read_text(encoding="utf-8")

    def test_collect_caps_keeps_existing_entries(self) -> None:
        start = self.source.index("local function collectCaps()")
        end = self.source.index("local function capsStep(now)")
        block = self.source[start:end]
        for phrase in (
            "local previous = {}",
            "previous[entry.part] = entry",
            "local nextCaps = {}",
            "local seen = {}",
            "local old = previous[cap]",
            "table.insert(nextCaps, old)",
            "table.insert(nextCaps, { part = cap, base = cap.CFrame, shut = false })",
            "caps = nextCaps",
        ):
            self.assertIn(phrase, block, phrase)
        self.assertNotIn("caps = {}\n\tfor _, model", block)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SOURCE__", self.source) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "caps.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_closed_cap_survives_rebuild_without_double_closing(self) -> None:
        self.run_spec(SPEC_CLOSE_KEEP, "PASS5 R12 KEEP OK")

    def test_cap_opens_to_original_base_after_rebuild(self) -> None:
        self.run_spec(SPEC_REOPEN, "PASS5 R12 REOPEN OK")


if __name__ == "__main__":
    unittest.main()
