"""Pass 20 round 3: GearPanel.applyState trusts a truthy non-table s.girls and crashes in ipairs."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_apply_state_requires_table_girls(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("local function applyState(s)"):source.index("local function refresh()")]
            self.assertIn('if type(s) ~= "table" or type(s.girls) ~= "table" then', block)
            self.assertIn("local girls = {}", block)
            self.assertIn("for _, girl in ipairs(s.girls) do", block)
            self.assertIn('if type(girl) == "table" and girl.id ~= nil then', block)
            self.assertIn("s.girls = girls", block)
            self.assertIn("for _, g in ipairs(girls) do", block)
            self.assertNotIn("for _, girl in ipairs(s.girls) do\n\t\tif not tabs[girl.id] then", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
