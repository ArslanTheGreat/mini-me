"""Pass 7 round 4: ToolInput spyglass follows the live camera and restores the old one on swap."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "ToolInput.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn)
    table.insert(self.handlers, fn)
    return { Disconnect = function() end }
  end
  function s:Fire(...)
    for _, fn in ipairs(table.clone(self.handlers)) do fn(...) end
  end
  return s
end
local function newObj(class, name)
  local o = { _class = class, Name = name or "", _children = {}, _attrs = {}, _signals = {}, Enabled = true, Brightness = 1, Range = 22 }
  function o:IsA(c) return self._class == c or (c == "BasePart" and self._class == "Part") end
  function o:GetChildren() return self._children end
  function o:FindFirstChild(n)
    for _, c in ipairs(self._children) do if c.Name == n then return c end end
    return nil
  end
  function o:FindFirstChildOfClass(c)
    for _, ch in ipairs(self._children) do if ch:IsA(c) then return ch end end
    return nil
  end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetAttributeChangedSignal(k)
    local key = "attr:" .. tostring(k)
    if not self._signals[key] then self._signals[key] = signal() end
    return self._signals[key]
  end
  function o:Destroy() rawset(self, "_parent", nil) end
  setmetatable(o, {
    __newindex = function(t, k, v)
      if k == "Parent" then
        local old = rawget(t, "_parent")
        if old and old._children then
          for i, ch in ipairs(old._children) do if ch == t then table.remove(old._children, i); break end end
        end
        rawset(t, "_parent", v)
        if v and v._children then table.insert(v._children, t) end
      else
        rawset(t, k, v)
      end
    end,
    __index = function(t, k)
      if k == "Parent" then return rawget(t, "_parent") end
      for _, ch in ipairs(rawget(t, "_children") or {}) do
        if ch.Name == k then return ch end
      end
      local signals = rawget(t, "_signals")
      if signals and (k == "ChildAdded" or k == "ChildRemoved" or k == "CharacterAdded" or k == "CharacterRemoving" or k == "Activated") then
        if not signals[k] then signals[k] = signal() end
        return signals[k]
      end
      return nil
    end,
  })
  return o
end
Instance = { new = function(class) return newObj(class, "") end }
typeof = function(v)
  if type(v) == "table" and v._class ~= nil then return "Instance" end
  if type(v) == "table" and v.R ~= nil and v.G ~= nil and v.B ~= nil then return "Color3" end
  return type(v)
end
local Color3 = { fromRGB = function(r, g, b) return { R = r, G = g, B = b } end }
local player = newObj("Player", "Tester")
local char = newObj("Model", "Char")
player.Character = char
local workspace = newObj("Workspace", "Workspace")
workspace.CurrentCamera = newObj("Camera", "CamA")
workspace.CurrentCamera.FieldOfView = 70
function workspace:GetPropertyChangedSignal(name)
  local key = "prop:" .. name
  if not self._signals[key] then self._signals[key] = signal() end
  return self._signals[key]
end
local ReplicatedStorage = newObj("ReplicatedStorage", "RS")
ReplicatedStorage.FindFirstChild = function() return nil end
local ContextActionService = { BindAction = function() end }
local enumCache = {}
local Enum = setmetatable({}, { __index = function(t, k)
  if not enumCache[k] then
    local sub = {}
    enumCache[k] = setmetatable({}, { __index = function(_, sk)
      if not sub[sk] then sub[sk] = { Name = sk } end
      return sub[sk]
    end })
  end
  return enumCache[k]
end })
game = {
  GetService = function(_, name)
    if name == "Players" then return { LocalPlayer = player } end
    if name == "ReplicatedStorage" then return ReplicatedStorage end
    if name == "ContextActionService" then return ContextActionService end
    return {}
  end,
}
warn = function() end
local function want(ok, what) if not ok then error("BAD " .. what) end end
local function newTool(id, base)
  local t = newObj("Tool", id .. "Tool")
  t:SetAttribute("ToolId", id)
  if base then t:SetAttribute("BaseColour", base) end
  local h = newObj("Part", "Handle")
  h.Color = base
  h.Parent = t
  return t, h
end
local function addChild(parent, child)
  rawset(child, "_parent", parent)
  table.insert(parent._children, child)
  parent.ChildAdded:Fire(child)
end
local function removeChild(parent, child)
  for i, c in ipairs(parent._children) do if c == child then table.remove(parent._children, i); break end end
  rawset(child, "_parent", nil)
  parent.ChildRemoved:Fire(child)
end
local function sameColor(a, b)
  return type(a) == "table" and type(b) == "table" and a.R == b.R and a.G == b.G and a.B == b.B
end
"""

