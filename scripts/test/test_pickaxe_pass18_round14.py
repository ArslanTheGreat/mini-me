"""Pass 18 round 14: MineLife rejects an infinite HG_RootUntil root timer."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round14Test(unittest.TestCase):
    def test_infinite_root_timer_is_cleared(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        hit = code[code.index('local rootedUntil = tonumber(c.model:GetAttribute("HG_RootUntil")) or 0'):code.index("if os.clock() >= rootedUntil then")]
        hit_guard = "if rootedUntil == math.huge or rootedUntil == -math.huge then"
        self.assertIn('if type(rootedUntil) ~= "number" or not (rootedUntil >= 0) then', hit)
        self.assertIn(hit_guard, hit)
        self.assertIn("rootedUntil = 0", hit[hit.index(hit_guard):])
        loop = code[code.index("local function loopCritter"):code.index("local function tierPoints")]
        loop_guard = "if rootUntil ~= rootUntil or rootUntil == math.huge or rootUntil == -math.huge then"
        self.assertIn(loop_guard, loop)
        self.assertIn("rootUntil = 0", loop[loop.index(loop_guard):])
        self.assertLess(loop.index(loop_guard), loop.index("if now < rootUntil then"))
        self.assertEqual(1, loop.count('creature.model:GetAttribute("HG_RootUntil")'))
        bites = code[code.index("local function startBatBites"):code.index("function MineLife.start")]
        self.assertIn(loop_guard, bites)
        self.assertIn("rootUntil = 0", bites[bites.index(loop_guard):])
        self.assertLess(bites.index(loop_guard), bites.index("now >= rootUntil"))
        self.assertEqual(1, bites.count('c.model:GetAttribute("HG_RootUntil")'))


if __name__ == "__main__":
    unittest.main()
