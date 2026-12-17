"""Pass 11 round 4: UndergroundLight keeps its cave area while the area list is on backoff."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round9 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
CAVE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UndergroundLight.luau"

SHIM = r"""
local CLOCK = 100
os = { clock = function() return CLOCK end }
local function v3(x, y, z) return { X = x, Y = y, Z = z } end
Vector3 = { new = v3 }
local MEASURE_FAIL = false
local PICK_SURFACE = false
local WATCHERS = {}
local workspaceAttrs = {}
local Require = nil
local CaveLight = {
  NAMES = { "LightZone_Mine", "LightZone_Vault", "LightZone_DeepHall" },
  FADE = 0.4,
  PRESETS = {},
  measure = function()
    if MEASURE_FAIL then error("measure failed") end
    local function bx(minX, minY, minZ, maxX, maxY, maxZ)
      return { minX = minX, minY = minY, minZ = minZ, maxX = maxX, maxY = maxY, maxZ = maxZ }
    end
    return {
      { name = "LightZone_Mine", box = bx(0, 0, 0, 100, 100, 100) },
      { name = "LightZone_Vault", box = bx(0, 0, 0, 20, 20, 20) },
      { name = "LightZone_DeepHall", box = bx(0, 0, 0, 200, 200, 200) },
    }
  end,
  pick = function(_, areas)
    if areas == nil then return nil end
    if PICK_SURFACE then return nil end
    return "LightZone_Mine"
  end,
  preset = function()
    return {
      clock = 14.0, brightness = 0.45, ambient = { 34, 34, 42 }, outdoor = { 30, 30, 38 },
      fog = { 58, 60, 70 }, fogStart = 0, fogEnd = 260, exposure = 0.08,
      atmosDensity = 0.20, atmosHaze = 0.55, atmosColour = { 120, 132, 166 },
    }
  end,
  colour = function(c) return { R = c[1] / 255, G = c[2] / 255, B = c[3] / 255 } end,
}
require = function() return CaveLight end
local function colour(r, g, b) return { R = r / 255, G = g / 255, B = b / 255 } end
Color3 = { fromRGB = function(r, g, b) return colour(r, g, b) end }
local Lighting = {
  Brightness = 2.6, Ambient = colour(92, 88, 86), OutdoorAmbient = colour(206, 192, 172),
  FogColor = colour(190, 178, 164), FogStart = 0, FogEnd = 1200, ExposureCompensation = 0.22,
  ClockTime = 12, FindFirstChild = function() return nil end,
  FindFirstChildOfClass = function() return { Density = 0.2, Haze = 1.0, Color = colour(0, 0, 0) } end,
}
local HEARTBEAT = nil
local RunService = { Heartbeat = { Connect = function(_, cb)
  HEARTBEAT = cb
  return { Disconnect = function() end }
end } }
local TweenService = { Create = function(_, target, info, goal)
  return {
    Completed = { Connect = function(_, fn)
      return { Disconnect = function() end }
    end },
    Play = function() end,
    Cancel = function() end,
  }
end }
TweenInfo = { new = function() return {} end }
Enum = { EasingStyle = { Quad = "Quad" }, EasingDirection = { Out = "Out" } }
local root = { Position = v3(5, 5, 5), IsDescendantOf = function() return true end }
local PLAYER = {
  Character = { HumanoidRootPart = root, FindFirstChild = function(_, name)
    if name == "HumanoidRootPart" then return root end
    return nil
  end },
  GetAttribute = function() return nil end,
  SetAttribute = function() end,
}
local Players = { LocalPlayer = PLAYER }
local Shared = { WaitForChild = function() return CaveLight end }
local ReplicatedStorage = {
  FindFirstChild = function() return nil end,
  WaitForChild = function(_, name)
    if name == "Shared" then return Shared end
    return nil
  end,
}
workspace = {
  GetAttribute = function(_, k) return workspaceAttrs[k] end,
  SetAttribute = function(_, k, v) workspaceAttrs[k] = v end,
  GetAttributeChangedSignal = function(_, name)
    return { Connect = function(_, cb) WATCHERS[name] = cb end }
  end,
}
game = { GetService = function(_, name)
  if name == "Players" then return Players end
  if name == "RunService" then return RunService end
  if name == "TweenService" then return TweenService end
  if name == "Lighting" then return Lighting end
  if name == "ReplicatedStorage" then return ReplicatedStorage end
  return {}
end }
Instance = { new = function(cls)
  return { Name = cls, Enabled = false, Brightness = 0, Contrast = 0, Saturation = 0 }
end }
local function want(ok, msg)
  if not ok then error(msg, 2) end
end
"""

SPEC_BACKOFF = r"""
HEARTBEAT(0.25)
want(workspaceAttrs["HG_CaveArea"] == "LightZone_Mine", "enters the mine, got " .. tostring(workspaceAttrs["HG_CaveArea"]))
want(workspaceAttrs["HG_Zone"] == "cavern", "zone is cavern")
MEASURE_FAIL = true
for _, cb in pairs(WATCHERS) do cb() end
HEARTBEAT(0.25)
want(workspaceAttrs["HG_CaveArea"] == "LightZone_Mine", "area stays while the area list is on backoff, got " .. tostring(workspaceAttrs["HG_CaveArea"]))
want(workspaceAttrs["HG_Zone"] == "cavern", "zone stays cavern while the area list is on backoff, got " .. tostring(workspaceAttrs["HG_Zone"]))
print("PASS10 R4 BACKOFF OK")
"""

SPEC_LEAVE = r"""
HEARTBEAT(0.25)
MEASURE_FAIL = true
for _, cb in pairs(WATCHERS) do cb() end
HEARTBEAT(0.25)
want(workspaceAttrs["HG_CaveArea"] == "LightZone_Mine", "area stays during backoff")
MEASURE_FAIL = false
PICK_SURFACE = true
CLOCK += 11
HEARTBEAT(0.25)
want(workspaceAttrs["HG_CaveArea"] == nil, "the player still leaves once the area list works again, got " .. tostring(workspaceAttrs["HG_CaveArea"]))
want(workspaceAttrs["HG_Zone"] == "surface", "zone returns to surface, got " .. tostring(workspaceAttrs["HG_Zone"]))
print("PASS10 R4 LEAVE OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CAVE.read_text(encoding="utf-8")
        self.heart = self.raw[self.raw.index("RunService.Heartbeat:Connect(function(dt)"):]
        self.heart = self.heart[:self.heart.index('workspace:SetAttribute("HG_Zone", "surface")')]

    def test_heartbeat_skips_when_fresh_areas_has_no_list(self) -> None:
        self.assertIn("local areasNow = freshAreas()", self.heart)
        self.assertIn("if not areasNow then", self.heart)
        self.assertIn("local here = CaveLight.pick(position, areasNow)", self.heart)
        self.assertNotIn("CaveLight.pick(position, freshAreas())", self.heart)
        self.assertLess(self.heart.index("if not areasNow then"), self.heart.index("local here = CaveLight.pick(position, areasNow)"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        raw = self.raw.rstrip()
        self.assertNotIn("return ", raw.rsplit("\n", 1)[-1])
        source = SHIM + raw + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cave104.spec.luau"
            path.write_text(source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_backoff_keeps_the_cave_area_and_zone(self) -> None:
        self.run_headless(SPEC_BACKOFF, "PASS10 R4 BACKOFF OK")

    def test_leaving_still_works_after_the_backoff(self) -> None:
        self.run_headless(SPEC_LEAVE, "PASS10 R4 LEAVE OK")


if __name__ == "__main__":
    unittest.main()
