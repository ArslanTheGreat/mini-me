"""Shared checks and headless Luau shims for NPC pass 1 on the v794 baseline."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"

SHIRTS = {
    6728405745, 80479989846578, 15731673609, 12814588593, 987696890,
    23784268, 6714776044, 121992352935793, 112878033548602,
}
PANTS = {11199196921, 6185594263, 4128128295, 5346881935}


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def code_only(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def luau_binary() -> str | None:
    for candidate in (
        ROOT / ".tools" / "luau.exe",
        ROOT / ".tools" / "luau",
        ROOT / ".tools" / "dl" / "luau" / "luau.exe",
        ROOT / ".tools" / "dl" / "luau" / "luau",
    ):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def run_luau(shim: str, source: str, spec: str, marker: str, strip_return: str) -> tuple[int, str]:
    binary = luau_binary()
    if not binary:
        raise unittest.SkipTest("no Luau binary in .tools or PATH")
    if source.rstrip().endswith(strip_return):
        source = source.rsplit(strip_return, 1)[0]
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "npc.spec.luau"
        path.write_text(shim + "\n" + source + "\n" + spec, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    return run.returncode, run.stdout + run.stderr


PEOPLE_SHIM = r"""
warn = function(...) end
local NOW = 0
local PART_CREATIONS = 0
local IN_ENGINE = false
local CAPTURED_RIG = nil
local CAPTURED_DESC = nil
local MOVES = {}
local HEARTBEAT = {}
local ACTIVE_PLAYERS = {}
local WORKSPACE_REF = nil
local BASE_CF = { tag = "base_cf" }

