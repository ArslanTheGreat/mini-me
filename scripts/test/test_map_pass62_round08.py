"""Map audit pass 62 round 08: Flooded refusal wait not longer than 8 seconds (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass62"


class MapPass62Round08(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "traveldoors-refusal-proof.log").read_text(encoding="utf-8")
        for needle in ("FLOODED WAIT CLAMPED: 1", "floodWait=8", "cooldown=8"):
            self.assertIn(needle, s)
        for p in (TD_MAP, TD_BETA):
            src = p.read_text(encoding="utf-8")
            self.assertIn("local wait = if result == Enum.TeleportResult.Flooded then math.min(Cfg.floodDelay, Cfg.cooldown) else Cfg.retryDelay", src, str(p))


if __name__ == "__main__":
    unittest.main()
