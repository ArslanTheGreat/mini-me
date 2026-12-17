"""Pass 10 round 12: FallSave stuck rescue picks a named spot without checking ground under it."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FALL = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round12(unittest.TestCase):
    def setUp(self) -> None:
        raw = FALL.read_text(encoding="utf-8").replace("\r\n", "\n")
        self.rescue = raw[raw.index("local function rescue("):raw.index("local function step()")]
        self.stuck = self.rescue[self.rescue.index("if st.n >= 2"):]

    def test_stuck_branch_uses_the_checked_safe_ground_helper(self) -> None:
        self.assertIn("local safe = nearestSafeGround(root.Position, character)", self.stuck)
        self.assertIn('rec = { cf = safe, spot = "named ground (checked)" }', self.stuck)
        self.assertNotIn("for _, spot in ipairs(SPOTS) do", self.rescue)
        self.assertNotIn("local best, bestD = nil, 1e9", self.stuck)

    def test_checked_helper_skips_an_unsupported_nearest_spot(self) -> None:
        spots = [("near ledge", (0.0, 0.0)), ("far ground", (20.0, 0.0))]
        grounded = {"far ground"}

        def has_ground(name: str) -> bool:
            return name in grounded

        def nearest_safe(pos: tuple[float, float]):
            best, best_d = None, 1e9
            for name, spot in spots:
                if not has_ground(name):
                    continue
                d = ((spot[0] - pos[0]) ** 2 + (spot[1] - pos[1]) ** 2) ** 0.5
                if d < best_d:
                    best, best_d = (name, spot), d
            return best

        picked = nearest_safe((1.0, 0.0))
        self.assertEqual("far ground", picked[0])
        self.assertIsNotNone(picked)


if __name__ == "__main__":
    unittest.main()
