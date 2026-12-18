"""Pass 42 round 8: PhysicalMining.strike aim fallback refuses a non-Instance character"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('if not aim or aim.Magnitude < 0.1 then'):code.index('local oreNode, oreFace = oreNodeNear(player, aim)')]
        guards = ['local ch = player.Character', 'if ch and typeof(ch) ~= "Instance" then', 'ch = nil', 'local root = ch and ch:FindFirstChild("HumanoidRootPart")']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('local ch = player.Character', 'if ch and typeof(ch) ~= "Instance" then'), ('if ch and typeof(ch) ~= "Instance" then', 'ch = nil'), ('ch = nil', 'local root = ch and ch:FindFirstChild("HumanoidRootPart")')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
