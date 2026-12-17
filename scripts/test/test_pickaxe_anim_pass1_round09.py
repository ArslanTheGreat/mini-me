"""Pickaxe feel pass 1 round 9: shared hit feel config (sparks, impact frames, 1 s slash) (TEST ONLY)."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeJuice.luau"
CLIP = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeClip.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round09FeelConfig(unittest.TestCase):
    def test_config_adds_sparks_impact_frames_and_one_second_slash(self) -> None:
        raw = JUICE.read_text(encoding="utf-8")
        j = code(JUICE)
        self.assertIn("sparks = true,", j)
        self.assertIn("impactFrames = true,", j)
        self.assertIn("slash = true,", j)

        def num(name: str) -> float:
            m = re.search(rf"\b{name}\s*=\s*(-?[\d.]+)", j)
            self.assertIsNotNone(m, name + " missing")
            return float(m.group(1))

        self.assertTrue(0.9 <= num("slashSeconds") <= 1.1, "slash lingers about one second")
        self.assertEqual(1.0, num("slashSeconds"))
        self.assertEqual(7, num("slashSegments"))
        self.assertEqual(2, num("slashSlots"))
        self.assertTrue(8 <= num("sparkCount") <= 16)
        self.assertEqual(12, num("sparkCount"))
        self.assertTrue(0.2 <= num("sparkSeconds") <= 0.5)
        self.assertTrue(0.03 <= num("impactFrameSeconds") <= 0.15)
        self.assertEqual(3, num("impactFrameMaxPerSecond"))
        self.assertGreater(num("slashRadius"), 1.0)
        self.assertGreater(num("slashSpanDeg"), 60)
        self.assertNotEqual(0, num("slashLength"))
        self.assertNotEqual(0, num("slashThickness"))
        self.assertNotEqual(0, num("slashDepth"))

        # Existing switches stay exactly as they were.
        for line in ("\tenabled = true,", "\ttrail = false,", "\taura = false,", "\tflash = false,",
                     "\tchips = true,", "\tsound = true,", "\tshake = true,", "\tnumbers = true,", "\tbanner = true,", "\trareGrade = 4,"):
            self.assertIn(line, raw)
        clip = code(CLIP)
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", clip)
        self.assertIn("PickaxeClip.PATTERN_COUNT = 3", clip)
        self.assertIn("PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }", clip)


if __name__ == "__main__":
    unittest.main()
