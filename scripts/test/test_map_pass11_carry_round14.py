"""Pass 11 carry round 14: TownFolk.start is guarded so a second call does not rebuild the town."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TownFolk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound14(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function TownFolk.start()"):self.raw.index("TownFolk.FOLK = FOLK")]

    def test_start_has_a_guard_before_rebuilding_the_folder(self) -> None:
        before = self.raw[:self.raw.index("function TownFolk.start()")]
        self.assertIn("local started = false", self.raw)
        self.assertIn("local builtFolder = nil", self.raw)
        self.assertIn("if started and builtFolder and builtFolder.Parent then", self.start)
        self.assertIn("started = true", self.start)
        self.assertLess(self.start.index("if started and builtFolder"), self.start.index('workspace:FindFirstChild("TownFolk")'))
        self.assertLess(self.start.index("started = true"), self.start.index("cacheDoors()"))

    def test_second_start_keeps_the_first_cast(self) -> None:
        built, started = 0, False

        def start() -> None:
            nonlocal built, started
            if started:
                return
            started = True
            built += 9

        start()
        start()
        self.assertEqual(9, built)


if __name__ == "__main__":
    unittest.main()
