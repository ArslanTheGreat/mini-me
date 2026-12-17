"""Pass 6 round 2: MineLife Swing listener refuses a seated or ragdolled Humanoid."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round02Test(unittest.TestCase):
    def test_creature_listener_refuses_seated_or_ragdolled(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        listener = code[code.index("swing.OnServerEvent:Connect"):code.index('print(string.format("[MineLife] swing at')]
        self.assertIn("if bodyHum and (bodyHum.Sit == true or bodyHum.PlatformStand == true) then", listener)
        self.assertIn('print("[MineLife] seated or ragdolled swing refused")', listener)
        self.assertLess(listener.index("dead body swing refused"), listener.index("seated or ragdolled swing refused"))
        self.assertLess(listener.index("seated or ragdolled swing refused"), listener.index("local now = os.clock()"))


if __name__ == "__main__":
    unittest.main()