SETUP = r"""
__SOURCE__
"""

SPEC_SWAP = r"""
local camA = workspace.CurrentCamera
local camB = newObj("Camera", "CamB")
camB.FieldOfView = 90
local tool, handle = newTool("spyglass")
addChild(char, tool)
player:SetAttribute("SpyglassOn", true)
player:GetAttributeChangedSignal("SpyglassOn"):Fire()
want(camA.FieldOfView == 24, "spyglass zooms camera A, got " .. tostring(camA.FieldOfView))
workspace.CurrentCamera = camB
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(camA.FieldOfView == 70, "old camera restored to 70 on swap, got " .. tostring(camA.FieldOfView))
want(camB.FieldOfView == 24, "new camera zoomed to 24 on swap, got " .. tostring(camB.FieldOfView))
player:SetAttribute("SpyglassOn", false)
player:GetAttributeChangedSignal("SpyglassOn"):Fire()
want(camB.FieldOfView == 90, "new camera restored to its 90 base, got " .. tostring(camB.FieldOfView))
want(camA.FieldOfView == 70, "old camera stays at its 70 base, got " .. tostring(camA.FieldOfView))
print("PASS7 R4 SWAP OK")
"""

SPEC_SWAPBACK = r"""
local camA = workspace.CurrentCamera
local camB = newObj("Camera", "CamB")
camB.FieldOfView = 90
local tool, handle = newTool("spyglass")
addChild(char, tool)
player:SetAttribute("SpyglassOn", true)
player:GetAttributeChangedSignal("SpyglassOn"):Fire()
workspace.CurrentCamera = camB
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(camA.FieldOfView == 70 and camB.FieldOfView == 24, "swap once keeps both cameras right")
workspace.CurrentCamera = camA
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(camB.FieldOfView == 90, "camera B restored when swapping back, got " .. tostring(camB.FieldOfView))
want(camA.FieldOfView == 24, "camera A zooms again on swap back, got " .. tostring(camA.FieldOfView))
player:SetAttribute("SpyglassOn", false)
player:GetAttributeChangedSignal("SpyglassOn"):Fire()
want(camA.FieldOfView == 70, "camera A restored on off, got " .. tostring(camA.FieldOfView))
print("PASS7 R4 SWAPBACK OK")
"""


class MapPass7Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.src = SRC.read_text(encoding="utf-8")

    def test_spyglass_tracks_camera_and_restores_base_fov(self) -> None:
        self.assertIn("local spyglassCamera: Camera? = nil", self.src)
        self.assertIn("if spyglassCamera ~= camera then", self.src)
        self.assertIn("spyglassCamera.FieldOfView = spyglassBase", self.src)
        self.assertIn("spyglassBase = camera.FieldOfView", self.src)
        self.assertIn('workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(sync)', self.src)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SOURCE__", self.src.rstrip().removesuffix('return "ToolInput ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "toolinput74.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_camera_swap_moves_the_zoom_and_restores_the_old_camera(self) -> None:
        self.run_headless(SPEC_SWAP, "PASS7 R4 SWAP OK")

    def test_swap_back_zooms_the_original_camera_again_and_restores_both(self) -> None:
        self.run_headless(SPEC_SWAPBACK, "PASS7 R4 SWAPBACK OK")


if __name__ == "__main__":
    unittest.main()
