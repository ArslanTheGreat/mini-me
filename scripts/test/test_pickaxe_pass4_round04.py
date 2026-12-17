"""Pass 4 round 4: MineLife counts only swings that pass the cooldown."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round04Test(unittest.TestCase):
    def test_swing_counter_after_cooldown(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        listener = code[code.index("swing.OnServerEvent:Connect"):code.index('print(string.format("[MineLife] swing at')]
        self.assertIn("if now - (swingAt[player] or -1) < swingGap(player) then return end", listener)
        self.assertLess(listener.index("if now - (swingAt[player] or -1) < swingGap(player) then return end"), listener.index('player:SetAttribute("Mine_Swings"'))
        self.assertLess(listener.index('player:SetAttribute("Mine_Swings"'), listener.index("hitCreature"))


if __name__ == "__main__":
    unittest.main()
