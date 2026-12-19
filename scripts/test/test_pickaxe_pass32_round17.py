"""Pass 32 round 17: PhysicalMining.strike refuses a non-number Health before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round17Test(unittest.TestCase):
    def test_round_17_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PhysicalMining.strike(player: Player, dir: Vector3?)"):code.index("local function ensureStarterRock")]
        guard = 'if type(bodyHum.Health) ~= "number" and type(bodyHum.Health) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("return refuse(player, \"a dead hand cannot cut a seam\")", fn)
        read = "local strikeHealth = tonumber(bodyHum.Health)"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
