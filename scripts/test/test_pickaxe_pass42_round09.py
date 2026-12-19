"""Pass 42 round 9: PhysicalMining.strike NaN aim fallback refuses a non-Instance character"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round09Test(unittest.TestCase):
    def test_round_09(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PhysicalMining.strike(player: Player, dir: Vector3?)'):code.index('local oreNode, oreFace = oreNodeNear(player, aim)')]
        guards = ['local nanCh = player.Character', 'if nanCh ~= nil and typeof(nanCh) ~= "Instance" then', 'nanCh = nil', 'local root = nanCh and nanCh:FindFirstChild("HumanoidRootPart")']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('local nanCh = player.Character', 'if nanCh ~= nil and typeof(nanCh) ~= "Instance" then'), ('if nanCh ~= nil and typeof(nanCh) ~= "Instance" then', 'nanCh = nil'), ('nanCh = nil', 'local root = nanCh and nanCh:FindFirstChild("HumanoidRootPart")')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
