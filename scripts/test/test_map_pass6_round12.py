"""Pass 6 round 12: UltimateBar keeps the finished outcome on the bar."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BAR = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateBar.luau"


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
local function newInstance(class, name)
  local o = { _class = class, Name = name or "NIL", _children = {}, _signals = {}, _attrs = {} }
  function o:IsA(c) return self._class == c end
  function o:GetChildren() return self._children end
  function o:FindFirstChild(n)
    for _, child in ipairs(self._children) do if child.Name == n then return child end end
    return nil
  end
  function o:WaitForChild(n) return self:FindFirstChild(n) end
  function o:FindFirstChildOfClass(c)
    for _, child in ipairs(self._children) do if child:IsA(c) then return child end end
    return nil
  end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetAttributeChangedSignal(k)
    local key = "attr:" .. tostring(k)
    if not self._signals[key] then self._signals[key] = signal() end
    return self._signals[key]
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
      for _, name in ipairs({ "Activated", "OnClientEvent", "InputBegan" }) do
        if k == name then
          if not t._signals[k] then t._signals[k] = signal() end
          return t._signals[k]
        end
      end
      return nil
    end,
  })
  return o
end
Instance = { new = newInstance }
local UDim2 = {
  new = function(xs, xo, ys, yo) return { XS = xs, XO = xo, YS = ys, YO = yo } end,
  fromScale = function(x, y) return { XS = x, YS = y } end,
  fromOffset = function(x, y) return { XO = x, YO = y } end,
}
local UDim = { new = function(s, o) return { S = s, O = o } end }
local Color3 = { fromRGB = function(r, g, b) return { R = r, G = g, B = b } end, new = function(r, g, b) return { R = r, G = g, B = b } end }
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

local Ultimate = {
  SHOW = { width = 296, height = 44, text = 12 },
  CINEMATIC = 3.5,
  share = function(c) return math.clamp(c / 100, 0, 1) end,
  label = function(charge) return "FINAL " .. tostring(charge) .. "%" end,
}
local PLAYS = {}
local Cinema = { play = function(opts) table.insert(PLAYS, opts); return true end, playing = function() return false end }
local function noop() end
local Roots = { play = noop }
local GaleWind = { play = noop }
local RadiantRing = { play = noop }
local SCRIPT_PARENT = {
  WaitForChild = function(_, name)
    if name == "UltimateCinema" then return Cinema end
    if name == "VerdantRoots" then return Roots end
    if name == "GaleWind" then return GaleWind end
    if name == "RadiantRing" then return RadiantRing end
    error("no sibling " .. tostring(name))
  end,
}
script = { Parent = SCRIPT_PARENT }
local remote = newInstance("RemoteEvent", "HG_Ultimate")
local Shared = {
  WaitForChild = function(_, name)
    if name == "Ultimate" then return Ultimate end
    error("no shared " .. tostring(name))
  end,
}
local ReplicatedStorage = newInstance("ReplicatedStorage", "ReplicatedStorage")
ReplicatedStorage.WaitForChild = function(_, name)
  if name == "Shared" then return Shared end
  if name == "HG_Ultimate" then return remote end
  return ReplicatedStorage:FindFirstChild(name)
end
ReplicatedStorage.FindFirstChild = function(_, name) return nil end

local guiParent = newInstance("Folder", "PlayerGui")
local player = newInstance("Player", "Tester")
player._attrs = { HG_UltCharge = 0, HG_UltReadyAt = 0, HG_UltFamily = "Ember", HG_UltGirl = "mica" }
player.WaitForChild = function(_, name)
  if name == "PlayerGui" then return guiParent end
  return nil
end
local UserInputService = {
  InputBegan = signal(),
  GetFocusedTextBox = function() return nil end,
}
game = {
  GetService = function(_, name)
    if name == "Players" then return { LocalPlayer = player } end
    if name == "ReplicatedStorage" then return ReplicatedStorage end
    if name == "UserInputService" then return UserInputService end
    return {}
  end,
}
require = function(mod) return mod end
warn = function() end
local SPAWNED = {}
task = {
  spawn = function(fn) table.insert(SPAWNED, fn) end,
  delay = function(_, fn) end,
  wait = function() return 0 end,
}
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
local function find(root, name)
  if root.Name == name then return root end
  for _, child in ipairs(root:GetChildren()) do
    local found = find(child, name)
    if found then return found end
  end
  return nil
end
local function setAttr(name, value)
  player._attrs[name] = value
  player:GetAttributeChangedSignal(name):Fire()
end
"""

SPEC_NORMAL = r"""
local label = find(guiParent, "Label")
want(label ~= nil, "bar label exists")
want(label.Text == "FINAL 0%", "initial label, got " .. tostring(label.Text))
setAttr("HG_UltCharge", 50)
want(label.Text == "FINAL 50%", "normal draw updates the label, got " .. tostring(label.Text))
print("PASS6 R12 NORMAL OK")
"""

SPEC_OUTCOME = r"""
local label = find(guiParent, "Label")
want(label ~= nil, "bar label exists")
remote.OnClientEvent:Fire({ seconds = 3.5, name = "Root Answer", family = "Verdant", outcome = "3 rooted" })
want(#PLAYS == 1, "cinematic started once")
want(type(PLAYS[1].done) == "function", "done callback registered")
PLAYS[1].done()
want(label.Text == "3 rooted", "outcome shown after done, got " .. tostring(label.Text))
setAttr("HG_UltCharge", 75)
want(label.Text == "3 rooted", "next draw tick keeps the outcome, got " .. tostring(label.Text))
print("PASS6 R12 OUTCOME OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.src = BAR.read_text(encoding="utf-8")

    def test_outcome_hold_is_present_in_draw_and_done(self) -> None:
        for phrase in (
            "local OUTCOME_HOLD = 3.0",
            "local outcomeText = nil",
            "local outcomeUntil = 0",
            "if outcomeText and now < outcomeUntil then",
            "outcomeText = nil",
            "outcomeUntil = os.clock() + OUTCOME_HOLD",
            "label.Text = outcomeText",
            "local lastShare = nil",
        ):
            self.assertIn(phrase, self.src, phrase)
        self.assertIn("if text ~= lastText then", self.src)

    def run_bar(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "bar6.spec.luau"
            path.write_text(SHIM + "\n" + self.src + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_normal_draw_updates_the_bar_label(self) -> None:
        self.run_bar(SPEC_NORMAL, "PASS6 R12 NORMAL OK")

    def test_outcome_survives_the_next_draw_tick(self) -> None:
        self.run_bar(SPEC_OUTCOME, "PASS6 R12 OUTCOME OK")


if __name__ == "__main__":
    unittest.main()
