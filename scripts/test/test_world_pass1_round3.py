"""World pass 1 round 3: GearPanel.applyState must reject malformed girls without crashing."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class GearPanelMalformedStateTest(unittest.TestCase):
    def test_apply_state_sanitizes_girls(self) -> None:
        src = read(BETA)
        start = src.index("local function applyState(s)")
        end = src.index("local function refresh()", start)
        block = src[start:end]
        self.assertIn('type(s.girls) ~= "table"', block)
        self.assertIn("local girls = {}", block)
        self.assertIn("if type(girl) == \"table\" and girl.id ~= nil then", block)
        self.assertIn("s.girls = girls", block)
        self.assertIn("for _, girl in ipairs(girls) do", block)
        self.assertIn("for _, g in ipairs(girls) do", block)
        self.assertIn("for _, girl in ipairs(girls) do", block)
        self.assertNotIn("for _, g in ipairs(s.girls) do", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
