"""Pass 17 round 17: PhysicalMining.strike resets an infinite seam Pick requirement to 1."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round17Test(unittest.TestCase):
    def test_infinite_seam_pick_falls_back(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local need = tonumber(seam:GetAttribute("Pick")) or 1'):code.index("local tierPick")]
        guard = "if need == math.huge or need == -math.huge then"
        old = 'if type(need) ~= "number" or not (need >= 1) then'
        self.assertIn(guard, fn)
        self.assertIn("need = 1", fn[fn.index(guard):])
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("need = math.max(1, math.floor(need))"))


if __name__ == "__main__":
    unittest.main()
