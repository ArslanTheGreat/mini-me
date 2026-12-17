"""Pass 16 round 13: Guidance.boardPad always returns a spawn fallback pad, so buildGivers stops retrying before the map board and NPCs load."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.pads = []
        self.builds = []
        for path in FILES:
            raw = path.read_text(encoding="utf-8")
            self.pads.append(raw[raw.index("local function boardPad("):raw.index("local function buildGivers()")])
            self.builds.append(raw[raw.index("local function buildGivers()"):raw.index("-- ---------------------------------------------------------------- the loop")])

    def test_board_pad_requires_a_real_board(self) -> None:
        for pad in self.pads:
            self.assertIn('if not (board and board:IsA("BasePart")) then', pad)
            self.assertIn("return nil", pad)
            self.assertLess(pad.index('if not (board and board:IsA("BasePart")) then'), pad.index("Instance.new(\"Part\")"))

    def test_no_spawn_fallback_pad(self) -> None:
        for pad in self.pads:
            self.assertNotIn("SPAWN.X", pad)
            self.assertNotIn("SPAWN.Z", pad)
            self.assertIn("pad.Position = Vector3.new(board.Position.X, y, board.Position.Z + 4.4)", pad)

    def test_build_givers_waits_for_board_and_three_npcs(self) -> None:
        for build in self.builds:
            self.assertIn("local boardReady = board ~= nil and board:IsA(\"BasePart\")", build)
            self.assertIn("local allHere = boardReady and marlow ~= nil and sedge ~= nil and bram ~= nil", build)
            self.assertIn("builtGivers = allHere and count > 0", build)
            self.assertNotIn("builtGivers = count > 0", build)

        def build(has_board, has_npcs):
            board = has_board
            marlow = sedge = bram = has_npcs
            board_ready = board is not None
            all_here = board_ready and marlow and sedge and bram
            count = (1 if board else 0) + (3 if has_npcs else 0)
            return all_here and count > 0
        self.assertFalse(build(False, False))
        self.assertFalse(build(True, False))
        self.assertTrue(build(True, True))


if __name__ == "__main__":
    unittest.main()
