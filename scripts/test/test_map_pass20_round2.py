"""Pass 20 round 2: GemkinPanel.draw trusts answer.gemkin and each entry to be tables."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GemkinPanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GemkinPanel.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_answer_rows_are_guarded(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function gemkinRows(answer)", source)
            self.assertIn('if type(answer) ~= "table" or type(answer.gemkin) ~= "table" then', source)
            self.assertIn("for _, entry in ipairs(answer.gemkin) do", source)
            self.assertIn('if type(entry) == "table" then', source)
            self.assertIn("local rows = gemkinRows(answer)", source)
            self.assertNotIn("local rows = answer.gemkin or {}", source)
            self.assertIn('row.Name = tostring(entry.id or "")', source)
            self.assertIn("#gemkinRows(answer)", source)
            self.assertNotIn("#(answer.gemkin or {})", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
