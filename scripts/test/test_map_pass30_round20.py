"""Map audit pass 30 round 20: ItemVisuals.attachPick calls FindFirstChild on a non-Instance character (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round20(unittest.TestCase):
    def test_attach_pick_character_guard(self) -> None:
        for raw in [(MAP / "ItemVisuals.luau").read_text(encoding="utf-8")]:
            block = raw[raw.index('function ItemVisuals.attachPick('):raw.index('return ItemVisuals')]
            self.assertIn('if typeof(character) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(character) ~= "Instance" then'), block.index("character:FindFirstChild('RightHand')"), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index("character:FindFirstChild('RightHand')"), block)


if __name__ == "__main__":
    unittest.main()
