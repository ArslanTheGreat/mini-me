"""Pass 4 round 18: a second rare-drop banner waits its turn instead of being hidden early."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local _G = {}
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn)
    local conn = { Connected = true }
    local entry = { fn = fn, conn = conn }
    table.insert(self.handlers, entry)
    function conn:Disconnect()
      if not self.Connected then return end
      self.Connected = false
      for i, e in ipairs(s.handlers) do
        if e == entry then table.remove(s.handlers, i); break end
      end
    end
    return conn
  end
  function s:Fire(...)
    for _, entry in ipairs(table.clone(self.handlers)) do entry.fn(...) end
  end
  return s
end

local SIGNAL_NAMES = {
  Died = true, ChildAdded = true, ChildRemoved = true, OnClientEvent = true,
  CharacterAdded = true, PlayerRemoving = true, MouseEnter = true, MouseLeave = true,
  MouseButton1Down = true, MouseButton1Up = true, Activated = true, InputBegan = true, InputEnded = true,
  RenderStepped = true, Heartbeat = true,
}

local function newInstance(class, name)
  local o = { _class = class, Name = name or "", _children = {}, _signals = {}, _attrs = {}, Parent = nil, destroyed = false }
  function o:IsA(c) return self._class == c end
  function o:GetChildren() return self._children end
  function o:FindFirstChild(n)
    for _, child in ipairs(self._children) do if child.Name == n then return child end end
    return nil
  end
  function o:FindFirstChildOfClass(c)
    for _, child in ipairs(self._children) do if child:IsA(c) then return child end end
    return nil
  end
  function o:WaitForChild(n) return self:FindFirstChild(n) end
  function o:GetDescendants() return self._children end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetPropertyChangedSignal(prop)
    local key = "__prop_" .. prop
    if not self._signals[key] then self._signals[key] = signal() end
    return self._signals[key]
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
      if SIGNAL_NAMES[k] then
        if not t._signals[k] then t._signals[k] = signal() end
        return t._signals[k]
      end
      return nil
    end,
  })
  return o
end
Instance = { new = newInstance }

local CFrame = { new = function(x, y, z) return { X = x or 0, Y = y or 0, Z = z or 0 } end }
local Vector3MT = {
  __mul = function(a, s) return setmetatable({ X = a.X * s, Y = a.Y * s, Z = a.Z * s }, Vector3MT) end,
  __add = function(a, b) return setmetatable({ X = a.X + b.X, Y = a.Y + b.Y, Z = a.Z + b.Z }, Vector3MT) end,
}
local function v3(x, y, z) return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0 }, Vector3MT) end
local Vector3 = { new = v3, zero = v3(0, 0, 0) }
local Color3 = {
  new = function(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end,
  fromRGB = function(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end,
}
local UDim2 = {
  new = function(xs, xo, ys, yo) return { XS = xs, XO = xo, YS = ys, YO = yo } end,
  fromScale = function(x, y) return { XS = x, YS = y } end,
  fromOffset = function(x, y) return { XO = x, YO = y } end,
}
local UDim = { new = function(s, o) return { S = s, O = o } end }
local Vector2 = { new = function(x, y) return { X = x, Y = y } end }
local Enum = setmetatable({}, { __index = function() return setmetatable({}, { __index = function() return {} end }) end })

local Juice = {
  CONFIG = { enabled = true, flashSize = 1, chipCount = 2, numberSize = 24, bannerSeconds = 2.2,
    criticalColour = Color3.fromRGB(255, 120, 96),
    shakeLight = { seconds = 0.1, amplitude = 0.2 }, shakeHeavy = { seconds = 0.2, amplitude = 0.4 } },
  ORDER = { "timber", "village", "dark", "vault" },
  profile = function() return { hit = {} } end,
  on = function() return true end,
  isRare = function(grade) return grade == "A" or grade == "S" end,
  hitPoints = function() return 1 end,
  fxSummary = function() return "fx ready" end,
  feelSummary = function() return "feel ready" end,
}
local Seams = { all = function() return {} end }
local Shared = {
  WaitForChild = function(_, name)
    if name == "PickaxeJuice" then return Juice end
    if name == "Seams" then return Seams end
    error("no shared " .. tostring(name))
  end,
}
TweenInfo = { new = function(...) return {} end }

local function point(x, y, z)
  return setmetatable({ X = x, Y = y, Z = z, __type = "Vector3" }, {
    __sub = function(a, b)
      local dx, dy, dz = a.X - b.X, a.Y - b.Y, a.Z - b.Z
      return { Magnitude = math.sqrt(dx * dx + dy * dy + dz * dz) }
    end,
  })
end

typeof = function(v)
  if type(v) == "table" then
    if v._class then return "Instance" end
    local t = rawget(v, "__type")
    if t then return t end
    if v.R ~= nil and v.G ~= nil and v.B ~= nil then return "Color3" end
  end
  return type(v)
end
local holder = newInstance("Folder", "Cores")
local coreA = newInstance("BasePart", "GemCore")
coreA.Position = point(0, 0, 0)
coreA.Parent = holder
coreA:SetAttribute("Grade", "A")
coreA:SetAttribute("GradeName", "EMBER")
local coreB = newInstance("BasePart", "GemCore")
coreB.Position = point(10, 0, 0)
coreB.Parent = holder
coreB:SetAttribute("Grade", "S")
coreB:SetAttribute("GradeName", "TIDE")
local CORES = { coreA, coreB }

local remotes = newInstance("Folder", "MineLifeRemotes")
local impact = newInstance("RemoteEvent", "Impact")
impact.Parent = remotes
local pop = newInstance("RemoteEvent", "CorePop")
pop.Parent = remotes
local ReplicatedStorage = newInstance("ReplicatedStorage", "ReplicatedStorage")
ReplicatedStorage.WaitForChild = function(_, name)
  if name == "Shared" then return Shared end
  if name == "MineLifeRemotes" then return remotes end
  return ReplicatedStorage:FindFirstChild(name)
end
local playerGui = newInstance("Folder", "PlayerGui")
local player = newInstance("Player", "Tester")
player.UserId = 1
player.WaitForChild = function(_, name)
  if name == "PlayerGui" then return playerGui end
  return nil
end
player.CharacterAdded = signal()
local PlayersMock = {
  LocalPlayer = player,
  PlayerRemoving = signal(),
  GetPlayers = function() return { player } end,
}
local RunService = { RenderStepped = signal(), Heartbeat = signal() }
local TweenService = { Create = function() return { Play = function() end, Cancel = function() end } end }
local CollectionService = {
  GetTagged = function(_, tag)
    if tag == "GemCore" then return CORES end
    return {}
  end,
  GetInstanceAddedSignal = function() return signal() end,
  GetInstanceRemovedSignal = function() return signal() end,
}
local workspace = newInstance("Workspace", "Workspace")
workspace.CurrentCamera = nil

game = {
  GetService = function(_, name)
    if name == "Players" then return PlayersMock end
    if name == "ReplicatedStorage" then return ReplicatedStorage end
    if name == "RunService" then return RunService end
    if name == "TweenService" then return TweenService end
    if name == "CollectionService" then return CollectionService end
    return {}
  end,
}
require = function(mod) return mod end
warn = function() end

local SPAWNED = {}
local DELAYED = {}
task = {
  spawn = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  defer = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  delay = function(seconds, fn, ...) table.insert(DELAYED, { seconds = seconds, fn = fn, args = { ... } }) end,
  wait = function(seconds) return coroutine.yield(seconds or 0) end,
}

local function runDelay(index)
  local entry = DELAYED[index]
  if not entry then error("no delayed callback " .. tostring(index)) end
  local co = coroutine.create(entry.fn)
  local ok, wait = coroutine.resume(co, table.unpack(entry.args or {}))
  if not ok then error("delayed error: " .. tostring(wait)) end
  while coroutine.status(co) ~= "dead" do
    ok, wait = coroutine.resume(co)
    if not ok then error("delayed error: " .. tostring(wait)) end
  end
end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
__JUICE_SOURCE__
local gui = playerGui:FindFirstChild("HG_Juice")
want(gui ~= nil, "HG_Juice exists")
local banner = gui:FindFirstChild("HG_RareBanner")
want(banner ~= nil, "rare banner exists")
local FIRST = "RARE ORE - GRADE EMBER"
local SECOND = "RARE ORE - GRADE TIDE"
"""

