"""Pass 48 round 12: PhysicalMining.nearestSeam refuses a malformed Seams.closestOnBox."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function nearestSeam(player: Player, dir: Vector3)"):code.index("local function refuse(player: Player, why: string)")]
        guard = 'if type(Seams.closestOnBox) == "function" then'
        read = "pos = Seams.closestOnBox(box, size, eye)"
        self.assertIn(guard, fn)
        self.assertIn("pos = box.Position", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
