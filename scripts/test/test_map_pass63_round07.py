"""Map audit pass 63 round 07: Flood edge proof keeps TravelDoors copies identical (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round07(unittest.TestCase):
    def test_fix(self):
        self.assertEqual(TD_MAP.read_text(encoding="utf-8"), TD_BETA.read_text(encoding="utf-8"))
        self.assertIn("PASS63 FLOOD COOLDOWN EDGE PROOF OK", (CAP / "flood-edge-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
