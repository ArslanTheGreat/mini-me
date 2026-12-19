"""Map audit pass 34 round 3: RusticForms.looksLikeCanopy calls IsA on a non-Instance part (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round3(unittest.TestCase):
    def test_forms_looks_like_canopy_guard(self) -> None:
        for raw in pair("RusticForms"):
            block = raw[raw.index('local function looksLikeCanopy(d)'):raw.index('local groups =')]
            self.assertIn('if typeof(d) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(d) ~= "Instance" then'), block.index('if not d:IsA("BasePart") then'), block)
            self.assertIn('return false', block)
            self.assertLess(block.index('return false'), block.index('if not d:IsA("BasePart") then'), block)


if __name__ == "__main__":
    unittest.main()
