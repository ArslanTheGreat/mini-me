"""Map audit pass 63 round 05: TravelDoors Flooded wait aligns to remaining cooldown in both copies (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round05(unittest.TestCase):
    def test_fix(self):
        for p in (TD_MAP, TD_BETA):
            src = p.read_text(encoding="utf-8")
            self.assertIn("local wait = if result == Enum.TeleportResult.Flooded then math.min(Cfg.floodDelay, Cfg.cooldown) else Cfg.retryDelay", src, str(p))
            self.assertIn("if result == Enum.TeleportResult.Flooded and lastTry[player] then", src, str(p))
            self.assertIn("local remaining = Cfg.cooldown - (os.clock() - lastTry[player])", src, str(p))
            self.assertIn("wait = math.min(wait, math.max(0, remaining))", src, str(p))
        self.assertEqual(TD_MAP.read_text(encoding="utf-8"), TD_BETA.read_text(encoding="utf-8"))
        self.assertIn("retryDueAt=108.00", (CAP / "flood-edge-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
