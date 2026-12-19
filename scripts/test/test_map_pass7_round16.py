"""Pass 7 round 16: ToolUse timers are tokened so an older use cannot turn the tool off early."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
TOOLUSE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolUse.luau"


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
local DELAYED = {}
local CLOCK = 0
local os = { clock = function() return CLOCK end }
local LAST_REMOTE = nil
local function newInstance(class, name)
  local o = { _class = class, Name = name or "", _children = {}, _attrs = {} }
  function o:FindFirstChild(n)
    for _, c in ipairs(rawget(self, "_children") or {}) do if c.Name == n then return c end end
    return nil
  end
  if class == "RemoteEvent" then
    o.OnServerEvent = signal()
    LAST_REMOTE = o
  end
  setmetatable(o, {
    __newindex = function(t, k, v)
      if k == "Parent" then
        rawset(t, "_parent", v)
        if v and v._children then table.insert(v._children, t) end
      else rawset(t, k, v) end
    end,
    __index = function(t, k)
      if k == "Parent" then return rawget(t, "_parent") end
      for _, c in ipairs(rawget(t, "_children") or {}) do if c.Name == k then return c end end
      return nil
    end,
  })
  return o
end
Instance = { new = function(class, name) return newInstance(class, name) end }
local Tools = { IDS = { "sack", "lantern", "spyglass", "shield", "bandage", "pickaxe" } }
local Shared = { WaitForChild = function(_, name) if name == "Tools" then return Tools end error("no shared " .. tostring(name)) end }
local RS = newInstance("ReplicatedStorage", "ReplicatedStorage")
RS.WaitForChild = function(_, name) if name == "Shared" then return Shared end error("no replicated " .. tostring(name)) end
local EQUIPPED = {}
local ToolOwn = {
  equipped = function(player, id)
    return EQUIPPED[player] and EQUIPPED[player][id] or nil
  end,
}
local PlayersMock = { PlayerRemoving = signal() }
local Players = PlayersMock
game = {
  GetService = function(_, name)
    if name == "Players" then return PlayersMock end
    if name == "ReplicatedStorage" then return RS end
    return {}
  end,
}
script = { Parent = { WaitForChild = function(_, name, timeout)
  if name == "ToolOwn" then return ToolOwn end
  error("no sibling " .. tostring(name))
end } }
require = function(mod) return mod end
warn = function() end
task = {
  delay = function(seconds, fn) table.insert(DELAYED, { seconds = seconds, fn = fn }) end,
  spawn = function(fn) end,
  wait = function() return 0 end,
}
local function newPlayer(name, id)
  local p = { Name = name, UserId = id, _attrs = {}, Parent = {} }
  function p:IsA(c) return c == "Player" end
  function p:GetAttribute(k) return self._attrs[k] end
  function p:SetAttribute(k, v) self._attrs[k] = v end
  return p
end
local function equip(player, ids)
  EQUIPPED[player] = {}
  for _, id in ipairs(ids) do
    EQUIPPED[player][id] = {
      IsA = function(_, class) return class == "Tool" end,
      GetAttribute = function(_, key)
        if key == "ToolId" then return id end
        if key == "Cooldown" then return 0 end
        return nil
      end,
    }
  end
end
local rawTypeof = typeof
typeof = function(v) if type(v) == "table" and (v._class or type(v.IsA) == "function") then return "Instance" end return rawTypeof(v) end
local function want(ok, what) if not ok then error("BAD " .. what) end end
"""

SETUP = r"""
local ToolUse = (function()
__SOURCE__
end)()
"""

SPEC_TOKENS = r"""
local p = newPlayer("Tok", 901)
equip(p, { "lantern" })
ToolUse.start()
local remote = LAST_REMOTE
remote.OnServerEvent:Fire(p, "lantern")
want(p:GetAttribute("LanternOn") == true, "first lantern use lights")
-- Pickaxe pass 7 round 6 (6c12795c): a non-positive Cooldown clamps to 1, so advance past it.
CLOCK = 1
remote.OnServerEvent:Fire(p, "lantern")
want(p:GetAttribute("LanternOn") == true, "second lantern use keeps it lit")
want(#DELAYED == 2, "two timers queued, got " .. tostring(#DELAYED))
DELAYED[1].fn()
want(p:GetAttribute("LanternOn") == true, "old timer must not clear the newer use")
DELAYED[2].fn()
want(p:GetAttribute("LanternOn") == false, "new timer clears after its full duration")
print("PASS7 R16 TOKENS OK")
"""

SPEC_INDEPENDENT = r"""
local p = newPlayer("Ind", 902)
equip(p, { "lantern", "spyglass" })
ToolUse.start()
local remote = LAST_REMOTE
remote.OnServerEvent:Fire(p, "lantern")
remote.OnServerEvent:Fire(p, "spyglass")
want(p:GetAttribute("LanternOn") == true and p:GetAttribute("SpyglassOn") == true, "both tools on")
want(#DELAYED == 2, "one timer per tool, got " .. tostring(#DELAYED))
DELAYED[1].fn()
want(p:GetAttribute("LanternOn") == false, "lantern timer clears lantern")
want(p:GetAttribute("SpyglassOn") == true, "lantern timer leaves spyglass alone")
DELAYED[2].fn()
want(p:GetAttribute("SpyglassOn") == false, "spyglass timer clears spyglass")
print("PASS7 R16 INDEPENDENT OK")
"""


class MapPass7Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = TOOLUSE.read_text(encoding="utf-8")

    def test_setfor_uses_tokens_and_removal_clears_them(self) -> None:
        setfor = self.raw[self.raw.index("local function setFor"):self.raw.index("-- what each tool does")]
        self.assertIn("local useTokens = {}", self.raw)
        self.assertIn("local previous = byName[name]", setfor)
        self.assertIn("local token = previous + 1", setfor)
        self.assertIn("byName[name] = token", setfor)
        self.assertIn("useTokens[player] == byName and byName[name] == token", setfor)
        start = self.raw[self.raw.index("function ToolUse.start()"):]
        self.assertIn("lastUse[player] = nil", start)
        self.assertIn("useTokens[player] = nil", start)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "tooluse716.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_second_lantern_use_holds_for_its_full_duration(self) -> None:
        self.run_headless(SPEC_TOKENS, "PASS7 R16 TOKENS OK")

    def test_timers_for_different_tools_do_not_clear_each_other(self) -> None:
        self.run_headless(SPEC_INDEPENDENT, "PASS7 R16 INDEPENDENT OK")


if __name__ == "__main__":
    unittest.main()
