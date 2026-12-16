"""Pass 2 round 5: PickaxeJuice.profile fallback uses a real first ladder profile."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeJuice.luau"


class PickaxePass2Round05Test(unittest.TestCase):
    def test_profile_fallback_is_first_ladder_profile(self) -> None:
        code = JUICE.read_text(encoding="utf-8")
        block = code[code.index("function PickaxeJuice.profile(pick): any"):code.index("-- The trail window in seconds")]
        self.assertNotIn("PROFILES.starter", block)
        self.assertIn("local first = PickaxeJuice.ORDER[1]", block)
        self.assertIn("(first and PickaxeJuice.PROFILES[first])", block)
        self.assertIn("PickaxeJuice.PROFILES.wood", block)


if __name__ == "__main__":
    unittest.main()