SPEC_TWO = r"""
pop.OnClientEvent:Fire(coreA.Position, "A")
pop.OnClientEvent:Fire(coreB.Position, "S")
want(banner.Visible == true, "first banner is visible")
want(banner.Text == FIRST, "first banner shows first text, got " .. tostring(banner.Text))
want(#DELAYED == 1, "second banner waits without starting its own timer, got " .. tostring(#DELAYED))
runDelay(1)
want(banner.Text == FIRST, "first banner keeps its text during fade")
want(#DELAYED == 2, "fade schedules the hide")
runDelay(2)
want(banner.Text == SECOND, "second banner shows after the first fully hides, got " .. tostring(banner.Text))
want(banner.Visible == true, "second banner is visible for its own window")
want(#DELAYED == 3, "second banner has its own full timer")
runDelay(3)
runDelay(4)
want(banner.Visible == false, "second banner hides after its own window")
print("PASS4 R18 TWO DROPS OK")
"""

SPEC_FADE = r"""
pop.OnClientEvent:Fire(coreA.Position, "A")
runDelay(1)
pop.OnClientEvent:Fire(coreB.Position, "S")
want(banner.Visible == true, "first banner is still fading")
want(banner.Text == FIRST, "late second drop waits during the first fade, got " .. tostring(banner.Text))
want(#DELAYED == 2, "late second drop adds no early timer")
runDelay(2)
want(banner.Text == SECOND, "late second drop shows after the first hide")
want(banner.Visible == true, "late second banner stays visible")
runDelay(3)
runDelay(4)
want(banner.Visible == false, "late second banner hides after its full window")
print("PASS4 R18 LATE DROP OK")
"""


