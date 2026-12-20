"""Map audit pass 63 round 02: No early pass at 7.99 seconds (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round02(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "flood-edge-proof.log").read_text(encoding="utf-8")
        for needle in ("AT_7.99_BLOCKED: 1", "PROBE_7.99=blocked", "NO_EARLY_PASS: 1"):
            self.assertIn(needle, s)
        for p in (TD_MAP, TD_BETA):
            self.assertIn("if lastTry[player] and now - lastTry[player] < Cfg.cooldown then", p.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
