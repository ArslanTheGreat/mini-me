"""Pass 46 round 11: PhysicalMining.sound refuses a non-Instance parent."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function sound(parent: Instance, world: Vector3, kind: string)"):code.index("local CHIP_SLOTS = 15")]
        guard = 'if parent ~= nil and typeof(parent) ~= "Instance" then'
        read = 'local s = Instance.new("Sound")'
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
