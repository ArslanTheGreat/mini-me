"""Pass 11 round 3: AreaLight.start resets its light counter on every start."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round9 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
AREA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "AreaLight.luau"

SHIM = r"""
local OUT = {}
Color3 = { fromRGB = function(r, g, b) return { R = r / 255, G = g / 255, B = b / 255 } end }
Enum = { Material = { SmoothPlastic = "SmoothPlastic" }, NormalId = { Bottom = "Bottom" }, RaycastFilterType = { Exclude = "Exclude" } }
local realPrint = print
print = function(...)
  local parts = {}
  for i = 1, select("#", ...) do parts[#parts + 1] = tostring(select(i, ...)) end
  OUT[#OUT + 1] = table.concat(parts, " ")
  realPrint(...)
end
local function v3(x, y, z)
  local v = { X = x, Y = y, Z = z }
  return setmetatable(v, {
    __add = function(a, b) return v3(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end,
    __sub = function(a, b) return v3(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end,
    __div = function(a, b) return v3(a.X / b, a.Y / b, a.Z / b) end,
  })
end
Vector3 = { new = v3 }
CFrame = { new = function(a, b) return { Position = a } end }
RaycastParams = { new = function() return {} end }
local LAST_FOLDER = nil
local function newProxy(cls)
  local data = { _class = cls, _children = {}, Enabled = true, CastShadow = true, Transparency = 0 }
  local proxy = setmetatable({}, {
    __index = function(t, k)
      local d = rawget(t, "_data")
      if k == "Position" then
        if d.CFrame then return d.CFrame.Position end
        return d.Position
      end
      if k == "FindFirstChildWhichIsA" then
        return function(self, want)
          for _, c in ipairs(rawget(self, "_data")._children) do
            if rawget(c, "_data")._class == want then return c end
          end
          return nil
        end
      end
      if k == "GetChildren" then
        return function(self) return rawget(self, "_data")._children end
      end
      return d[k]
    end,
    __newindex = function(t, k, v)
      local d = rawget(t, "_data")
      d[k] = v
      if k == "Parent" and type(v) == "table" then
        local vd = rawget(v, "_data")
        if vd and vd._children then table.insert(vd._children, t) end
      end
    end,
  })
  rawset(proxy, "_data", data)
  return proxy
end
Instance = { new = function(cls)
  local p = newProxy(cls)
  if cls == "Folder" then LAST_FOLDER = p end
  return p
end }
local Lighting = { FindFirstChildOfClass = function() return nil end }
local workspaceAttrs = {}
workspace = {
  GetAttribute = function(_, k) return nil end,
  SetAttribute = function() end,
  FindFirstChild = function() return nil end,
  GetDescendants = function() return {} end,
  Raycast = function() return nil end,
}
game = { GetService = function(_, name)
  if name == "Lighting" then return Lighting end
  return {}
end }
local function want(ok, msg)
  if not ok then error(msg, 2) end
end
"""

SPEC_COUNTER = r"""
local function totalLine()
  local found = nil
  for _, line in ipairs(OUT) do
    if string.find(line, "total lights:", 1, true) then found = line end
  end
  return found
end
Light.start()
local first = totalLine()
want(first ~= nil, "first start prints a total")
want(string.find(first, "total lights: 24,", 1, true) ~= nil, "first start reports 24 rig lights, got " .. tostring(first))
local firstParts = #LAST_FOLDER:GetChildren()
local firstFolder = LAST_FOLDER
OUT = {}
Light.start()
local second = totalLine()
want(second == nil, "second start returns before rebuilding or printing a new total, got " .. tostring(second))
want(LAST_FOLDER == firstFolder, "second start keeps the first HG_AreaLight folder")
want(#LAST_FOLDER:GetChildren() == firstParts, "second start keeps the same number of folder children, got " .. tostring(#LAST_FOLDER:GetChildren()) .. " vs " .. tostring(firstParts))
print("PASS10 R3 COUNTER OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = AREA.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Light.start()"):]
        self.start = self.start[:self.start.index("function Light.check()")]

    def test_start_resets_the_light_counter_before_building(self) -> None:
        self.assertIn("lights = 0", self.start)
        self.assertLess(self.start.index("lights = 0"), self.start.index("folder = Instance.new(\"Folder\")"))
        self.assertLess(self.start.index("lights = 0"), self.start.index('spot("Street sky fill"'))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        raw = self.raw.rstrip()
        raw = raw[:raw.rindex("return Light")]
        source = SHIM + raw + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "area103.spec.luau"
            path.write_text(source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_second_start_reports_the_same_total_and_same_folder_size(self) -> None:
        self.run_headless(SPEC_COUNTER, "PASS10 R3 COUNTER OK")

    def test_reset_happens_before_the_rig_check_and_only_spot_and_point_count(self) -> None:
        self.assertIn('local old = workspace:FindFirstChild("HG_AreaLight")', self.start)
        self.assertIn("old:Destroy()", self.start)
        self.assertIn("lights = 0", self.start)
        self.assertLess(self.start.index("lights = 0"), self.start.index("Light.check()"))
        self.assertEqual(2, self.raw.count("lights += 1"))
        self.assertNotIn("lights += 1", self.start)


if __name__ == "__main__":
    unittest.main()
