"""Pass 5 round 10: CreatureIdle finds prefixed W02/W03 and Kind creatures, not four exact names."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "CreatureIdle.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local _G = {}
local PRINTED = {}
local REAL_PRINT = print
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn)
    table.insert(self.handlers, fn)
    return { Disconnect = function() end }
  end
  return s
end

local function newPart(name, class)
  local p = { Name = name or "", _class = class or "Part", _children = {}, CFrame = { tag = "cf" }, Size = { X = 1, Y = 1, Z = 1 }, Anchored = true, Parent = nil }
  function p:IsA(c) return self._class == c or (c == "BasePart" and self._class == "Part") end
  function p:GetChildren() return self._children end
  function p:FindFirstChild(n)
    for _, c in ipairs(self._children) do if c.Name == n then return c end end
    return nil
  end
  setmetatable(p, {
    __newindex = function(t, k, v)
      if k == "Parent" then
        rawset(t, "_parent", v)
        if v and v._children then table.insert(v._children, t) end
      else rawset(t, k, v) end
    end,
    __index = function(t, k) if k == "Parent" then return rawget(t, "_parent") end return nil end,
  })
  return p
end

local function newModel(name, kind, parts)
  local m = { Name = name, _class = "Model", _children = {}, _attrs = {}, Parent = nil }
  if kind then m._attrs.Kind = kind end
  function m:IsA(c) return self._class == c end
  function m:GetChildren() return self._children end
  function m:FindFirstChild(n)
    for _, c in ipairs(self._children) do if c.Name == n then return c end end
    return nil
  end
  function m:GetDescendants()
    local out = {}
    for _, c in ipairs(self._children) do
      table.insert(out, c)
      for _, d in ipairs(c._children or {}) do table.insert(out, d) end
    end
    return out
  end
  function m:GetAttribute(k) return self._attrs[k] end
  function m:Destroy() self.Parent = nil end
  setmetatable(m, {
    __newindex = function(t, k, v)
      if k == "Parent" then rawset(t, "_parent", v) else rawset(t, k, v) end
    end,
    __index = function(t, k) if k == "Parent" then return rawget(t, "_parent") end return nil end,
  })
  for _, p in ipairs(parts or {}) do p.Parent = m end
  return m
end

local function attach(model, part)
  part.Parent = model
end

local MODELS = {}
local DESC = {}
local CAM = { ViewportSize = { X = 320, Y = 480 } }
workspace = {
  GetDescendants = function() return MODELS end,
  FindFirstChild = function(_, name)
    for _, m in ipairs(MODELS) do if m.Name == name then return m end end
    return nil
  end,
  DescendantAdded = signal(),
  CurrentCamera = CAM,
}
local RunService = { Heartbeat = signal() }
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
require = function(mod) return mod end
game = { GetService = function(_, name) if name == "RunService" then return RunService end if name == "ReplicatedStorage" then return RSMock end return {} end }
local DEFERRED = {}
task = {
  spawn = function(fn) table.insert(DEFERRED, fn) end,
  defer = function(fn) end,
  wait = function() end,
}
print = function(...)
  local parts = {}
  for i = 1, select("#", ...) do parts[i] = tostring(select(i, ...)) end
  table.insert(PRINTED, table.concat(parts, " "))
end
os = { clock = function() return 0 end }
local function want(ok, what) if not ok then error("BAD " .. what) end end
"""

SETUP = r"""
__SOURCE__
local function model(name, kind, parts)
  return newModel(name, kind, parts)
end
local function body(name) return newPart(name or "Body") end
local function part(name) return newPart(name or "Part") end
local function motor(name) return newPart(name or "HeadTurn", "Motor6D") end
"""

SPEC_MIXED = r"""
local bat = model("CaveBat", nil, { body("Body"), part("Wing") })
attach(bat, motor("HeadTurn"))
local moth = model("HG_Creature_W02_02_moth", nil, { body("Body"), part("Wing") })
attach(moth, motor("HeadTurn"))
local crab = model("HG_Creature_W03_04", "crab", { body("Shell"), part("Leg") })
attach(crab, motor("HeadTurn"))
local rock = model("RandomVase", nil, { body("Body") })
MODELS = { bat, moth, crab, rock }
_G.HG_CREATURE_RECOLL()
local joined = table.concat(PRINTED, "\n")
want(joined:find("idle motions: 9 on 3 models", 1, true) ~= nil, "three creatures give nine motions: " .. joined)
want(joined:find("CaveBat in VillageCavern: 3 motions", 1, true) ~= nil, "exact CaveBat keeps its motions")
want(joined:find("LanternMoth in VillageCavern: 3 motions", 1, true) ~= nil, "prefixed W02 moth gets motions")
want(joined:find("CaveCrab in VillageCavern: 3 motions", 1, true) ~= nil, "Kind crab gets motions")
REAL_PRINT("PASS5 R10 MIXED OK")
"""

SPEC_PREFIXED = r"""
local w03 = model("HG_Creature_W03_02_crab", "crystal crab", { body("Shell"), part("Wing") })
attach(w03, motor("HeadTurn"))
local w02 = model("HG_Creature_W02_09_skitter", nil, { body("Body"), part("Antenna") })
local jar = model("HG_Creature_W02_77_lantern", nil, { body("Body") })
MODELS = { w03, w02, jar }
_G.HG_CREATURE_RECOLL()
local joined = table.concat(PRINTED, "\n")
want(joined:find("idle motions: 5 on 2 models", 1, true) ~= nil, "crab 3 plus skitter 2 motions: " .. joined)
want(joined:find("CaveCrab in VillageCavern: 3 motions", 1, true) ~= nil, "W03 Kind crab counted")
want(joined:find("SandSkitter in VillageCavern: 2 motions", 1, true) ~= nil, "W02 prefixed skitter counted")
want(joined:find("LanternMoth in VillageCavern: none", 1, true) ~= nil, "unknown suffixed model is not counted as a moth: " .. joined)
REAL_PRINT("PASS5 R10 PREFIXED OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.source = SRC.read_text(encoding="utf-8")

    def test_creature_idle_matches_suffix_and_kind(self) -> None:
        for phrase in (
            "local KIND_ALIASES = CreatureKinds.ALIASES",
            "local function creatureKind(model): string?",
            'model:GetAttribute("Kind")',
            'string.sub(name, -#alias) == alias',
            "local kind = creatureKind(m)",
            'd.Name == "Mundane_Lion" or creatureKind(d)',
            "table.insert(list, { model = m, name = kind,",
            'add(m, kind, sway, "sway"',
        ):
            self.assertIn(phrase, self.source, phrase)
        self.assertNotIn("local wanted = { CaveBat = 2, GlowMoth = 3, RockBeetle = 1 }", self.source)
        self.assertEqual(1, self.source.count("workspace:GetDescendants()"))

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SOURCE__", self.source) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "idle.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_exact_prefixed_and_kind_creatures_idle_together(self) -> None:
        self.run_spec(SPEC_MIXED, "PASS5 R10 MIXED OK")

    def test_w02_and_w03_prefixed_names_and_kind_attributes_idle(self) -> None:
        self.run_spec(SPEC_PREFIXED, "PASS5 R10 PREFIXED OK")


if __name__ == "__main__":
    unittest.main()
