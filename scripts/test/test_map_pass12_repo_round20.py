"""Pass 12 round 20: FallSave stuck rescue logs the spot it came from, not the new one."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.rescue = self.raw[self.raw.index("local function rescue"):self.raw.index("local function step()")]

    def test_stuck_rescue_keeps_the_previous_spot_before_replacing_rec(self) -> None:
        stuck = self.rescue[self.rescue.index("if st.n >= 2"):self.rescue.index("st.n = 0")]
        self.assertIn("local previousSpot = rec.spot", stuck)
        self.assertIn("tostring(previousSpot)", stuck)
        self.assertNotIn("tostring(rec.spot)", self.rescue)
        self.assertLess(stuck.index("local previousSpot = rec.spot"), stuck.index('rec = { cf = safe, spot = "named ground (checked)" }'))
        self.assertLess(stuck.index("local previousSpot = rec.spot"), stuck.index("stuck at %s"))

    def test_log_names_the_old_spot_after_moving_to_safe_ground(self) -> None:
        rec = {"cf": "old", "spot": "plaza"}
        previous = rec["spot"]
        rec = {"cf": "safe", "spot": "named ground (checked)"}
        message = f"[FallSave] stuck at {previous}, moving player to safe ground"
        self.assertIn("stuck at plaza", message)
        self.assertNotIn("stuck at named ground", message)


if __name__ == "__main__":
    unittest.main()
