"""Pass 4 round 11: girl gear inventory and outfits save and load with the profile."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GEAR = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlGear.luau"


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

local Color3 = {}
function Color3.fromRGB(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end

local function newInstance(class, name)
  local o = { _class = class, Name = name or "", _children = {}, Parent = nil, destroyed = false }
  function o:IsA(c) return self._class == c end
  function o:GetChildren() return self._children end
  function o:FindFirstChild(n)
    for _, child in ipairs(self._children) do if child.Name == n then return child end end
    return nil
  end
  function o:Destroy() self.destroyed = true; self.Parent = nil end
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

local function newPlayer(name, userId)
  return { Name = name, UserId = userId }
end

local PROFILES = {}
local SAVES = 0
local SaveMock = {}
function SaveMock.profile(player)
  if not PROFILES[player.UserId] then PROFILES[player.UserId] = {} end
  return PROFILES[player.UserId]
end
function SaveMock.save(player) SAVES += 1 end

local DeepWellMock = {
  GIRLS = {
    { id = "miner", name = "Mica Vale", role = "Miner", accent = "amber" },
    { id = "fighter", name = "Pippa Posy", role = "Fighter", accent = "rose" },
  },
}

local ReplicatedStorage = newInstance("ReplicatedStorage", "ReplicatedStorage")
local ServerStorage = newInstance("ServerStorage", "ServerStorage")
local workspace = newInstance("Workspace", "Workspace")
local PlayersMock = {
  list = {},
  PlayerAdded = signal(),
  PlayerRemoving = signal(),
  GetPlayers = function(self) return self.list end,
}
game = {
  GetService = function(_, name)
    if name == "Players" then return PlayersMock end
    if name == "ReplicatedStorage" then return ReplicatedStorage end
    if name == "ServerStorage" then return ServerStorage end
    return {}
  end,
}
script = {
  Parent = {
    WaitForChild = function(_, name)
      if name == "Save" then return SaveMock end
      if name == "DeepWell" then return DeepWellMock end
      error("no sibling " .. tostring(name))
    end,
  },
}
require = function(mod) return mod end
warn = function() end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end

local function plain(value, path)
  local t = type(value)
  if t == "table" then
    local r, g, b = rawget(value, "R"), rawget(value, "G"), rawget(value, "B")
    if type(r) == "number" and type(g) == "number" and type(b) == "number" then
      local n = 0
      for _ in pairs(value) do n += 1 end
      if n == 3 then error("BAD Color3 leaked into " .. path) end
    end
    for k, v in pairs(value) do
      if type(k) ~= "string" and type(k) ~= "number" then error("BAD key type in " .. path) end
      plain(v, path .. "." .. tostring(k))
    end
  elseif t ~= "string" and t ~= "number" and t ~= "boolean" then
    error("BAD non-plain value in " .. path .. ": " .. t)
  end
end

local function findGirl(state, id)
  for _, girl in ipairs(state.girls) do
    if girl.id == id then return girl end
  end
  error("BAD no girl " .. tostring(id))
end
"""

SETUP = r"""
local GirlGear = (function()
__GEAR_SOURCE__
end)()
GirlGear.start()
local control = ServerStorage:FindFirstChild("GearControl")
local function grant(socket, grade, source)
  return control:FindFirstChild("Grant").OnInvoke(socket, grade, source)
end
"""

SPEC_REJOIN = r"""
local p = newPlayer("Mica", 201)
PlayersMock.list = { p }
PlayersMock.PlayerAdded:Fire(p)
want(type(PROFILES[201].gear) == "table", "first join creates gear slot")
grant("hands", "A", "seam")
grant("charm", "S", "bank")
grant("head", "B", "creature")
want(#PROFILES[201].gear.inventory.hands == 1, "hands saved")
want(#PROFILES[201].gear.inventory.charm == 1, "charm saved")
want(#PROFILES[201].gear.inventory.head == 1, "head saved")
local ok, line = GirlGear.equip(p, "miner", "hands")
want(ok, "equip hands: " .. tostring(line))
ok, line = GirlGear.equip(p, "miner", "charm")
want(ok, "equip charm: " .. tostring(line))
ok, line = GirlGear.equip(p, "fighter", "head")
want(ok, "equip head: " .. tostring(line))
want(PROFILES[201].gear.outfits.miner.hands.grade == "A", "miner hands saved")
want(PROFILES[201].gear.outfits.miner.charm.grade == "S", "miner charm saved")
want(PROFILES[201].gear.outfits.fighter.head.grade == "B", "fighter head saved")
plain(PROFILES[201].gear, "gear")
local savesBefore = SAVES
PlayersMock.PlayerRemoving:Fire(p)
want(SAVES > savesBefore, "leaving saves gear")
PlayersMock.list = {}
local p2 = newPlayer("Mica", 201)
PlayersMock.list = { p2 }
PlayersMock.PlayerAdded:Fire(p2)
local s = GirlGear.state(p2)
local miner = findGirl(s, "miner")
local fighter = findGirl(s, "fighter")
want(miner.sockets[2].grade == "A" and string.find(miner.sockets[2].label, "A tool", 1, true), "miner hands restored: " .. tostring(miner.sockets[2].label))
want(miner.sockets[3].grade == "S" and string.find(miner.sockets[3].label, "S charm", 1, true), "miner charm restored: " .. tostring(miner.sockets[3].label))
want(fighter.sockets[1].grade == "B" and string.find(fighter.sockets[1].label, "B helmet", 1, true), "fighter head restored: " .. tostring(fighter.sockets[1].label))
want(miner.sockets[2].carried == 1, "bag hands restored")
want(miner.sockets[3].carried == 1, "bag charm restored")
want(fighter.sockets[1].carried == 1, "bag head restored")
want(GirlGear.dustOnHit(p2) == 2, "miner hands effective restored, got " .. tostring(GirlGear.dustOnHit(p2)))
want(GirlGear.health(p2, "fighter") == 140, "fighter head health restored, got " .. tostring(GirlGear.health(p2, "fighter")))
want(GirlGear.charge(p2, "miner") == 145, "miner charm charge restored, got " .. tostring(GirlGear.charge(p2, "miner")))
print("PASS4 R11 REJOIN OK")
"""

