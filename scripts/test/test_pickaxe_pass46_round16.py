"""Pass 46 round 16: PhysicalMining.seamBox refuses a non-Instance seam."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function seamBox(m: Model)"):code.index("local function nearestSeam(player: Player, dir: Vector3)")]
        guard = 'if type(m) ~= "table" and typeof(m) ~= "Instance" then'
        read = "for _, d in ipairs(m:GetDescendants()) do"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return nil, nil", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
