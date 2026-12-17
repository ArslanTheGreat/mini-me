"""Pass 5 round 11: CreatureShells builds NeckPivot and HeadTurn for prefixed and Kind creatures."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureShells.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local PRINTED = {}
local REAL_PRINT = print
local CF_TAG = 0
local function newCF(tag)
  CF_TAG += 1
  return { tag = tag or CF_TAG, ToObjectSpace = function(self, other) return newCF("local:" .. tostring(self.tag) .. ":" .. tostring(other.tag)) end }
end
CFrame = { new = function() return newCF() end }
Vector3 = { new = function(x, y, z) return { X = x or 0, Y = y or 0, Z = z or 0 } end }
local function newInst(class, name)
  local o = { Name = name or "", _class = class, _children = {}, _parent = nil, CFrame = newCF(), Size = nil }
  function o:IsA(c) return self._class == c or (c == "BasePart" and self._class == "Part") end
  function o:GetChildren() return self._children end
  function o:FindFirstChild(n, recursive)
    for _, c in ipairs(self._children) do
      if c.Name == n then return c end
      if recursive then
        local found = c:FindFirstChild(n, true)
        if found then return found end
      end
    end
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
  function o:FindFirstChildOfClass(c)
    for _, child in ipairs(self._children) do if child:IsA(c) then return child end end
    return nil
  end
  function o:GetAttribute(k) return self._attrs and self._attrs[k] end
  function o:Destroy() self.Parent = nil end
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

local function part(name, class) local p = newInst(class or "Part", name); return p end
local function model(name, kind, parts)
  local m = newInst("Model", name)
  m._attrs = { Kind = kind }
  for _, p in ipairs(parts or {}) do p.Parent = m end
  return m
end

local MODELS = {}
workspace = { GetDescendants = function() return MODELS end }
local PLAYERS = {}
local Players = {
  GetPlayerFromCharacter = function(_, m) return nil end,
  GetPlayers = function() return PLAYERS end,
}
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
game = { GetService = function(_, name) if name == "Players" then return Players end if name == "ReplicatedStorage" then return RSMock end return {} end }
print = function(...)
  local a = {}
  for i = 1, select("#", ...) do a[i] = tostring(select(i, ...)) end
  table.insert(PRINTED, table.concat(a, " "))
end
local function want(ok, what) if not ok then error("BAD " .. what) end end
"""

SETUP = r"""
local Shells = (function()
__SOURCE__
end)()
local function body(name) local p = part(name or "Body"); return p end
local function head() return part("Head") end
local function crest() return part("Crest") end
local function eye() return part("Eye") end
local function findNeck(m)
  local found = nil
  for _, d in ipairs(m:GetDescendants()) do if d.Name == "NeckPivot" then found = d end end
  return found
end
local function findMotor(m)
  local found = nil
  for _, d in ipairs(m:GetDescendants()) do
    if d.Name == "HeadTurn" and d._class == "Motor6D" then found = d end
  end
  return found
end
"""

SPEC_KIND = r"""
local crab = model("HG_Creature_W03_02_crab", "crab", { body("Shell"), head(), eye(), part("Leg") })
local moth = model("HG_Creature_W02_04_moth", "moth", { body("Body"), crest(), eye() })
local rock = model("GlowMoth", nil, { body("Body"), crest() })
MODELS = { crab, moth, rock }
Shells.start()
local joined = table.concat(PRINTED, "\n")
want(findNeck(crab) ~= nil and findMotor(crab) ~= nil, "W03 Kind crab gets NeckPivot and HeadTurn")
want(findNeck(moth) ~= nil and findMotor(moth) ~= nil, "W02 Kind moth gets NeckPivot and HeadTurn")
want(findNeck(rock) ~= nil and findMotor(rock) ~= nil, "exact BETA name still gets its neck")
want(findMotor(crab).Part1 == findNeck(crab), "HeadTurn Part1 is the new NeckPivot")
want(joined:find("3 creatures given a neck pivot", 1, true) ~= nil, "three pivots printed: " .. joined)
REAL_PRINT("PASS5 R11 KIND OK")
"""

SPEC_OWNERSHIP = r"""
local lion = model("Mundane_Lion", nil, { body("Torso"), head() })
local bat = model("HG_Creature_W02_08_bat", "bat", { body("Body"), crest() })
local unsupported = model("HG_Creature_W03_99_jar", nil, { body("Body"), crest() })
MODELS = { lion, bat, unsupported }
local own = { [lion] = true }
Players.GetPlayerFromCharacter = function(_, m) return own[m] and m.Player or nil end
local old = lion
old.Player = old
Players.GetPlayers = function() return {} end
Shells.start()
want(findNeck(bat) ~= nil and findMotor(bat) ~= nil, "prefixed Kind bat gets a neck")
want(findNeck(lion) == nil, "player character named Mundane_Lion is never rebuilt")
want(findNeck(unsupported) == nil, "unknown prefixed model is left alone")
local joined = table.concat(PRINTED, "\n")
want(joined:find("1 creatures given a neck pivot", 1, true) ~= nil, "only the bat is counted: " .. joined)
REAL_PRINT("PASS5 R11 OWNERSHIP OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.source = SRC.read_text(encoding="utf-8")

    def test_creature_shells_matches_kind_and_prefixed_names(self) -> None:
        for phrase in (
            "local WANTED = {",
            "Mundane_Lion = true",
            "local KIND_ALIASES = CreatureKinds.ALIASES",
            "local function kindOf(model): string?",
            'model:GetAttribute("Kind")',
            "string.sub(name, -#alias) == alias",
            "if m:IsA(\"Model\") and kindOf(m) and not ownedByPlayer(m) then",
            "local _wanted = WANTED",
            "local function ownedByPlayer(model): boolean",
        ):
            self.assertIn(phrase, self.source, phrase)
        self.assertNotIn("local wanted = { CaveBat = true, GlowMoth = true, RockBeetle = true, Mundane_Lion = true }", self.source)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SOURCE__", self.source) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "shells.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_prefixed_w02_w03_and_kind_creatures_get_neck_pivots(self) -> None:
        self.run_spec(SPEC_KIND, "PASS5 R11 KIND OK")

    def test_player_owned_lion_is_still_refused_and_unknown_model_skipped(self) -> None:
        self.run_spec(SPEC_OWNERSHIP, "PASS5 R11 OWNERSHIP OK")


if __name__ == "__main__":
    unittest.main()
