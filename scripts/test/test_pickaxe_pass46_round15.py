"""Pass 46 round 15: PhysicalMining.isSeam refuses a non-Instance candidate."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function isSeam(m): boolean"):code.index("local function seamBox(m: Model)")]
        guard = 'if typeof(m) ~= "Instance" then'
        read = 'if not m:IsA("Model") or m:GetAttribute("Spent") then'
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return false", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
