"""Map audit pass 27 round 6: HG_Hollow_Sway tween create errors when the root is destroyed (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round6(unittest.TestCase):
    def test_sway_tween_pcall(self) -> None:
        raw = (MAP / "Top" / "HG_Hollow_Sway.luau").read_text(encoding="utf-8")
        block = raw[raw.index("local base = root.CFrame"):raw.index("\n\t\t\t\tend)")]
        self.assertGreaterEqual(block.count("pcall(function()"), 2)
        self.assertIn("local ok1 = pcall(function()", block)
        self.assertIn("local ok2 = pcall(function()", block)
        self.assertIn("if not ok1 or not root.Parent then break end", block)
        self.assertIn("if not ok2 or not root.Parent then break end", block)
        self.assertIn("while root.Parent do", raw)

if __name__ == "__main__":
    unittest.main()
