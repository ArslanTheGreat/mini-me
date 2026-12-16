"""Pass 1 round 3: PhysicalMining.strike refuses a bare hand before cooldown or effects."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MINING = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round03Test(unittest.TestCase):
    def test_bare_hand_refused_before_cooldown_effects(self) -> None:
        code = strip_comments(MINING.read_text(encoding="utf-8"))
        strike = code[code.index("function PhysicalMining.strike"):code.index("local tier = seam:GetAttribute")]
        self.assertIn("if not hasPickaxe then", strike)
        self.assertIn('return refuse(player, "a bare hand cannot cut a seam; hold a pickaxe")', strike)
        self.assertLess(strike.index("if not hasPickaxe then"), strike.index("lastSwing[player]"))
        self.assertNotIn("Bare hands are a legal strike", code)


if __name__ == "__main__":
    unittest.main()
