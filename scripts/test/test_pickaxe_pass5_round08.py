"""Pass 5 round 8: PhysicalMining.ensureStarterRock clears stale Cracks and LastHitPoints."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round08Test(unittest.TestCase):
    def test_starter_rock_clears_stale_marks(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensureStarterRock(): boolean"):code.index("PhysicalMining.ensureStarterRock = ensureStarterRock")]
        self.assertIn('local oldCracks = rock:FindFirstChild("Cracks")', fn)
        self.assertIn("oldCracks.Parent = nil", fn)
        self.assertIn('if rock:GetAttribute("LastHitPoints") ~= nil then', fn)
        self.assertIn('rock:SetAttribute("LastHitPoints", nil)', fn)


if __name__ == "__main__":
    unittest.main()
