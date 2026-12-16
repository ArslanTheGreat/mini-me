"""Pass 1 round 4: MineLife creature swing listener requires a pickaxe in hand."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MINELIFE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round04Test(unittest.TestCase):
    def test_creature_swing_refuses_bare_hand_before_counter_damage(self) -> None:
        code = strip_comments(MINELIFE.read_text(encoding="utf-8"))
        listener = code[code.index("swing.OnServerEvent:Connect"):code.index("print(string.format(\"[MineLife] swing at")]
        self.assertIn("if not pickaxeInHand(player) then", listener)
        self.assertIn("bare hand swing refused", listener)
        self.assertLess(listener.index("if not pickaxeInHand(player) then"), listener.index("Mine_Swings"))
        self.assertLess(listener.index("if not pickaxeInHand(player) then"), listener.index("hitCreature"))
        self.assertIn("local function pickaxeInHand(player: Player)", code)


if __name__ == "__main__":
    unittest.main()
