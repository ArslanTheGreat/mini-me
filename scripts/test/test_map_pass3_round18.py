"""Pass 3 round 18: guide prompts close when the buyer leaves after the first pickaxe purchase."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDANCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local Vector3 = {}
Vector3.__index = Vector3
local function vec(x, y, z)
  return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0 }, Vector3)
end
function Vector3.__add(a, b) return vec(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end
Vector3.new = vec

local function proxy()
  local p = {}
  setmetatable(p, {
    __index = function(t, k) local v = proxy(); rawset(t, k, v); return v end,
    __call = function() return proxy() end,
  })
  return p
end
Color3 = proxy()
Enum = proxy()

local function signal()
  return {
    handlers = {},
    Connect = function(self, fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end,
    Fire = function(self, ...) for _, fn in ipairs(self.handlers) do fn(...) end end,
  }
end

local function newObj(class, name)
  local o = { _class = class, _attrs = {}, _children = {}, Name = name or "" }
  function o:FindFirstChild(n)
    for _, c in ipairs(self._children) do if c.Name == n then return c end end
  end
  function o:IsA(c)
    if c == self._class then return true end
    return c == "BasePart" and (self._class == "Part" or self._class == "MeshPart")
  end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetChildren() return self._children end
  function o:GetPivot() return self.Position or Vector3.new(0, 0, 0) end
  function o:Destroy() end
  return setmetatable(o, {
    __newindex = function(t, k, v)
      if k == "Parent" and v and v._children then table.insert(v._children, t) end
      rawset(t, k, v)
    end,
  })
end

PROMPTS = {}
Instance = {
  new = function(class)
    local o = newObj(class, "")
    if class == "ProximityPrompt" then
      o.Enabled = false
      o.Triggered = signal()
      table.insert(PROMPTS, o)
    end
    return o
  end,
}

workspace = newObj("Workspace", "Workspace")
local holder = newObj("Folder", "VillageCavern")
holder.Parent = workspace
local way = newObj("Folder", "Wayfinding")
way.Parent = holder
local board = newObj("Part", "Quest marker")
board.Position = Vector3.new(4000, 4, 810)
board.Size = Vector3.new(4, 4, 4)
board.Parent = way
local post = newObj("Part", "Quest post")
post.Position = Vector3.new(4000, 6, 806)
post.Size = Vector3.new(1, 8, 1)
post.Parent = way
local folk = newObj("Folder", "TownFolk")
folk.Parent = workspace

local function newPlayer(id, name)
  local attrs = {}
  local p = { Name = name, UserId = id, _attrs = attrs }
  function p:GetAttribute(key) return attrs[key] end
  function p:SetAttribute(key, value) attrs[key] = value end
  return p
end

local PlayersMock = {
  list = {},
  PlayerAdded = signal(),
  PlayerRemoving = signal(),
  GetPlayers = function(self) return self.list end,
}
game = { GetService = function(_, name)
  if name == "Players" then return PlayersMock end
  return {}
end }

PROFILES = {}
local saveMock = {
  profile = function(player) return PROFILES[player.UserId] end,
  save = function(player) end,
}
local deepMock = {
  addDust = function(player, amount)
    local n = (player._attrs.DW_Shards or 0) + amount
    player._attrs.DW_Shards = n
    return n
  end,
}
local walletMock = { add = function() end }
script = { Parent = { WaitForChild = function(_, name, timeout)
  if name == "Save" then return saveMock end
  if name == "DeepWell" then return deepMock end
  if name == "Wallet" then return walletMock end
  error("no sibling " .. tostring(name))
end } }
function require(mod) return mod end

local waits = 0
task = {
  spawn = function(fn) pcall(fn) end,
  wait = function(_seconds)
    waits += 1
    if waits >= 42 then error("stop") end
  end,
  delay = function(_seconds, _fn) end,
}

local function guideProfile(step, accepted)
  return {
    version = 1, step = step, accepted = accepted,
    awarded = { [1] = true, [2] = true, [3] = true, [4] = true },
    breaks = 3, stepBreaks = 0, taken = 1, cut = 1, bought = step >= 5,
    dark = 0, earned = 3, pulls = 0, kills = 0, lastDust = 0,
    daily = {}, sweepTier = "",
  }
end

local function profileFor(pick, step, accepted)
  return {
    pick = pick,
    wallet = { shards = 42, glimmer = 0, lumen = 0 },
    cores = {},
    cards = { met = { mica = true } },
    guide = guideProfile(step, accepted),
  }
end

local function addPlayer(id, name, profile)
  local p = newPlayer(id, name)
  PROFILES[id] = profile
  p._attrs.BETA_Pick = profile.pick
  table.insert(PlayersMock.list, p)
  return p
end

local function removePlayer(p)
  for i, q in ipairs(PlayersMock.list) do
    if q == p then table.remove(PlayersMock.list, i); break end
  end
end

local function promptsOpen()
  local any = false
  for _, prompt in ipairs(PROMPTS) do
    if prompt.Enabled then any = true end
  end
  return any
end

local function allClosed()
  for _, prompt in ipairs(PROMPTS) do
    if prompt.Enabled then return false end
  end
  return true
end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SPEC_BUY = r"""
local buyer = addPlayer(1, "Buyer", profileFor(2, 4, false))
Guidance.start()
want(#PROMPTS >= 1, "quest giver prompts are built")
want(buyer:GetAttribute("Q_Step") == 5, "buy advances to step 5, got " .. tostring(buyer:GetAttribute("Q_Step")))
want(buyer:GetAttribute("Q_State") == "offer", "five seams is offered after the purchase")
want(buyer:GetAttribute("Q_Target") ~= nil, "five seams has a seam target")
want(promptsOpen(), "the quest prompt opens after the first pickaxe purchase")
print("GUIDE PROMPTS AFTER BUY OK step=5 offer=true open=true")
"""

SPEC_LEAVE = r"""
local buyer = addPlayer(1, "Buyer", profileFor(2, 4, false))
local other = addPlayer(2, "Other", profileFor(2, 5, true))
Guidance.start()
want(promptsOpen(), "buyer's offer opens the prompt before leave")
removePlayer(buyer)
PlayersMock.PlayerRemoving:Fire(buyer)
want(allClosed(), "the prompt closes when the only offered player leaves after buying")
print("GUIDE PROMPTS LEAVE CLOSE OK")
"""

SPEC_REOPEN = r"""
local buyer = addPlayer(1, "Buyer", profileFor(2, 4, false))
local other = addPlayer(2, "Other", profileFor(2, 5, true))
Guidance.start()
removePlayer(buyer)
PlayersMock.PlayerRemoving:Fire(buyer)
want(allClosed(), "prompt closed after the buyer left")
local joiner = addPlayer(3, "Joiner", profileFor(2, 5, false))
PlayersMock.PlayerAdded:Fire(joiner)
want(promptsOpen(), "a new offered player reopens the prompt")
want(#PROMPTS >= 1, "prompt exists for the joiner")
PROMPTS[1].Triggered:Fire(joiner)
want(allClosed(), "accepting the last offer closes the prompt again")
print("GUIDE PROMPTS REOPEN AND CLOSE OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass3Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GUIDANCE.read_text(encoding="utf-8")
        self.code = "\n".join(line.split("--", 1)[0] for line in self.raw.splitlines())

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        guidance = self.raw
        if guidance.rstrip().endswith("return Guidance"):
            guidance = guidance.rsplit("return Guidance", 1)[0]
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "guide.spec.luau"
            path.write_text(SHIM + "\n" + guidance + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_can_accept_does_not_recreate_a_leaving_player(self) -> None:
        can_accept = self.code[self.code.index("local function canAccept"):self.code.index("local function setPrompts")]
        self.assertIn("local s = state[player]", can_accept)
        self.assertIn("if not s then", can_accept)
        self.assertIn("return false", can_accept)
        self.assertNotIn("record(player)", can_accept)
        start = self.raw[self.raw.index("function Guidance.start()"):]
        self.assertIn("Players.PlayerRemoving:Connect(function(player)", start)
        self.assertIn("state[player] = nil", start)
        self.assertIn("setPrompts()", start)

    def test_prompt_opens_after_first_pickaxe_purchase(self) -> None:
        self.run_headless(SPEC_BUY, "GUIDE PROMPTS AFTER BUY OK step=5 offer=true open=true")

    def test_prompt_closes_on_leave_and_reopens_for_the_next_offer(self) -> None:
        self.run_headless(SPEC_LEAVE, "GUIDE PROMPTS LEAVE CLOSE OK")
        self.run_headless(SPEC_REOPEN, "GUIDE PROMPTS REOPEN AND CLOSE OK")


if __name__ == "__main__":
    unittest.main()
