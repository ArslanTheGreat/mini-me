"""Pass 11 round 1: DayCycle.apply detects drift in every field it writes."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round9 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
DAY = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"

SHIM = r"""
local function colour(r, g, b)
  return { R = r / 255, G = g / 255, B = b / 255 }
end
Color3 = { fromRGB = function(r, g, b) return colour(r, g, b) end }
local Lighting = {
  Brightness = 0, ClockTime = 0, Ambient = colour(0, 0, 0), OutdoorAmbient = colour(0, 0, 0),
  ColorShift_Top = colour(0, 0, 0), ColorShift_Bottom = colour(0, 0, 0), ExposureCompensation = 0,
  FogColor = colour(0, 0, 0), FogEnd = 0, EnvironmentDiffuseScale = 0, EnvironmentSpecularScale = 0,
  GlobalShadows = false, ShadowSoftness = 0, GeographicLatitude = 0,
}
local Atmos = { Color = colour(0, 0, 0), Decay = colour(0, 0, 0), Density = 0, Haze = 0 }
local Sky = {}
function Lighting:FindFirstChildOfClass(cls)
  if cls == "Atmosphere" then return Atmos end
  if cls == "Sky" then return Sky end
  return nil
end
Instance = { new = function(cls)
  if cls == "Atmosphere" then return Atmos end
  if cls == "Sky" then return Sky end
  return {}
end }
local workspaceAttrs = {}
workspace = {
  GetAttribute = function(_, k) return workspaceAttrs[k] end,
  SetAttribute = function(_, k, v) workspaceAttrs[k] = v end,
}
local RunService = { Heartbeat = { Connect = function() return { Disconnect = function() end } end } }
game = { GetService = function(_, name)
  if name == "Lighting" then return Lighting end
  if name == "RunService" then return RunService end
  return {}
end }
local function want(ok, msg)
  if not ok then error(msg, 2) end
end
"""

SPEC_FOG = r"""
want(DayCycle.apply(12, true) == true, "first apply writes")
want(Lighting.FogEnd == 1200, "FogEnd starts at the written 1200")
want(DayCycle.apply(12, false) == false, "an unchanged frame writes nothing")
Lighting.FogEnd = 50
want(DayCycle.apply(12, false) == true, "FogEnd drift forces an apply")
want(Lighting.FogEnd == 1200, "FogEnd is restored to 1200, got " .. tostring(Lighting.FogEnd))
print("PASS10 R1 FOG OK")
"""

SPEC_ENV = r"""
want(DayCycle.apply(12, true) == true, "first apply writes")
Lighting.EnvironmentDiffuseScale = 0.9
want(DayCycle.apply(12, false) == true, "EnvironmentDiffuseScale drift forces an apply")
want(math.abs(Lighting.EnvironmentDiffuseScale - 0.20) < 0.001, "EnvironmentDiffuseScale restored to 0.20")
Lighting.EnvironmentSpecularScale = 0.9
want(DayCycle.apply(12, false) == true, "EnvironmentSpecularScale drift forces an apply")
want(math.abs(Lighting.EnvironmentSpecularScale - 0.14) < 0.001, "EnvironmentSpecularScale restored to 0.14")
Lighting.GlobalShadows = false
want(DayCycle.apply(12, false) == true, "GlobalShadows drift forces an apply")
want(Lighting.GlobalShadows == true, "GlobalShadows restored to true")
Lighting.ShadowSoftness = 0.9
want(DayCycle.apply(12, false) == true, "ShadowSoftness drift forces an apply")
want(math.abs(Lighting.ShadowSoftness - 0.3) < 0.001, "ShadowSoftness restored to 0.3")
Lighting.GeographicLatitude = 70
want(DayCycle.apply(12, false) == true, "GeographicLatitude drift forces an apply")
want(math.abs(Lighting.GeographicLatitude - 52) < 0.001, "GeographicLatitude restored to 52")
print("PASS10 R1 ENV OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DAY.read_text(encoding="utf-8")
        self.apply = self.raw[self.raw.index("function DayCycle.apply(hour, force)"):]
        self.apply = self.apply[:self.apply.index("function DayCycle.hour()")]

    def test_drift_checks_fog_end_environment_and_ground_fields(self) -> None:
        for phrase in (
            "math.abs(Lighting.FogEnd - 1200) > 0.5",
            "math.abs(Lighting.EnvironmentDiffuseScale - 0.20) > 0.01",
            "math.abs(Lighting.EnvironmentSpecularScale - 0.14) > 0.01",
            "Lighting.GlobalShadows ~= true",
            "math.abs(Lighting.ShadowSoftness - 0.3) > 0.01",
            "math.abs(Lighting.GeographicLatitude - 52) > 0.1",
        ):
            self.assertIn(phrase, self.apply, phrase)
        self.assertLess(self.apply.index("math.abs(Lighting.FogEnd - 1200) > 0.5"),
                        self.apply.index("if not force and sig == lastSignature and not drift then"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        raw = self.raw.rstrip()
        raw = raw[:raw.rindex("return DayCycle")]
        source = SHIM + raw + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "day101.spec.luau"
            path.write_text(source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_fog_end_drift_is_restored(self) -> None:
        self.run_headless(SPEC_FOG, "PASS10 R1 FOG OK")

    def test_environment_and_ground_drift_is_restored(self) -> None:
        self.run_headless(SPEC_ENV, "PASS10 R1 ENV OK")


if __name__ == "__main__":
    unittest.main()
