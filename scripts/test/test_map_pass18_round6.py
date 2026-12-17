"""Pass 18 round 6: spawn prompt clutter from three board prompts and a 20-stud range."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_one_board_prompt_and_short_range(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("prompt.MaxActivationDistance = 9", source)
            self.assertNotIn("prompt.MaxActivationDistance = 20", source)
            block = source[source.index("local function buildGivers()"):source.index("-- ---------------------------------------------------------------- the loop")]
            self.assertIn("local boardHost = bodyOf(board) or bodyOf(post) or boardPad(board, post)", block)
            self.assertEqual(block.count('"Quest board"'), 1)
            self.assertNotIn('{ bodyOf(post), "Quest board" }', block)
            self.assertNotIn('{ boardPad(board, post), "Quest board" }', block)

    def test_map_copy_keeps_layout_guards(self) -> None:
        self.assertIn("if IS_LM or IS_HL then", self.map)


if __name__ == "__main__":
    unittest.main()
