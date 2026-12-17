"""World pass 1 round 2: GearPanel socket rows must clear when the active girl has no socket."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class GearPanelStaleRowTest(unittest.TestCase):
    def test_missing_socket_resets_the_previous_girls_row(self) -> None:
        src = read(BETA)
        start = src.index("for i = 1, 3 do", src.index("if not girl then"))
        end = src.index("status.Text = string.format", start)
        block = src[start:end]
        self.assertIn("if data then", block)
        self.assertIn("else", block)
        for needle in (
            'row.part.Text = "SOCKET"',
            'row.grade.Text = "--"',
            'row.item.Text = "empty"',
            'row.stat.Text = ""',
        ):
            self.assertIn(needle, block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
