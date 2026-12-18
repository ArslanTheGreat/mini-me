"""Map audit pass 27 round 13: RusticForms boot require crashes when Shared TreeSpots is missing (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round13(unittest.TestCase):
    def test_forms_require_pcall(self) -> None:
        for raw in pair("RusticForms"):
            self.assertIn("local okSpots, TreeSpotsModule = pcall(function()", raw)
            self.assertIn('local TreeSpots = if okSpots and type(TreeSpotsModule) == "table" then TreeSpotsModule else {}', raw)
            self.assertNotIn('local TreeSpots = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("TreeSpots"))', raw)

if __name__ == "__main__":
    unittest.main()
