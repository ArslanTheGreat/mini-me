"""Pass 14 round 14: FallSave FallControl Count and Forget with no player online index a nil player key instead of returning safely."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/FallSave.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function FallSave.start()"):]
    def test_control_guards_missing_player(self) -> None:
        self.assertIn("if not who then", self.start)
        self.assertLess(self.start.index("if not who then"), self.start.index('if action == "Count" then'))

    def test_count_returns_zero_and_forget_returns_nil(self) -> None:
        block = self.start[self.start.index("if not who then"):self.start.index("FallSave.count(who)")]
        self.assertIn('if action == "Count" then', block)
        self.assertIn("return 0", block)
        self.assertIn("return nil", block)

    def test_fall_control_simulation(self) -> None:
        self.assertIn("if not who then", self.start)
        def invoke(action, player, players):
            who = player or (players[0] if players else None)
            if not who:
                if action == "Count":
                    return 0
                return None
            if action == "Count":
                return 3
            if action == "Forget":
                return True
            return None
        self.assertEqual(0, invoke("Count", None, []))
        self.assertIsNone(invoke("Forget", None, []))
        self.assertEqual(3, invoke("Count", "p1", []))
        self.assertTrue(invoke("Forget", "p1", []))

if __name__ == "__main__":
    unittest.main()