class MapPass4Round18(unittest.TestCase):
    def setUp(self) -> None:
        # Refresh harness only: upstream pass 92 print has a stray `end` in the Luau if-expression.
        self.raw = JUICE.read_text(encoding="utf-8").replace('else "unbound" end', 'else "unbound"')
        self.section = self.raw[self.raw.index("local bannerQueue = {}"):self.raw.index("-- Pass 169: GemCore parts carry")]

    def test_banner_queue_starts_one_banner_at_a_time(self) -> None:
        for phrase in (
            "local bannerQueue = {}",
            "local bannerBusy = false",
            "local function showBannerNow(text: string)",
            "bannerBusy = true",
            "banner.Visible = false",
            "bannerBusy = false",
            "local nextText = table.remove(bannerQueue, 1)",
            "showBannerNow(nextText)",
            "if bannerBusy then",
            "table.insert(bannerQueue, text)",
        ):
            self.assertIn(phrase, self.section, phrase)
        start = self.section.index("local function showBannerNow(text: string)")
        body = self.section[start:]
        self.assertLess(body.index("banner.Visible = false"), body.index("bannerBusy = false"))
        self.assertLess(body.index("bannerBusy = false"), body.index("showBannerNow(nextText)"))
        self.assertLess(body.index("if bannerBusy then"), body.index("showBannerNow(text)"))

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__JUICE_SOURCE__", self.raw.rstrip().removesuffix('return "PickaxeJuiceClient ready"')) + "\nprint = rawPrint\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "banner.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_two_rare_drops_in_a_row_show_both_for_a_full_window(self) -> None:
        self.run_spec(SPEC_TWO, "PASS4 R18 TWO DROPS OK")

    def test_second_drop_during_first_fade_waits_its_turn(self) -> None:
        self.run_spec(SPEC_FADE, "PASS4 R18 LATE DROP OK")


if __name__ == "__main__":
    unittest.main()