SPEC_BEST_CLEAR = r"""
local p = newPlayer("Pippa", 202)
PlayersMock.list = { p }
PlayersMock.PlayerAdded:Fire(p)
grant("head", "B", "creature")
grant("hands", "A", "seam")
grant("charm", "S", "bank")
local ok, line = GirlGear.equipBest(p, "miner")
want(ok, "equipBest miner: " .. tostring(line))
want(PROFILES[202].gear.outfits.miner.head.grade == "B", "best head saved")
want(PROFILES[202].gear.outfits.miner.hands.grade == "A", "best hands saved")
want(PROFILES[202].gear.outfits.miner.charm.grade == "S", "best charm saved")
local savesBefore = SAVES
PlayersMock.PlayerRemoving:Fire(p)
want(SAVES > savesBefore, "equipBest persisted before leave")
PlayersMock.list = {}
local p2 = newPlayer("Pippa", 202)
PlayersMock.list = { p2 }
PlayersMock.PlayerAdded:Fire(p2)
local miner = findGirl(GirlGear.state(p2), "miner")
want(miner.sockets[1].grade == "B" and miner.sockets[2].grade == "A" and miner.sockets[3].grade == "S", "equipBest restored")
local savesBeforeClear = SAVES
local cleared, cline = GirlGear.clear(p2, "miner")
want(cleared, "clear: " .. tostring(cline))
want(SAVES > savesBeforeClear, "clear saves")
want(next(PROFILES[202].gear.outfits.miner) == nil, "clear saved empty outfit")
want(#PROFILES[202].gear.inventory.head == 1 and #PROFILES[202].gear.inventory.hands == 1 and #PROFILES[202].gear.inventory.charm == 1, "clear keeps bag")
PlayersMock.PlayerRemoving:Fire(p2)
PlayersMock.list = {}
local p3 = newPlayer("Pippa", 202)
PlayersMock.list = { p3 }
PlayersMock.PlayerAdded:Fire(p3)
local miner3 = findGirl(GirlGear.state(p3), "miner")
want(miner3.sockets[1].grade == "" and miner3.sockets[2].grade == "" and miner3.sockets[3].grade == "", "cleared outfit stays empty after rejoin")
want(miner3.sockets[1].carried == 1 and miner3.sockets[2].carried == 1 and miner3.sockets[3].carried == 1, "bag survives clear and rejoin")
print("PASS4 R11 BEST CLEAR OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass4Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GEAR.read_text(encoding="utf-8")
        self.push = self.raw[self.raw.index("local function push("):self.raw.index("-- a seam drops a tool part")]
        self.equip = self.raw[self.raw.index("function GirlGear.equip("):self.raw.index("function GirlGear.equipBest(")]
        self.best = self.raw[self.raw.index("function GirlGear.equipBest("):self.raw.index("function GirlGear.clear(")]
        self.clear = self.raw[self.raw.index("function GirlGear.clear("):self.raw.index("-- ---------------------------------------------------------------- the panel state")]
        self.start = self.raw[self.raw.index("function GirlGear.start()"):]

    def test_gear_is_saved_loaded_and_plain_data(self) -> None:
        for phrase in (
            "local function gearSnapshot(player: Player)",
            "local function restoreGear(player: Player, saved)",
            "local function saveGear(player: Player)",
            "local function loadGear(player: Player)",
            "profile.gear = gearSnapshot(player)",
            "restoreGear(player, profile.gear)",
            "profile.gear = gearSnapshot(player)",
            "return makeItem(socket, grade, tostring(raw.source or \"seam\"))",
        ):
            self.assertIn(phrase, self.raw, phrase)
        snap = self.raw[self.raw.index("local function itemSnapshot"):self.raw.index("local function itemFromSnapshot")]
        self.assertNotIn("colour", snap, "snapshot must not store a Color3")
        for phrase in ("socket = item.socket", "grade = item.grade", "source = item.source", "value = item.value"):
            self.assertIn(phrase, snap)
        self.assertIn("saveGear(player)", self.push)
        self.assertIn("saveGear(player)", self.equip)
        self.assertIn("saveGear(player)", self.best)
        self.assertIn("saveGear(player)", self.clear)
        self.assertIn("loadGear(player)", self.start)
        self.assertIn("GirlGear.dressAll(player)", self.start)
        self.assertIn("saveGear(player)", self.start[self.start.index("Players.PlayerRemoving:Connect"):])

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__GEAR_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "gear.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_rejoin_keeps_bag_and_equipped_outfits(self) -> None:
        self.run_spec(SPEC_REJOIN, "PASS4 R11 REJOIN OK")

    def test_equip_best_and_clear_persist_across_rejoin(self) -> None:
        self.run_spec(SPEC_BEST_CLEAR, "PASS4 R11 BEST CLEAR OK")


if __name__ == "__main__":
    unittest.main()
