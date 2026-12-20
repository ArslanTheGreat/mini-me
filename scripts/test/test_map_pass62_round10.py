"""Map audit pass 62 round 10: TravelDoors retry source keeps 1 s retry and 8 s flood cap (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass62"


class MapPass62Round10(unittest.TestCase):
    def test_fix(self):
        for p in (TD_MAP, TD_BETA):
            src = p.read_text(encoding="utf-8")
            self.assertIn("retryDelay = 1", src)
            self.assertIn("floodDelay = 15", src)
            self.assertIn("math.min(Cfg.floodDelay, Cfg.cooldown)", src)
        self.assertEqual(TD_MAP.read_text(encoding="utf-8"), TD_BETA.read_text(encoding="utf-8"))
        self.assertIn("PASS62 TRAVELDOORS REFUSAL PROOF OK", (CAP / "traveldoors-refusal-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
