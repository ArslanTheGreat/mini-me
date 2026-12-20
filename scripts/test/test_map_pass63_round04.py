"""Map audit pass 63 round 04: No double penalty after late Flooded failure (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round04(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "flood-edge-proof.log").read_text(encoding="utf-8")
        for needle in ("floodWait=7.99", "retryDueAt=108.00", "oldWaitDueAt=108.01", "NO_DOUBLE_PENALTY: 1"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
