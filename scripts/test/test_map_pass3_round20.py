"""Pass 3 round 20: a respawn while holding the pickaxe no longer flashes No pickaxe equipped.

Also checks the 71b3e491 toast fix: the banner stays hidden while the pickaxe is in the Backpack.
"""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
PICK = CLIENT / "PickaxeClient.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local NOW = 0
local DELAYED = {}

local function proxy()
  local p = {}
  setmetatable(p, {
    __index = function(t, k) local v = proxy(); rawset(t, k, v); return v end,
    __call = function() return proxy() end,
  })
  return p
end
Enum = proxy()
Color3 = { fromRGB = function() return {} end }
UDim = { new = function() return {} end }
UDim2 = { new = function() return {} end, fromOffset = function() return {} end, fromScale = function() return {} end }
Vector2 = { new = function() return {} end }
Vector3 = { new = function(x, y, z) return { X = x or 0, Y = y or 0, Z = z or 0 } end }
os = { clock = function() return NOW end }

local function signal()
  local s = { handlers = {} }
  function s:Connect(fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end
  function s:Fire(...) for _, fn in ipairs(self.handlers) do fn(...) end end
  return s
end


Instance = {
  new = function(class)
    local o = { _class = class, Name = "", Visible = false }
    function o:IsA(c) return c == self._class end
    function o:Destroy() end
    return o
  end,
}

local attrs = { BETA_Pick = 2 }
local gui = {}
gui.GetAttribute = function(_, key) if key == "EdgeMenu" then return nil end return nil end
gui.GetAttributeChangedSignal = function() return signal() end
local backpack = nil
player = {
  Character = nil,
  CameraMode = nil,
  CameraMinZoomDistance = 0,
  CameraMaxZoomDistance = 0,
  CharacterAdded = signal(),
  CharacterRemoving = signal(),
  WaitForChild = function(_, name) if name == "PlayerGui" then return gui end return {} end,
  FindFirstChildOfClass = function(_, class) if class == "Backpack" then return backpack end return nil end,
  GetAttribute = function(_, key) return attrs[key] end,
  GetAttributeChangedSignal = function() return signal() end,
}
local Players = { LocalPlayer = player }
local RS = {
  WaitForChild = function(_, name)
    if name == "Shared" then
      return {
        WaitForChild = function(_, inner)
          if inner == "PickaxeSwing" then
            return {
              attach = function() end,
              detach = function() end,
              idle = function() end,
              length = function() return 0.666 end,
            }
          end
          if inner == "PickaxeTiers" then return { TARGET_STUDS = 3.3, MAX_TIER = 8 } end
          if inner == "Pickaxe" then
            return {
              fit = function(tool)
                local h = tool and tool:FindFirstChild("Handle")
                if not h then return nil end
                return h.Size
              end,
            }
          end
          error("no shared " .. tostring(inner))
        end,
      }
    end
    error("no replicated " .. tostring(name))
  end,
}
game = { GetService = function(_, name)
  if name == "Players" then return Players end
  if name == "ReplicatedStorage" then return RS end
  return {}
end }

task = {
  wait = function(seconds) return seconds or 0 end,
  delay = function(seconds, fn) table.insert(DELAYED, { at = NOW + (seconds or 0), fn = fn }) end,
  defer = function(fn) table.insert(DELAYED, { at = NOW, fn = fn }) end,
  spawn = function(fn) table.insert(DELAYED, { at = NOW, fn = fn }) end,
}

local function newChar()
  local ch = { _children = {}, Parent = true, ChildAdded = signal(), ChildRemoved = signal() }
  function ch:GetChildren() return self._children end
  function ch:FindFirstChildOfClass(class) return class == "Humanoid" and { _class = "Humanoid", Health = 100 } or nil end
  function ch:IsA(class) return class == "Model" end
  return ch
end

function require(mod) return mod end
script = { Parent = { WaitForChild = function(_, name)
  if name == "PickaxeCarry" then return { attach = function() end, detach = function() end, reset = function() end } end
  error("no client sibling " .. tostring(name))
end } }
local rawTypeof = typeof
typeof = function(v) if type(v) == "table" and (v._class or type(v.IsA) == "function") then return "Instance" end return rawTypeof(v) end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SPEC_WINDOW = r"""
local char = newChar()
player.Character = char
NOW = 10
player.CharacterAdded:Fire(char)
want(notice.Visible == false, "no No pickaxe warning when the respawn starts")
NOW = 10.7
refresh()
want(notice.Visible == false, "still no warning inside the 1.0 s settle window")
print("RESPAWN WINDOW QUIET OK")
"""

SPEC_AFTER = r"""
local char = newChar()
player.Character = char
NOW = 20
player.CharacterAdded:Fire(char)
NOW = 21.2
local ran = 0
for _, item in ipairs(DELAYED) do
  if not item.done and item.at <= NOW then
    item.done = true
    pcall(item.fn)
    ran += 1
  end
end
want(ran >= 1, "the delayed post-window refresh ran")
want(notice.Visible == true, "a pickaxe still missing after the window shows the warning")
player.CharacterRemoving:Fire()
want(notice.Visible == false, "the warning hides when the character is removed")
print("RESPAWN AFTER WINDOW WARN OK")
"""

SPEC_BAG = r"""
local char = newChar()
player.Character = char
backpack = {
  IsA = function(_, class) return class == "Backpack" end,
  GetChildren = function()
    return {
      {
        IsA = function(_, class) return class == "Tool" end,
        GetAttribute = function(_, key) return key == "ToolId" and "pickaxe" or nil end,
        FindFirstChild = function(_, name)
          if name == "Handle" then
            return { IsA = function(_, class) return class == "BasePart" end }
          end
          return nil
        end,
      },
    }
  end,
}
NOW = 30
player.CharacterAdded:Fire(char)
NOW = 32
refresh()
want(notice.Visible == false, "no warning while the pickaxe sits in the Backpack")
backpack = nil
refresh()
want(notice.Visible == true, "the warning shows when no pickaxe is in hand or bag")
print("BACKPACK PICKAXE QUIET OK")
"""


class MapPass3Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = PICK.read_text(encoding="utf-8")

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        client = self.raw
        if client.rstrip().endswith('return "PickaxeClient ready"'):
            client = client.rsplit('return "PickaxeClient ready"', 1)[0]
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "pickaxe.spec.luau"
            path.write_text(SHIM + "\n" + client + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_respawn_mutes_the_false_banner_and_schedules_a_recheck(self) -> None:
        for phrase in (
            "local noticeMutedUntil = 0",
            "local backpack = player:FindFirstChildOfClass(\"Backpack\")",
            "local inBag = backpack ~= nil and pickaxeIn(backpack) ~= nil",
            "notice.Visible = tool == nil and not inBag and tierNow() > 0 and os.clock() >= noticeMutedUntil",
            "noticeMutedUntil = os.clock() + 1.0",
            "notice.Visible = false",
            "task.wait(0.6)",
            "watch(char)",
            "task.delay(0.5, refresh)",
            "task.delay(1.2, refresh)",
            "player.CharacterRemoving:Connect(function()",
        ):
            self.assertIn(phrase, self.raw, phrase)
        self.assertNotIn("notice.Visible = tool == nil and tierNow() > 0\n", self.raw)
        added = self.raw[self.raw.index("player.CharacterAdded:Connect(function(char)"):self.raw.index('player:GetAttributeChangedSignal("BETA_Pick")')]
        self.assertLess(added.index("noticeMutedUntil = os.clock() + 1.0"), added.index("task.wait(0.6)"))
        self.assertLess(added.index("task.wait(0.6)"), added.index("watch(char)"))
        self.assertLess(added.index("watch(char)"), added.index("task.delay(0.5, refresh)"))
        self.assertLess(added.index("task.delay(0.5, refresh)"), added.index("task.delay(1.2, refresh)"))

    def test_headless_respawn_window_stays_quiet(self) -> None:
        self.run_headless(SPEC_WINDOW, "RESPAWN WINDOW QUIET OK")

    def test_headless_missing_pickaxe_warns_after_window_and_hides_on_remove(self) -> None:
        self.run_headless(SPEC_AFTER, "RESPAWN AFTER WINDOW WARN OK")
        self.run_headless(SPEC_BAG, "BACKPACK PICKAXE QUIET OK")


if __name__ == "__main__":
    unittest.main()
