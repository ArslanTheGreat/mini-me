"""Pass 42 round 10: PhysicalMining.strike ore landing refuses a non-Instance character"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local nd = player.Character'):code.index('hitsByTier.ore = (hitsByTier.ore or 0) + 1')]
        guards = ['local nd = player.Character', 'if nd ~= nil and typeof(nd) ~= "Instance" then', 'nd = nil', 'local ndRoot = nd and nd:FindFirstChild("HumanoidRootPart")']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('local nd = player.Character', 'if nd ~= nil and typeof(nd) ~= "Instance" then'), ('if nd ~= nil and typeof(nd) ~= "Instance" then', 'nd = nil'), ('nd = nil', 'local ndRoot = nd and nd:FindFirstChild("HumanoidRootPart")')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
