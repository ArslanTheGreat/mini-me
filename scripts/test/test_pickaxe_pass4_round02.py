"""Pass 4 round 2: MineLife creature swing listener refuses a dead Humanoid."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round02Test(unittest.TestCase):
    def test_creature_listener_refuses_dead_humanoid(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        listener = code[code.index("swing.OnServerEvent:Connect"):code.index('print(string.format("[MineLife] swing at')]
        self.assertIn("local body = player.Character", listener)
        self.assertIn('local bodyHum = body and body:FindFirstChildOfClass("Humanoid")', listener)
        self.assertIn('if bodyHum and type(bodyHum.Health) == "number" and bodyHum.Health <= 0 then', listener)
        self.assertIn('print("[MineLife] dead body swing refused")', listener)
        self.assertLess(listener.index("if not pickaxeInHand(player) then"), listener.index("local body = player.Character"))
        self.assertLess(listener.index("local body = player.Character"), listener.index("Mine_Swings"))


if __name__ == "__main__":
    unittest.main()
