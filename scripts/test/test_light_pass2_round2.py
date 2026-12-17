"""Pass 2 round 2: the environment fill is still strong enough to lift the town out of dusk.

Fresh fault (topic 1): EnvironmentDiffuseScale 0.28 and EnvironmentSpecularScale 0.22 let the
skybox light the stone and metal like daylight. Both scales go to 0.20 and 0.14, with the drift
checks moved with them.
"""
from __future__ import annotations

import re
import unittest

from scripts.test import light2_helpers as h

DAY = h.BETA / "server" / "DayCycle.luau"
DAY_MAP = h.MAP / "Server" / "DayCycle.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class EnvironmentFillTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = h.text(DAY)
        self.apply = self.src[self.src.index("function DayCycle.apply(hour, force)"):]
        self.apply = self.apply[:self.apply.index("function DayCycle.hour()")]

    def test_environment_scales_are_lower(self) -> None:
        diffuse = float(re.search(r"Lighting\.EnvironmentDiffuseScale = ([0-9.]+)", self.apply).group(1))
        specular = float(re.search(r"Lighting\.EnvironmentSpecularScale = ([0-9.]+)", self.apply).group(1))
        self.assertLessEqual(diffuse, 0.22, f"diffuse environment light {diffuse} is still too strong")
        self.assertLessEqual(specular, 0.16, f"specular environment light {specular} is still too strong")
        self.assertGreaterEqual(diffuse, 0.12, "diffuse environment light is too low to read")
        self.assertGreaterEqual(specular, 0.08, "specular environment light is too low to read")

    def test_drift_checks_follow_the_new_scales(self) -> None:
        diffuse = float(re.search(r"Lighting\.EnvironmentDiffuseScale = ([0-9.]+)", self.apply).group(1))
        specular = float(re.search(r"Lighting\.EnvironmentSpecularScale = ([0-9.]+)", self.apply).group(1))
        self.assertIn("math.abs(Lighting.EnvironmentDiffuseScale - %.2f) > 0.01" % diffuse, self.apply)
        self.assertIn("math.abs(Lighting.EnvironmentSpecularScale - %.2f) > 0.01" % specular, self.apply)

    def test_both_copies_match(self) -> None:
        self.assertEqual(h.text(DAY_MAP), self.src, "DayCycle map copy must match BETA")


if __name__ == "__main__":
    unittest.main()
