"""Pass 24 round 12: PhysicalMining.looseCore requires a BasePart root."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round12Test(unittest.TestCase):
    def test_loose_core_requires_basepart_root(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        start = code.index("function PhysicalMining.looseCore")
        fn = code[start:code.index("local at = (root :: BasePart).CFrame * CFrame.new(0, -2.4, -5)", start)]
        no_root = 'if not root then'
        kind = 'if not root:IsA("BasePart") then'
        self.assertIn(no_root, fn)
        self.assertIn(kind, fn)
        self.assertLess(fn.index(no_root), fn.index(kind))
        self.assertIn('return false, "no root"', fn[fn.index(kind):])


if __name__ == "__main__":
    unittest.main()
