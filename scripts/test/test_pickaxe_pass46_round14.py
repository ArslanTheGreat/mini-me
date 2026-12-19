"""Pass 46 round 14: PhysicalMining.part refuses a non-Instance parent."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function part(parent, name, size, cf, color, material, extra)"):code.index("local function pickaxeInHand(player: Player): Tool?")]
        guard = 'if parent ~= nil and typeof(parent) ~= "Instance" then'
        read = "p.Parent = parent"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return nil", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
