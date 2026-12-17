"""Pass 17 round 16: PhysicalMining.strike resets an infinite seam MineStr to 0."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round16Test(unittest.TestCase):
    def test_infinite_seam_mine_str_resets(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local hits = seam:GetAttribute("MineStr") or 0'):code.index('seam:SetAttribute("MineStr", hits)')]
        guard = "if hits == math.huge or hits == -math.huge then"
        old = 'if type(hits) ~= "number" or not (hits >= 0) then'
        self.assertIn(guard, fn)
        self.assertIn("hits = 0", fn[fn.index(guard):])
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("hits = math.floor(hits)"))
        self.assertLess(fn.index("hits = math.floor(hits)"), fn.index("hits += 1"))


if __name__ == "__main__":
    unittest.main()
