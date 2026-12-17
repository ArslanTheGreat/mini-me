"""Pass 7 round 2: Pickaxe.tierFor rejects a NaN pick level."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round02Test(unittest.TestCase):
    def test_tier_for_sanitizes_nan(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Pickaxe.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Pickaxe.tierFor(pick)"):code.index("function Pickaxe.cooldown(tier)")]
        self.assertIn("if not n or not (n >= 1) then", fn)
        self.assertIn("return PickaxeTiers.forPick(n).key", fn)
        self.assertNotIn("n < 1", fn)


if __name__ == "__main__":
    unittest.main()
