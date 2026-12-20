"""Map audit pass 63 round 11: ZoneSoundscape clears travel mute on refused state (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round11(unittest.TestCase):
    def test_fix(self):
        z = ZS.read_text(encoding="utf-8")
        block = z[z.index("local function on_travel_state()"):z.index("function ZoneSoundscape.start()")]
        self.assertIn('local traveling = state == "trying" or state == "asked"', block)
        self.assertIn("elseif travelMuted then", block)
        self.assertIn("travelMuted = false", block)
        self.assertIn("refresh()", block)
        s = (CAP / "two-door-refusal-proof.log").read_text(encoding="utf-8")
        self.assertIn("STATE_REFUSED: 1", s)
        self.assertIn("MUTED_CLEARED: 1", s)


if __name__ == "__main__":
    unittest.main()
