"""Pass 17 round 15: PhysicalMining.strike resets an infinite seam Hits count to 4."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round15Test(unittest.TestCase):
    def test_infinite_seam_hits_falls_back(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local needed = seam:GetAttribute("Hits") or 4'):code.index('local hits = seam:GetAttribute("MineStr") or 0')]
        guard = "if needed == math.huge or needed == -math.huge then"
        old = 'if type(needed) ~= "number" or not (needed >= 1) then'
        self.assertIn(guard, fn)
        self.assertIn("needed = 4", fn[fn.index(guard):])
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("needed = math.floor(needed)"))


if __name__ == "__main__":
    unittest.main()
