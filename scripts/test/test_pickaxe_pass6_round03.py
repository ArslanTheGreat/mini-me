"""Pass 6 round 3: PhysicalMining.strike refuses a seated or ragdolled Humanoid."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round03Test(unittest.TestCase):
    def test_strike_refuses_seated_or_ragdolled(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PhysicalMining.strike(player: Player, dir: Vector3?)"):code.index("local tool, pick = toolOf(player)")]
        self.assertIn("if bodyHum and (bodyHum.Sit == true or bodyHum.PlatformStand == true) then", fn)
        self.assertIn('return refuse(player, "a seated or ragdolled hand cannot cut a seam")', fn)
        self.assertLess(fn.index("a dead hand cannot cut a seam"), fn.index("a seated or ragdolled hand cannot cut a seam"))


if __name__ == "__main__":
    unittest.main()
