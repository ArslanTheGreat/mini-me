"""Pass 7 round 8: MiningService creates and wires a prompt on a seam with no ProximityPrompt child."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass6_round2 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
SERVICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MiningService.luau"

INSTANCE = r"""
local function newStubInstance(class, name)
  local o = { _class = class, Name = name or "", _attrs = {}, _children = {}, handlers = {}, Parent = nil }
  function o:IsA(c) return self._class == c end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:Destroy() self.Parent = nil end
  if class == "ProximityPrompt" then
    o.Triggered = {
      Connect = function(_, fn) table.insert(o.handlers, fn); return { Disconnect = function() end } end,
      Fire = function(_, ...) for _, fn in ipairs(table.clone(o.handlers)) do fn(...) end end,
    }
  end
  setmetatable(o, {
    __newindex = function(t, k, v)
      if k == "Parent" then
        local old = rawget(t, "_parent")
        if old and old._children then
          for i, c in ipairs(old._children) do if c == t then table.remove(old._children, i); break end end
        end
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
Instance = { new = function(class, name) return newStubInstance(class, name) end }
"""

SHIM = base.SHIM.replace(
    "local function want(ok, what)",
    INSTANCE + "\nlocal function want(ok, what)",
).replace(
    """  function m:FindFirstChildWhichIsA(c)
    for _, ch in ipairs(self._children) do
      if ch.IsA and ch:IsA(c) then return ch end
    end
    return nil
  end""",
    """  function m:FindFirstChildWhichIsA(c, recursive)
    for _, ch in ipairs(self._children) do
      if ch.IsA and ch:IsA(c) then return ch end
    end
    if recursive then
      for _, ch in ipairs(self._children) do
        for _, d in ipairs(ch._children or {}) do
          if d.IsA and d:IsA(c) then return d end
        end
      end
    end
    return nil
  end""",
).replace(
    """local function addPart(m, name)
  local p = { Name = name, Transparency = 0, CanCollide = false, Color = "pale", Parent = m }
  function p:IsA(c) return c == "BasePart" end
  table.insert(m._children, p)
  return p
end""",
    """local function addPart(m, name)
  local p = { Name = name, Transparency = 0, CanCollide = false, Color = "pale", _children = {}, _parent = nil }
  function p:IsA(c) return c == "BasePart" end
  setmetatable(p, {
    __newindex = function(t, k, v)
      if k == "Parent" then
        rawset(t, "_parent", v)
        if type(v) == "table" and v._children then table.insert(v._children, t) end
      else rawset(t, k, v) end
    end,
    __index = function(t, k) if k == "Parent" then return rawget(t, "_parent") end return nil end,
  })
  p.Parent = m
  return p
end""",
)

SPEC_PROMPTLESS = r"""
local seam = newModel("PromptlessSeam", { SeamTier = 1, Hits = 99, Regrow = 5, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
local face = addPart(seam, "Cut face")
SEAMS.list = { seam }
HOLDER = nil
want(seam:FindFirstChildWhichIsA("ProximityPrompt", true) == nil, "seam starts with no prompt")
MiningService.start()
local prompt = seam:FindFirstChildWhichIsA("ProximityPrompt", true)
want(prompt ~= nil, "prompt is created on the promptless seam")
want(prompt.Name == "MinePrompt", "created prompt is named MinePrompt, got " .. tostring(prompt.Name))
want(prompt.Parent == face, "prompt sits on the first BasePart of the seam")
want(prompt.ActionText == "Mine", "created prompt has Mine action text")
want(prompt:GetAttribute("HG_MinePrompt") == true, "created prompt is marked wired")
want(#prompt.handlers == 1, "created prompt has one Triggered handler, got " .. tostring(#prompt.handlers))
local p = newPlayer("Miner", 811)
prompt.Triggered:Fire(p)
want(seam:GetAttribute("MineStr") == 1, "firing the created prompt counts one hit, got " .. tostring(seam:GetAttribute("MineStr")))
want(seam:GetAttribute("StageName") == "CRACKED", "created prompt advances the seam stage")
print("PASS7 R8 PROMPTLESS OK")
"""

SPEC_TWO = r"""
local a = newModel("SeamA", { SeamTier = 1, Hits = 99, Regrow = 5, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
addPart(a, "Cut face")
local b = newModel("SeamB", { SeamTier = 1, Hits = 99, Regrow = 5, MineStr = 0, Stage = 0, StageName = "INTACT", Spent = false })
addPart(b, "Cut face")
SEAMS.list = { a, b }
MiningService.start()
MiningService.start()
local pa = a:FindFirstChildWhichIsA("ProximityPrompt", true)
local pb = b:FindFirstChildWhichIsA("ProximityPrompt", true)
want(pa ~= nil and pb ~= nil, "both promptless seams get a prompt")
want(#pa.handlers == 1, "first prompt wired once, got " .. tostring(#pa.handlers))
want(#pb.handlers == 1, "second prompt wired once, got " .. tostring(#pb.handlers))
want(pa ~= pb, "each seam gets its own prompt")
print("PASS7 R8 TWO OK")
"""


class MapPass7Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.source = SERVICE.read_text(encoding="utf-8")

    def test_start_creates_and_wires_a_missing_prompt(self) -> None:
        start = self.source[self.source.index("function MiningService.start()"):self.source.index("-- Pass 5 round 6: every seam in the place can break and regrow")]
        self.assertIn("if not prompt then", start)
        self.assertIn("prompt = Instance.new('ProximityPrompt')", start)
        self.assertIn("prompt.Name = 'MinePrompt'", start)
        self.assertIn("local host = model:FindFirstChildWhichIsA('BasePart', true) or model", start)
        self.assertIn("prompt.Parent = host", start)
        self.assertLess(start.index("if not prompt then"), start.index("if prompt and not prompt:GetAttribute('HG_MinePrompt') then"))

    def run_spec(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__SOURCE__", self.source.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "mining78.spec.luau"
            path.write_text(SHIM + "\n" + source + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_promptless_seam_gets_a_prompt_that_mines(self) -> None:
        self.run_spec(SPEC_PROMPTLESS, "PASS7 R8 PROMPTLESS OK")

    def test_two_promptless_seams_each_get_one_prompt_once(self) -> None:
        self.run_spec(SPEC_TWO, "PASS7 R8 TWO OK")


if __name__ == "__main__":
    unittest.main()
