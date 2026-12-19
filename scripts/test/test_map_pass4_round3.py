"""Pass 4 round 3: the pickaxe returns on the first frame the respawn body can hold a tool."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
OWN = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolOwn.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local WAIT_COUNT = 0
local WAITS = {}
local WAITING = {}
local SPAWNED = {}
local EQUIPS = {}
local NOW = 0

local function signal()
  local s = { handlers = {} }
  function s:Connect(fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end
  function s:Fire(...)
    for _, fn in ipairs(self.handlers) do
      local co = coroutine.create(fn)
      local ok, err = coroutine.resume(co, ...)
      if not ok then error(err) end
      if coroutine.status(co) ~= "dead" then table.insert(WAITING, { co = co }) end
    end
  end
  return s
end

local function newInstance(class, name)
  local o = { _class = class, Name = name or "", _children = {}, _attrs = {}, _parent = nil }
  function o:IsA(c) return self._class == c end
  function o:GetChildren() return self._children end
  function o:GetDescendants() return {} end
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
  function o:Destroy() self.Parent = nil end
  setmetatable(o, {
    __index = function(t, k)
      if k == "Parent" then return rawget(t, "_parent") end
      return nil
    end,
    __newindex = function(t, k, v)
      if k == "Parent" then
        local old = rawget(t, "_parent")
        if old and old._children then
          for i, child in ipairs(old._children) do
            if child == t then table.remove(old._children, i); break end
          end
        end
        rawset(t, "_parent", v)
        if v and v._children then table.insert(v._children, t) end
      else
        rawset(t, k, v)
      end
    end,
  })
  return o
end

Instance = { new = newInstance }
workspace = { Name = "Workspace", _children = {} }
Enum = setmetatable({}, { __index = function() return setmetatable({}, { __index = function() return {} end }) end })
local RS = newInstance("ReplicatedStorage", "ReplicatedStorage")
local ServerStorage = newInstance("ServerStorage", "ServerStorage")
local StarterPack = newInstance("StarterPack", "StarterPack")
-- Pickaxe pass 6 round 18 (f2201547): ToolOwn.start cleans equipBusy on PlayerRemoving.
local Players = { _players = {}, PlayerAdded = signal(), PlayerRemoving = signal(), GetPlayers = function(self) return self._players end }

local Tools = {
  IDS = { "pickaxe", "sack", "lantern", "spyglass", "shield", "bandage" },
  build = function(id, tier)
    local name = "HG_Tool_" .. id
    if id == "pickaxe" then
      name = if tier == "stone" then "Stone Pickaxe" else "Wood Pickaxe"
    end
    local tool = newInstance("Tool", name)
    tool:SetAttribute("ToolId", id)
    tool:SetAttribute("Tier", tier)
    tool.Equipped = signal()
    tool.Unequipped = signal()
    return tool
  end,
}
local Pickaxe = {
  tierFor = function(pick) if (tonumber(pick) or 0) >= 2 then return "stone" else return "wood" end end,
  grip = function(tool, char) tool:SetAttribute("Gripped", true) end,
  ungrip = function() end,
  fit = function() end,
}
local PickaxeTiers = {
  forPick = function(pick)
    if (tonumber(pick) or 0) >= 2 then return { name = "Stone Pickaxe" } end
    return { name = "Wood Pickaxe" }
  end,
}
local Shared = {
  WaitForChild = function(_, name)
    if name == "Tools" then return Tools end
    if name == "Pickaxe" then return Pickaxe end
    if name == "PickaxeTiers" then return PickaxeTiers end
    error("no shared " .. tostring(name))
  end,
}
RS.WaitForChild = function(_, name)
  if name == "Shared" then return Shared end
  error("no replicated " .. tostring(name))
end
function RS:FindFirstChild(name)
  for _, child in ipairs(self._children) do if child.Name == name then return child end end
  return nil
end
function ServerStorage:FindFirstChild(name)
  for _, child in ipairs(self._children) do if child.Name == name then return child end end
  return nil
end

game = {
  GetService = function(_, name)
    if name == "Players" then return Players end
    if name == "ReplicatedStorage" then return RS end
    if name == "ServerStorage" then return ServerStorage end
    if name == "StarterPack" then return StarterPack end
    return {}
  end,
}
require = function(mod) return mod end

task = {
  spawn = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  defer = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  delay = function(seconds, fn) table.insert(SPAWNED, { fn = fn, at = NOW + (seconds or 0) }) end,
  wait = function(seconds)
    WAIT_COUNT += 1
    table.insert(WAITS, seconds or 0)
    return coroutine.yield(seconds or 0)
  end,
}

local function advanceFrame()
  local list = WAITING
  WAITING = {}
  for _, item in ipairs(list) do
    local ok, err = coroutine.resume(item.co)
    if not ok then error(err) end
    if coroutine.status(item.co) ~= "dead" then table.insert(WAITING, { co = item.co }) end
  end
end

local function makeChar(name, withBag)
  local char = newInstance("Model", name)
  char.Parent = workspace
  local hum = newInstance("Humanoid", "Humanoid")
  hum._char = char
  hum.Parent = char
  function hum:UnequipTools() end
  function hum:EquipTool(tool)
    tool.Parent = self._char
    table.insert(EQUIPS, { char = self._char.Name, waits = WAIT_COUNT, waitList = table.clone(WAITS) })
  end
  local bag = nil
  if withBag then
    bag = newInstance("Backpack", "Backpack")
  end
  return char, hum, bag
end

local player = {
  _class = "Player",
  Name = "Tester",
  UserId = 1,
  Parent = workspace,
  Character = nil,
  _bag = nil,
  _attributes = { BETA_Pick = 2, HG_Tools = "sack" },
  CharacterAdded = signal(),
  _children = {},
}
function player:IsA(c) return c == "Player" end
function player:FindFirstChildOfClass(c)
  if c == "Backpack" then return self._bag end
  return nil
end
function player:GetAttribute(k) return self._attributes[k] end
function player:SetAttribute(k, v) self._attributes[k] = v end
function player:GetAttributeChangedSignal() return signal() end
Player = player
local rawTypeof = typeof
typeof = function(v) if type(v) == "table" and v._class then return "Instance" end return rawTypeof(v) end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP_PLAYER = r"""
local startChar, startHum, startBag = makeChar("Start", true)
player.Character = startChar
player._bag = startBag
Players._players = { player }
local ToolOwn = require(requirePath)
ToolOwn.start()
EQUIPS = {}
WAIT_COUNT = 0
WAITS = {}
"""

SPEC_IMMEDIATE = r"""
local char, hum, bag = makeChar("Respawn1", true)
player.Character = char
player._bag = bag
player.CharacterAdded:Fire(char)
want(#EQUIPS == 1, "one hand-back")
want(EQUIPS[1].char == "Respawn1", "the new character is the one equipped")
want(EQUIPS[1].waits == 0, "the pickaxe equips before any frame wait")
want(#EQUIPS[1].waitList == 0, "no frame or timer wait comes before the first-frame equip")
want(char:FindFirstChild("Stone Pickaxe") ~= nil, "Stone Pickaxe is in the new hand")
want(toolIn == nil or toolIn == "ok", "control")
print("PASS4 R3 IMMEDIATE OK")
"""

SPEC_STALE = r"""
local oldChar, oldHum = makeChar("OldRespawn", false)
player.Character = oldChar
player._bag = nil
player.CharacterAdded:Fire(oldChar)
want(#EQUIPS == 0, "nothing equips while the new body cannot hold a tool")
local newChar, newHum, newBag = makeChar("NewRespawn", true)
player.Character = newChar
player._bag = newBag
player.CharacterAdded:Fire(newChar)
advanceFrame()
want(#EQUIPS == 1, "exactly one hand-back after the newest respawn")
want(EQUIPS[1].char == "NewRespawn", "only the newest character gets the pickaxe")
want(EQUIPS[1].waits <= 1, "only the waiting frame, never a 0.6 or 0.2 timer")
for _, waited in ipairs(EQUIPS[1].waitList) do
  want(waited ~= 0.6 and waited ~= 0.2, "no fixed 0.6 or 0.2 hand-back wait")
end
want(oldChar:FindFirstChild("Stone Pickaxe") == nil, "the stale character gets no tool")
want(newChar:FindFirstChild("Stone Pickaxe") ~= nil, "the newest character holds the pickaxe")
print("PASS4 R3 STALE OK")
"""


class MapPass4Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = OWN.read_text(encoding="utf-8")
        self.handler = self.raw[self.raw.index("local function handBack"):self.raw.index('player:GetAttributeChangedSignal("BETA_Pick")')]

    def test_respawn_waits_frame_by_frame_then_syncs_and_equips(self) -> None:
        for phrase in (
            "local function handBack(player, char)",
            "while player.Parent and player.Character == char and char.Parent do",
            'local hum = char:FindFirstChildOfClass("Humanoid")',
            'local bag = player:FindFirstChildOfClass("Backpack")',
            "if hum and bag then",
            "ToolOwn.sync(player)",
            "if player.Character == char and char.Parent then",
            'pcall(ToolOwn.equip, player, "pickaxe")',
            "task.wait()",
            "player.CharacterAdded:Connect(function(char)",
            "handBack(player, char)",
        ):
            self.assertIn(phrase, self.handler, phrase)
        self.assertNotIn("task.wait(0.6)", self.handler)
        self.assertNotIn("task.wait(0.2)", self.handler)
        self.assertLess(self.handler.index("ToolOwn.sync(player)"), self.handler.index('pcall(ToolOwn.equip, player, "pickaxe")'))
        self.assertLess(self.handler.index("if hum and bag then"), self.handler.index("task.wait()"))
        self.assertEqual(1, self.raw.count("local function handBack(player, char)"))

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        spec_source = (
            SHIM
            + "\nlocal ToolOwn = (function()\n" + self.raw + "\nend)()\n"
            + SETUP_PLAYER.replace("local ToolOwn = require(requirePath)\n", "")
            + spec
        )
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "toolown.spec.luau"
            path.write_text(spec_source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_headless_respawn_equips_on_the_first_frame(self) -> None:
        self.run_spec(SPEC_IMMEDIATE.replace('want(toolIn == nil or toolIn == "ok", "control")\n', ""), "PASS4 R3 IMMEDIATE OK")

    def test_headless_stale_respawn_waits_and_equips_only_the_newest(self) -> None:
        self.run_spec(SPEC_STALE, "PASS4 R3 STALE OK")


if __name__ == "__main__":
    unittest.main()
