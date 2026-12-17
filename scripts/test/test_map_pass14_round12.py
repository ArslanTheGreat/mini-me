"""Pass 14 round 12: GirlCards.start completeness check omits the SetMode remote, so a partial folder without SetMode is kept and card mode changes fail."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/GirlCards.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Cards.start()"):]
    def test_completeness_checks_setmode(self) -> None:
        condition = self.start[self.start.index("if folder and folder:FindFirstChild"):self.start.index("then", self.start.index("if folder and folder:FindFirstChild"))]
        self.assertIn('folder:FindFirstChild("SetMode")', condition)

    def test_setmode_sits_between_setparty_and_reveal(self) -> None:
        condition = self.start[self.start.index("if folder and folder:FindFirstChild"):self.start.index("then", self.start.index("if folder and folder:FindFirstChild"))]
        self.assertLess(condition.index('folder:FindFirstChild("SetParty")'), condition.index('folder:FindFirstChild("SetMode")'))
        self.assertLess(condition.index('folder:FindFirstChild("SetMode")'), condition.index('folder:FindFirstChild("Reveal")'))

    def test_missing_setmode_rebuilds_simulation(self) -> None:
        condition = self.start[self.start.index("if folder and folder:FindFirstChild"):self.start.index("then", self.start.index("if folder and folder:FindFirstChild"))]
        self.assertIn('folder:FindFirstChild("SetMode")', condition)
        def complete(names):
            return all(n in names for n in ["State", "SetParty", "SetMode", "Reveal", "Changed"])
        self.assertTrue(complete(["State", "SetParty", "SetMode", "Reveal", "Changed"]))
        self.assertFalse(complete(["State", "SetParty", "Reveal", "Changed"]))

if __name__ == "__main__":
    unittest.main()
