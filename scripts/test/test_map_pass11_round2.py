"""Pass 11 round 2: ZoneLight.start marks itself started only after its setup succeeds."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round9 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
ZONE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ZoneLight.luau"

SHIM = r"""
local MEASURE_FAIL = true
local HEARTBEATS = 0
local CONNECTED_EVENTS = 0
local AREAS = {
  { name = "LightZone_Mine", box = { minX = 0, minY = 0, minZ = 0, maxX = 10, maxY = 10, maxZ = 10 } },
}
local CaveLight = {
  table = function() return "areas" end,
  measure = function()
    if MEASURE_FAIL then error("measure failed") end
    return AREAS
  end,
  pick = function() return nil end,
}
Vector3 = { new = function(x, y, z) return { X = x, Y = y, Z = z } end }
local workspaceAttrs = {}
workspace = {
  GetAttribute = function(_, k) return workspaceAttrs[k] end,
  SetAttribute = function(_, k, v) workspaceAttrs[k] = v end,
}
local RunService = { Heartbeat = { Connect = function()
  HEARTBEATS += 1
  return { Disconnect = function() end }
end } }
local Players = { GetPlayers = function() return {} end }
local ReplicatedStorage = {
  WaitForChild = function(_, name)
    return { WaitForChild = function() return CaveLight end }
  end,
  FindFirstChild = function() return nil end,
}
game = { GetService = function(_, name)
  if name == "Players" then return Players end
  if name == "RunService" then return RunService end
  if name == "ReplicatedStorage" then return ReplicatedStorage end
  return {}
end }
Instance = { new = function(cls)
  return { Name = cls, IsA = function(_, want) return want == "RemoteEvent" end, OnServerEvent = { Connect = function()
    CONNECTED_EVENTS += 1
    return { Disconnect = function() end }
  end } }
end }
require = function() return CaveLight end
local function want(ok, msg)
  if not ok then error(msg, 2) end
end
"""

SPEC_FAIL = r"""
local ok = pcall(ZoneLight.start, nil)
want(ok == false, "first start throws when CaveLight.measure throws")
want(workspaceAttrs["HG_ZoneLight"] ~= true, "a failed start leaves HG_ZoneLight unset, got " .. tostring(workspaceAttrs["HG_ZoneLight"]))
want(HEARTBEATS == 0, "a failed start connects no heartbeat")
want(CONNECTED_EVENTS == 0, "a failed start binds no cave sync")
print("PASS10 R2 FAIL OK")
"""

SPEC_RETRY = r"""
MEASURE_FAIL = true
pcall(ZoneLight.start, nil)
MEASURE_FAIL = false
ZoneLight.start(nil)
want(workspaceAttrs["HG_ZoneLight"] == true, "a successful start sets HG_ZoneLight")
want(HEARTBEATS == 1, "a successful start connects one heartbeat, got " .. tostring(HEARTBEATS))
want(workspaceAttrs["HG_LightZone_Mine_Min"] ~= nil, "a successful start publishes the boxes")
ZoneLight.start(nil)
want(HEARTBEATS == 1, "a second start is guarded and connects no second heartbeat, got " .. tostring(HEARTBEATS))
want(CONNECTED_EVENTS == 1, "a second start binds no second cave sync, got " .. tostring(CONNECTED_EVENTS))
print("PASS10 R2 RETRY OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = ZONE.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function ZoneLight.start(DayCycle)"):]
        self.start = self.start[:self.start.index("function ZoneLight.report()")]

    def test_start_guard_is_set_only_after_measure_and_wiring(self) -> None:
        self.assertLess(self.start.index('if workspace:GetAttribute("HG_ZoneLight") then'),
                        self.start.index("areas = CaveLight.measure()"))
        marker = 'workspace:SetAttribute("HG_ZoneLight", true)'
        self.assertIn(marker, self.start)
        self.assertGreater(self.start.index(marker), self.start.index("areas = CaveLight.measure()"))
        self.assertGreater(self.start.index(marker), self.start.index("RunService.Heartbeat:Connect("))
        self.assertEqual(1, self.start.count(marker))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        raw = self.raw.rstrip()
        raw = raw[:raw.rindex("return ZoneLight")]
        source = SHIM + raw + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "zone102.spec.luau"
            path.write_text(source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_failed_start_leaves_the_guard_unset(self) -> None:
        self.run_headless(SPEC_FAIL, "PASS10 R2 FAIL OK")

    def test_retry_after_failure_wires_once_and_guards_a_second_start(self) -> None:
        self.run_headless(SPEC_RETRY, "PASS10 R2 RETRY OK")


if __name__ == "__main__":
    unittest.main()
