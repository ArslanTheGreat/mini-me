"""Pass 8 round 14: PhysicalMining broadcasts a seam hit to other players without a break wallet pop."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round14Test(unittest.TestCase):
    def test_seam_hit_broadcast(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        strike = code[code.index("function PhysicalMining.strike"):code.index("local function ensureStarterRock")]
        self.assertIn("fx:FireClient(player, face, tier, tool.trail, false)", strike)
        self.assertIn("for _, other in ipairs(Players:GetPlayers()) do", strike)
        self.assertIn("fx:FireClient(other, face, tier, tool.trail, false)", strike)
        self.assertLess(strike.index("fx:FireClient(player, face, tier, tool.trail, false)"), strike.index("fx:FireClient(other, face, tier, tool.trail, false)"))
        self.assertNotIn("fx:FireClient(other, face, tier, tool.trail, true)", strike)


if __name__ == "__main__":
    unittest.main()
