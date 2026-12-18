"""Pass 42 round 7: PhysicalMining.strike refuses a non-Instance body"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PhysicalMining.strike(player: Player, dir: Vector3?)'):code.index('local tool, pick = toolOf(player)')]
        guards = ['local body = player.Character', 'if body ~= nil and typeof(body) ~= "Instance" then', 'body = nil', 'local bodyHum = body and body:FindFirstChildOfClass("Humanoid")']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('local body = player.Character', 'if body ~= nil and typeof(body) ~= "Instance" then'), ('if body ~= nil and typeof(body) ~= "Instance" then', 'body = nil'), ('body = nil', 'local bodyHum = body and body:FindFirstChildOfClass("Humanoid")')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
