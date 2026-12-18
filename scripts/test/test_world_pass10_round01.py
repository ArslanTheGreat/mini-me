"""World pass 10 round 1: DayCycle.apply keeps the light audit pass 2 dim spawn fill and low sun arc.

Fresh fault: apply() wrote EnvironmentDiffuseScale 0.35, EnvironmentSpecularScale 0.30 and
GeographicLatitude 24 again, so the town read brighter and bluer than the dim hazy look, and the
drift check did not catch another writer changing those three values.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "DayCycle.luau"


class T(unittest.TestCase):
    def test_dim_fill_and_low_arc_are_restored_and_watched(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            apply = s[s.index("function DayCycle.apply("):s.index("function DayCycle.hour(")]
            self.assertIn("Lighting.EnvironmentDiffuseScale = 0.20", apply, str(p))
            self.assertIn("Lighting.EnvironmentSpecularScale = 0.14", apply, str(p))
            self.assertIn("Lighting.GeographicLatitude = 52", apply, str(p))
            self.assertNotIn("Lighting.EnvironmentDiffuseScale = 0.35", apply, str(p))
            self.assertNotIn("Lighting.GeographicLatitude = 24", apply, str(p))
            drift = apply[apply.index("local drift ="):apply.index("local liveAtmos")]
            self.assertIn("math.abs(Lighting.EnvironmentDiffuseScale - 0.20) > 0.01", drift, str(p))
            self.assertIn("math.abs(Lighting.EnvironmentSpecularScale - 0.14) > 0.01", drift, str(p))
            self.assertIn("math.abs(Lighting.GeographicLatitude - 52) > 0.1", drift, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
