"""Pickaxe feel pass 64 round 08: ore flag cleared on tool swap (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass64Round08Test(unittest.TestCase):
    def test_round_08_ore_flag_tool_swap(self) -> None:
        c = code(CLIENT)
        bind = c[c.index("local function bindTool"):c.index("local function releaseTool")]
        self.assertIn("state.impactOreHit = false", bind)
        rel_start = c.index("local function releaseTool")
        release = c[rel_start:c.index("\nlocal function ", rel_start + 10)]
        self.assertIn("state.impactOreHit = false", release)
        clear = c[c.index("local function clearLook"):c.index("local function onImpact")]
        self.assertIn("state.impactOreHit = false", clear)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
