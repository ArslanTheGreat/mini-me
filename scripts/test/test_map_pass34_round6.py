"""Map audit pass 34 round 6: RusticForms.hide writes attributes on a non-Instance part (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round6(unittest.TestCase):
    def test_forms_hide_guard(self) -> None:
        for raw in pair("RusticForms"):
            block = raw[raw.index('local function hide(part)'):raw.index('-- the old look, for hiding only.')]
            self.assertIn('if typeof(part) ~= "Instance" or not part:IsA("BasePart") then', block)
            self.assertLess(block.index('if typeof(part) ~= "Instance" or not part:IsA("BasePart") then'), block.index('part.Transparency = 1'), block)
            self.assertIn('return', block)
            self.assertLess(block.index('return'), block.index('part.Transparency = 1'), block)


if __name__ == "__main__":
    unittest.main()
