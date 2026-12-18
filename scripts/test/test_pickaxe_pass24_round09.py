"""Pass 24 round 9: PhysicalMining.oreNodeNear refuses a non-finite root position."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round09Test(unittest.TestCase):
    def test_ore_node_near_guards_root(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function oreNodeNear(player: Player, dir: Vector3)"):code.index("function PhysicalMining.strike")]
        nilroot = "if not folder or not root then"
        kind = 'if not root:IsA("BasePart") then'
        eye = "local eye = (root :: BasePart).Position"
        guard = "if eye.X ~= eye.X or eye.Y ~= eye.Y or eye.Z ~= eye.Z"
        guard2 = "or math.abs(eye.X) == math.huge or math.abs(eye.Y) == math.huge or math.abs(eye.Z) == math.huge then"
        best = "local best, bestScore, bestFace = nil, -1, nil"
        for line in (nilroot, kind, eye, guard, guard2, best, "PickaxeHit.inRange(d, facing, REACH)"):
            self.assertIn(line, fn)
        self.assertLess(fn.index(nilroot), fn.index(kind))
        self.assertLess(fn.index(kind), fn.index(eye))
        self.assertLess(fn.index(eye), fn.index(guard))
        self.assertLess(fn.index(guard2), fn.index(best))
        self.assertIn("return nil, nil", fn[fn.index(kind):fn.index(eye)])
        self.assertIn("return nil, nil", fn[fn.index(guard):fn.index(best)])


if __name__ == "__main__":
    unittest.main()
