"""Map audit pass 27 round 15: RusticForms.trees reads Position on a non-Instance spot entry (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round15(unittest.TestCase):
    def test_forms_tree_spot_guard(self) -> None:
        for raw in pair("RusticForms"):
            block = raw[raw.index("for _, spot in ipairs(spots) do"):raw.index("return rebuilt")]
            self.assertIn('if typeof(spot) ~= "Instance" or not spot:IsA("BasePart") then', block)
            self.assertIn("continue", block[block.index('if typeof(spot) ~= "Instance"'):block.index('if typeof(spot) ~= "Instance"') + 140])
            self.assertLess(block.index('if typeof(spot) ~= "Instance"'), block.index("local x, z = spot.Position.X, spot.Position.Z"))

if __name__ == "__main__":
    unittest.main()