local function vec(x, y, z)
  local v = { X = x or 0, Y = y or 0, Z = z or 0 }
  setmetatable(v, {
    __add = function(a, b) return vec(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end,
    __sub = function(a, b) return vec(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end,
    __mul = function(a, b)
      if type(b) == "number" then return vec(a.X * b, a.Y * b, a.Z * b) end
      return vec(a.X * b.X, a.Y * b.Y, a.Z * b.Z)
    end,
    __div = function(a, b)
      if type(b) == "number" then return vec(a.X / b, a.Y / b, a.Z / b) end
      return vec(a.X / b.X, a.Y / b.Y, a.Z / b.Z)
    end,
    __call = function(self) return self end,
    __index = function(t, k)
      if k == "Magnitude" then return math.sqrt(t.X * t.X + t.Y * t.Y + t.Z * t.Z) end
      if k == "Unit" then
        local m = math.sqrt(t.X * t.X + t.Y * t.Y + t.Z * t.Z)
        if m < 0.0001 then return vec(0, 0, -1) end
        return vec(t.X / m, t.Y / m, t.Z / m)
      end
      return nil
    end,
  })
  return v
end
local Vector3 = { new = function(x, y, z) return vec(x, y, z) end }
Vector3.zero = vec(0, 0, 0)

local cfMul
local function makeCF(x, y, z, look)
  local o = { tag = "cf", X = x or 0, Y = y or 0, Z = z or 0, Position = vec(x, y, z), LookVector = look or vec(0, 0, -1) }
  function o:Lerp(other, alpha) return other end
  function o:VectorToObjectSpace(p) return p end
  setmetatable(o, { __mul = function(a, b) return cfMul(a, b) end })
  return o
end
local CFrame = {}
function CFrame.new(x, y, z)
  if type(x) == "table" and type(y) == "table" then return makeCF(x.X or 0, x.Y or 0, x.Z or 0) end
  return makeCF(x, y, z)
end
function CFrame.Angles(rx, ry, rz) return { tag = "angles", rx = rx or 0, ry = ry or 0, rz = rz or 0 } end
function CFrame.lookAt(a, b)
  local d = vec((b.X or 0) - (a.X or 0), (b.Y or 0) - (a.Y or 0), (b.Z or 0) - (a.Z or 0))
  if d.Magnitude < 0.001 then d = vec(0, 0, -1) end
  local l = d.Unit()
  return makeCF(a.X, a.Y, a.Z, l)
end
cfMul = function(a, b)
  if a and a.tag == "angles" then return makeCF(0, 0, 0, vec(0, 0, -1)) end
  local out = makeCF(a and a.X or 0, a and a.Y or 0, a and a.Z or 0, a and a.LookVector or vec(0, 0, -1))
  if b and b.tag == "angles" then
    out.RX = b.rx or 0
    out.RY = b.ry or 0
    out.RZ = b.rz or 0
  end
  return out
end
BASE_CF = makeCF(0, 0, 0)

local Color3 = { fromRGB = function(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end }
local Vector2 = { new = function(x, y) return { X = x or 0, Y = y or 0 } end }
local UDim2 = { fromScale = function(x, y) return { X = x, Y = y } end,
  new = function(xs, xo, ys, yo) return { XS = xs, XO = xo, YS = ys, YO = yo } end }
local UDim = { new = function(s, o) return { S = s, O = o } end }
local RaycastParams = { new = function() return {} end }
local function enumSub()
  local sub = {}
  return setmetatable(sub, { __index = function(s, k) local v = { Name = k }; rawset(s, k, v); return v end })
end
local Enum = setmetatable({}, { __index = function(t, k) local sub = enumSub(); rawset(t, k, sub); return sub end })

local function newInstance(class)
  local o = { Name = "", _children = {}, _attrs = {} }
  rawset(o, "_class", class)
  if class == "Part" then o.Transparency = 0 end
  function o:IsA(c)
    if c == class then return true end
    if class == "Part" and c == "BasePart" then return true end
    if class == "Motor6D" and (c == "JointInstance" or c == "Instance") then return true end
    if c == "GuiObject" and (class == "Frame" or class == "TextLabel" or class == "TextButton" or class == "ImageLabel" or class == "ImageButton" or class == "ScrollingFrame" or class == "TextBox") then return true end
    return c == "Instance"
  end
  function o:GetChildren() return self._children end
  function o:GetDescendants()
    local out = {}
    local function walk(node)
      for _, child in ipairs(node._children) do
        table.insert(out, child)
        walk(child)
      end
    end
    walk(self)
    return out
  end
  function o:FindFirstChild(name, recursive)
    for _, child in ipairs(self._children) do
      if child.Name == name then return child end
    end
    if recursive then
      for _, child in ipairs(self._children) do
        local found = child:FindFirstChild(name, true)
        if found then return found end
      end
    end
    return nil
  end
  function o:FindFirstChildOfClass(class)
    for _, child in ipairs(self._children) do
      if child:IsA(class) then return child end
    end
    return nil
  end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:Destroy()
    local old = rawget(self, "_parent")
    if old and old._children then
      for i, child in ipairs(old._children) do
        if child == self then table.remove(old._children, i); break end
      end
    end
    rawset(self, "_parent", nil)
  end
  function o:SetStateEnabled() end
  function o:MoveTo(target) table.insert(MOVES, target) end
  function o:IsDescendantOf(ancestor)
    local node = rawget(self, "_parent")
    while node ~= nil do
      if node == ancestor then return true end
      node = rawget(node, "_parent")
    end
    if WORKSPACE_REF ~= nil and ancestor == WORKSPACE_REF and rawget(self, "_parent") ~= nil then
      return true
    end
    return false
  end
  function o:PivotTo(cf)
    rawset(self, "_pivot", cf)
    local root = self:FindFirstChild("HumanoidRootPart")
    if root then
      rawset(root, "CFrame", cf)
      rawset(root, "Position", cf.Position or vec(cf.X, cf.Y, cf.Z))
    end
  end
  function o:GetPivot()
    return rawget(self, "_pivot") or CFrame.new(0, 0, 0)
  end
  setmetatable(o, {
    __index = function(t, k)
      if k == "Parent" then return rawget(t, "_parent") end
      return nil
    end,
    __newindex = function(t, k, v)
      if k == "Parent" then
        rawset(t, "_parent", v)
        if v and rawget(v, "_children") then table.insert(rawget(v, "_children"), t) end
      else
        rawset(t, k, v)
      end
    end,
  })
  return o
end

local Instance = {}
function Instance.new(class)
  if class == "Part" and not IN_ENGINE then PART_CREATIONS += 1 end
  local o = newInstance(class)
  if class == "Motor6D" then
    o.C0 = BASE_CF
    o.Transform = BASE_CF
  end
  return o
end

local rawTypeof = typeof
function typeof(v)
  if type(v) == "table" and type(v.FindFirstChild) == "function" then return "Instance" end
  return rawTypeof(v)
end

local function addPart(model, name, size, pos)
  local p = Instance.new("Part")
  p.Name = name
  p.Size = size
  p.Position = pos
  p.CFrame = makeCF(pos.X, pos.Y, pos.Z)
  p.Anchored = false
  p.Parent = model
  return p
end

local Players = {}
function Players:GetPlayerFromCharacter() return nil end
function Players:GetPlayers() return ACTIVE_PLAYERS end
function Players:CreateHumanoidModelFromDescription(desc, rigType)
  CAPTURED_DESC = desc
  CAPTURED_RIG = rigType
  IN_ENGINE = true
  local model = Instance.new("Model")
  model.Name = "R6"
  addPart(model, "HumanoidRootPart", vec(2, 2, 1), vec(0, 3, 0))
  addPart(model, "Head", vec(2, 2, 2), vec(0, 4.5, 0))
  addPart(model, "Torso", vec(2, 2, 1), vec(0, 3, 0))
  addPart(model, "Left Arm", vec(1, 2, 1), vec(-1.5, 3, 0))
  addPart(model, "Right Arm", vec(1, 2, 1), vec(1.5, 3, 0))
  addPart(model, "Left Leg", vec(1, 2, 1), vec(-0.5, 1, 0))
  addPart(model, "Right Leg", vec(1, 2, 1), vec(0.5, 1, 0))
  local humanoid = Instance.new("Humanoid")
  humanoid.Name = "Humanoid"
  humanoid.Parent = model
  for _, name in ipairs({ "RootJoint", "Neck", "Left Shoulder", "Right Shoulder", "Left Hip", "Right Hip" }) do
    local joint = Instance.new("Motor6D")
    joint.Name = name
    joint.Parent = model
  end
  IN_ENGINE = false
  return model
end

local RunService = {}
RunService.Heartbeat = {
  Connect = function(self, fn) table.insert(HEARTBEAT, fn); return { Disconnect = function() end } end,
}
local workspace = { Raycast = function() return nil end, FindFirstChild = function() return nil end }
WORKSPACE_REF = workspace
local game = { GetService = function(_, name)
  if name == "Players" then return Players end
  if name == "RunService" then return RunService end
  return {}
end }
workspace.CurrentCamera = nil

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
local function fireHeartbeat(dt)
  for _, fn in ipairs(HEARTBEAT) do fn(dt) end
end
"""


NPC_SHIM = r"""
warn = function(...) end
local NOW = 10
os = { clock = function() return NOW end }
local Enum = setmetatable({}, { __index = function(t, k)
  local sub = setmetatable({}, { __index = function(s, sk) local v = { Name = sk }; rawset(s, sk, v); return v end })
  rawset(t, k, sub)
  return sub
end })
local SENT = {}
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end
  function s:Fire(...) for _, fn in ipairs(self.handlers) do fn(...) end end
  return s
end
local function newInstance(class)
  local o = { Name = "", _children = {}, _attrs = {}, Value = "" }
  rawset(o, "_class", class)
  if class == "ProximityPrompt" then o.Triggered = signal() end
  if class == "RemoteEvent" then
    o.OnServerEvent = signal()
    function o:FireClient(player, name, lines)
      table.insert(SENT, { player = player, name = name, lines = lines })
    end
  end
  function o:IsA(c) return c == class end
  function o:GetChildren() return self._children end
  function o:GetDescendants()
    local out = {}
    local function walk(node)
      for _, child in ipairs(node._children) do
        table.insert(out, child)
        walk(child)
      end
    end
    walk(self)
    return out
  end
  function o:FindFirstChild(n)
    for _, child in ipairs(self._children) do if child.Name == n then return child end end
    return nil
  end
  function o:FindFirstChildOfClass(c)
    for _, child in ipairs(self._children) do if child:IsA(c) then return child end end
    return nil
  end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:Destroy()
    local old = rawget(self, "_parent")
    if old and old._children then
      for i, child in ipairs(old._children) do
        if child == self then table.remove(old._children, i); break end
      end
    end
    rawset(self, "_parent", nil)
  end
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
        if v and rawget(v, "_children") then table.insert(rawget(v, "_children"), t) end
      else
        rawset(t, k, v)
      end
    end,
  })
  return o
end
local Instance = { new = newInstance }
local ReplicatedStorage = newInstance("ReplicatedStorage")
ReplicatedStorage.Name = "ReplicatedStorage"
local Players = { PlayerRemoving = signal() }
function Players:GetPlayerFromCharacter() return nil end
local workspace = newInstance("Workspace")
workspace.Name = "Workspace"
local WORKSPACE_MODELS = {}
function workspace:GetDescendants() return WORKSPACE_MODELS end
local game = { GetService = function(_, name)
  if name == "Players" then return Players end
  if name == "ReplicatedStorage" then return ReplicatedStorage end
  return {}
end }
local function want(ok, what) if not ok then error("BAD " .. what) end end
local function makeModel(name, personName, displayName)
  local m = newInstance("Model")
  m.Name = name
  if personName ~= nil then m:SetAttribute("PersonName", personName) end
  local h = newInstance("Humanoid")
  h.Name = "Humanoid"
  h.DisplayName = displayName
  h.Parent = m
  return m
end
"""


def talkbox_shim() -> str:
    from scripts.test import test_map_pass4_round5 as base

    shim = base.SHIM.replace(
        "local talkRemote = { OnClientEvent = signal() }",
        "local talkRemote = { OnClientEvent = signal(), sent = {} }\n"
        "function talkRemote:FireServer(action) table.insert(self.sent, action) end",
    )
    assert "sent = {}" in shim
    shim = shim.replace(
        "local RS = {\n  WaitForChild",
        "local RS = {\n  FindFirstChild = function(_, name) if name == \"HG_Talk\" then return talkRemote end return nil end,\n  WaitForChild",
    )
    assert "FindFirstChild = function(_, name) if name" in shim
    shim = shim.replace(
        "talkBox = function() return { x = 12, y = 402, w = 296, h = 110 } end,",
        "talkBox = function(vp) return { x = 12, y = ((vp and vp.h) or 568) - 166, w = 296, h = 110 } end,",
    )
    assert "talkBox = function(vp) return" in shim
    return shim
