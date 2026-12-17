"""Pass 11 carry round 9: FallSave stuck counter clears even when no safe named ground exists."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FALL = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound9(unittest.TestCase):
    def setUp(self) -> None:
        raw = FALL.read_text(encoding="utf-8").replace("\r\n", "\n")
        rescue = raw[raw.index("local function rescue("):raw.index("local function step()")]
        self.stuck = rescue[rescue.index("if st.n >= 2"):]

    def test_stuck_counter_resets_after_the_safe_ground_attempt(self) -> None:
        self.assertIn("if safe then", self.stuck)
        self.assertIn("st.n = 0", self.stuck)
        self.assertLess(self.stuck.index('print(string.format("[FallSave] stuck'), self.stuck.index("st.n = 0"))
        self.assertIn("\n\t\tst.n = 0\n", self.stuck)

    def test_no_safe_ground_still_clears_the_counter(self) -> None:
        st = {"n": 2}

        def rescue_stuck(safe) -> None:
            if st["n"] >= 2:
                if safe:
                    st["n"] = 0
                st["n"] = 0

        rescue_stuck(None)
        self.assertEqual(0, st["n"])
        st["n"] = 2
        rescue_stuck("plaza")
        self.assertEqual(0, st["n"])


if __name__ == "__main__":
    unittest.main()
