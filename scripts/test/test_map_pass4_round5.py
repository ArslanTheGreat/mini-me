"""Pass 4 round 5: opening FieldBag closes the talk box, clears its prompt and gives the walk back."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
TALK = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TalkBox.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local _G = { HG_bagOpen = false }
local NOW = 0
os = { clock = function() return NOW end }
Enum = {
  Font = { BuilderSansBold = "BuilderSansBold" },
  KeyCode = { Escape = "Escape" },
  TextXAlignment = { Left = "Left" },
  TextYAlignment = { Top = "Top" },
}
Color3 = { fromRGB = function() return {} end }
UDim = { new = function() return {} end }
UDim2 = { new = function() return {} end, fromOffset = function() return {} end, fromScale = function() return {} end }
Vector2 = { new = function(x, y) return { X = x or 0, Y = y or 0 } end }

local function signal()
  local s = { handlers = {} }
  function s:Connect(fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end
  function s:Fire(...)
    for _, fn in ipairs(self.handlers) do fn(...) end
  end
  return s
end

local function newInstance(class, name)
  local o = { _class = class, Name = name or "", Visible = true, Enabled = true, Text = "", _children = {}, _attrs = {} }
  o.Activated = signal()
  function o:IsA(c) return self._class == c end
  function o:GetChildren() return self._children end
  function o:GetDescendants() return self._children end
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

local playerGui = newInstance("PlayerGui", "PlayerGui")
local hum = { WalkSpeed = 18, Parent = true }
local char = { FindFirstChildOfClass = function(_, c) if c == "Humanoid" then return hum end return nil end }
player = {
  Name = "Tester",
  Character = char,
  CharacterRemoving = signal(),
  _attrs = {},
  WaitForChild = function(_, name) if name == "PlayerGui" then return playerGui end return playerGui end,
}
function player:SetAttribute(k, v) self._attrs[k] = v end
function player:GetAttribute(k) return self._attrs[k] end

local Shared = {
  WaitForChild = function(_, name)
    if name == "HudLayout" then
      return {
        CARD_NAME = 16,
        BAG_PANEL_H = 260,
        viewport = function(w, h) return { w = w, h = h } end,
        talkBox = function() return { x = 12, y = 402, w = 296, h = 110 } end,
        bottomBar = function() return { row = { x = 0, y = 500, w = 320, h = 44 } } end,
        guideRect = function() return { x = 12, y = 214, w = 566, h = 96 } end,
        bagRect = function(_, h) return { x = 12, y = 214, w = 296, h = h } end,
        crosses = function() return false end,
        displayName = function(name) return tostring(name) end,
      }
    end
    if name == "CloseButton" then
      return {
        W = 100, H = 26, INSET = 6,
        make = function(parent)
          local button = newInstance("TextButton", "Close")
          button.Parent = parent
          return button
        end,
      }
    end
    error("no shared " .. tostring(name))
  end,
}
local talkRemote = { OnClientEvent = signal() }
function talkRemote:IsA(c) return c == "RemoteEvent" end
local RS = {
  WaitForChild = function(_, name)
    if name == "Shared" then return Shared end
    if name == "HG_Talk" then return talkRemote end
    error("no replicated " .. tostring(name))
  end,
}
local UserInputService = { InputBegan = signal() }
local heartbeat = signal()
local RunService = { Heartbeat = heartbeat }
local Players = { LocalPlayer = player }
game = {
  GetService = function(_, name)
    if name == "Players" then return Players end
    if name == "ReplicatedStorage" then return RS end
    if name == "UserInputService" then return UserInputService end
    if name == "RunService" then return RunService end
    return {}
  end,
}
workspace = { CurrentCamera = { ViewportSize = Vector2.new(320, 568) } }
require = function(mod) return mod end
task = { wait = function() return 0 end, spawn = function(fn) fn() end, delay = function(_, fn) fn() end }

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SPEC_GLOBAL_BAG = r"""
local fieldBag = Instance.new("ScreenGui", "FieldBag")
fieldBag.Enabled = false
fieldBag.Parent = playerGui
_G.HG_bagOpen = false
talkRemote.OnClientEvent:Fire("Person Shopkeeper", { "Good ore buys good gear.", "Bring me a core and we will talk." })
want(box.Visible == true, "talk box opens")
want(catcher.Visible == true, "outside catcher opens")
want(box:GetAttribute("TalkOpen") == true, "TalkOpen is true while talking")
want(box:GetAttribute("TalkText") ~= "", "talk text is set while talking")
want(who.Text ~= "", "who line is set while talking")
want(hum.WalkSpeed == 0, "talking stops the walk")
fieldBag.Enabled = true
_G.HG_bagOpen = true
heartbeat:Fire()
want(box.Visible == false, "the talk box is closed when FieldBag opens")
want(catcher.Visible == false, "the outside catcher is hidden")
want(box:GetAttribute("TalkOpen") == false, "the talk prompt is cleared")
want(box:GetAttribute("TalkWho") == "", "TalkWho is cleared")
want(box:GetAttribute("TalkText") == "", "TalkText is cleared")
want(box:GetAttribute("TalkLines") == 0, "TalkLines is cleared")
want(who.Text == "", "the who label is cleared")
for i = 1, 3 do want(rows[i].Text == "", "line " .. i .. " is cleared") end
want(hum.WalkSpeed == 18, "the walk speed is given back")
print("PASS4 R5 GLOBAL BAG OK")
"""

SPEC_GUI_BAG = r"""
local fieldBag = Instance.new("ScreenGui", "FieldBag")
fieldBag.Enabled = false
fieldBag.Parent = playerGui
_G.HG_bagOpen = false
talkRemote.OnClientEvent:Fire("Person Shopkeeper", { "Good ore buys good gear." })
want(box.Visible == true and hum.WalkSpeed == 0, "talk box opens and stops the walk")
fieldBag.Enabled = true
heartbeat:Fire()
want(box.Visible == false, "an enabled FieldBag screen closes the talk box")
want(box:GetAttribute("TalkOpen") == false, "the talk prompt is cleared")
want(box:GetAttribute("TalkText") == "", "TalkText is cleared")
want(hum.WalkSpeed == 18, "the walk speed is given back")
print("PASS4 R5 GUI BAG OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass4Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = TALK.read_text(encoding="utf-8")

    def test_fieldbag_detection_and_prompt_clear_are_in_talkbox(self) -> None:
        for phrase in (
            'local panels = { "HG_Bag", "HG_Gems", "HG_Shop", "GearGui" }',
            "local function fieldBagOpen(): boolean",
            "if _G.HG_bagOpen == true then",
            'local gui = playerGui:FindFirstChild("FieldBag")',
            'gui:IsA("ScreenGui") and gui.Enabled == true',
            "if fieldBagOpen() then",
            "TalkBox.hide()",
            'box:SetAttribute("TalkOpen", false)',
            'box:SetAttribute("TalkWho", "")',
            'box:SetAttribute("TalkText", "")',
            'box:SetAttribute("TalkLines", 0)',
            "who.Text = \"\"",
            "shown = {}",
            "giveWalkBack()",
        ):
            self.assertIn(phrase, self.raw, phrase)
        field = self.raw[self.raw.index("local function fieldBagOpen"):self.raw.index("local function watch()")]
        hide = self.raw[self.raw.index("function TalkBox.hide()"):self.raw.index("local function build()")]
        self.assertIn("if fieldBagOpen() then", field)
        self.assertLess(field.index("if fieldBagOpen() then"), field.index("for _, name in ipairs(panels) do"))
        self.assertLess(hide.index('box:SetAttribute("TalkOpen", false)'), hide.index("giveWalkBack()"))
        self.assertLess(hide.index("who.Text = \"\""), hide.index("giveWalkBack()"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = self.raw
        if source.rstrip().endswith("return TalkBox"):
            source = source.rsplit("return TalkBox", 1)[0]
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "talkbox.spec.luau"
            path.write_text(SHIM + "\n" + source + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_headless_bag_open_closes_talk_box_and_clears_prompt(self) -> None:
        self.run_headless(SPEC_GLOBAL_BAG, "PASS4 R5 GLOBAL BAG OK")

    def test_headless_enabled_fieldbag_gui_alone_closes_talk_box(self) -> None:
        self.run_headless(SPEC_GUI_BAG, "PASS4 R5 GUI BAG OK")


if __name__ == "__main__":
    unittest.main()
