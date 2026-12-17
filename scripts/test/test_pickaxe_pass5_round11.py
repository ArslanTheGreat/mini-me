"""Pass 5 round 11: PhysicalMining.oreNodeNear uses PickaxeHit.inRange for the arc."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round11Test(unittest.TestCase):
    def test_ore_node_uses_pickaxe_hit_range(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function oreNodeNear(player: Player, dir: Vector3)"):code.index("function PhysicalMining.strike")]
        self.assertIn("PickaxeHit.inRange(d, facing, REACH)", fn)
        self.assertNotIn("facing > 0.1", fn)


if __name__ == "__main__":
    unittest.main()
