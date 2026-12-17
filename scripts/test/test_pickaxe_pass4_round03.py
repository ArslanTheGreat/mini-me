"""Pass 4 round 3: MineLife Swing listener sanitizes a non-Vector3 aim before swingReach."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round03Test(unittest.TestCase):
    def test_creature_listener_sanitizes_aim(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        listener = code[code.index("swing.OnServerEvent:Connect"):code.index('print(string.format("[MineLife] swing at')]
        self.assertIn('if dir ~= nil and typeof(dir) ~= "Vector3" then\n\t\t\tdir = nil\n\t\tend', listener)
        self.assertIn("local hits = swingReach(player, dir)", listener)
        self.assertLess(listener.index('typeof(dir) ~= "Vector3"'), listener.index("local hits = swingReach(player, dir)"))


if __name__ == "__main__":
    unittest.main()
