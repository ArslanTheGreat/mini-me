"""Pickaxe feel pass 65 round 01: dark tier guard helper (TEST ONLY)."""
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


class PickaxeFeelPass65Round01Test(unittest.TestCase):
    def test_round_01_dark_tier_guard(self) -> None:
        c = code(CLIENT)
        self.assertIn("local function isDarkTier(): boolean", c)
        helper = c[c.index("local function isDarkTier"):c.index("local function isDarkTier") + 260]
        self.assertIn("local key = profileNow().key", helper)
        self.assertIn('return key == "obsidian" or key == "uranium"', helper)
        self.assertLess(c.index("local function profileNow"), c.index("local function isDarkTier"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
