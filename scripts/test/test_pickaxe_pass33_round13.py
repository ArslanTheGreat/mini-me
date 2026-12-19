"""Pass 33 round 13: PhysicalMining.strike refuses a non-Instance player before refuse or Character reads.

New in pass 33: pickaxeInHand returned nil safely, but refuse(player, ...) then errored on player:SetAttribute; strike had no non-Instance guard."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round13Test(unittest.TestCase):
    def test_round_13_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PhysicalMining.strike(player: Player, dir: Vector3?)"):code.index("local tool, pick = toolOf(player)")]
        guard = 'if typeof(player) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertIn("return false", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index("local hasPickaxe"))


if __name__ == "__main__":
    unittest.main()
