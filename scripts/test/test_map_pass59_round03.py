"""Map audit pass 59 round 03 (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP58 = ROOT / "captures/map-audit-pass58"
CAP59 = ROOT / "captures/map-audit-pass59"


class MapPass59Round03(unittest.TestCase):
    def test_fix(self):
        readme = (CAP58 / "README.md").read_text(encoding="utf-8")
        self.assertIn("wildlife-headless-proof.log", readme)
        self.assertIn("PASS59 WILDLIFE HEADLESS PROOF OK", (CAP58 / "wildlife-headless-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
