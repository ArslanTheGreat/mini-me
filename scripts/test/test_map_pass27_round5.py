"""Map audit pass 27 round 5: HG_Hollow_Sway treats any truthy Sway attribute as on (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round5(unittest.TestCase):
    def test_sway_boolean_attribute(self) -> None:
        raw = (MAP / "Top" / "HG_Hollow_Sway.luau").read_text(encoding="utf-8")
        self.assertIn('if model:IsA("Model") and model:GetAttribute("Sway") == true then', raw)
        self.assertNotIn('if model:IsA("Model") and model:GetAttribute("Sway") then', raw)
        self.assertIn('if root and root:IsA("BasePart") then', raw)

if __name__ == "__main__":
    unittest.main()
