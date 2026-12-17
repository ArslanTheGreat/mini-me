"""Pickaxe feel pass 2 round 9: shared stage feel rows for three swings (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round09StageFeel(unittest.TestCase):
    def test_stage_rows_and_helper(self):
        j = code(JUICE)
        self.assertIn("PickaxeJuice.STAGE_FEEL = {", j)
        block = j[j.index("PickaxeJuice.STAGE_FEEL = {"):j.index("function PickaxeJuice.stageFeel")]
        self.assertEqual(3, len(re.findall(r'\{ key = "(down|left|right)"', block)))
        for key in ("down", "left", "right"):
            self.assertIn(f'key = "{key}"', block)
        row = re.search(r'\{ key = "right".*?\}', block)
        self.assertIn("impactScale = 1.34", row.group(0))
        self.assertIn("barWidth = 0.82", row.group(0))
        self.assertIn("sparkBias = 0.34", row.group(0))
        left = re.search(r'\{ key = "left".*?\}', block).group(0)
        self.assertIn("sparkBias = -0.34", left)
        self.assertIn("extraTilt = -3", left)
        fn = j[j.index("function PickaxeJuice.stageFeel"):j.index("function PickaxeJuice.profile")]
        self.assertIn("local n = tonumber(stage) or 1", fn)
        self.assertIn("if not n or n ~= n or n == math.huge or n == -math.huge then", fn)
        self.assertIn("n = math.clamp(math.floor(n), 1, #PickaxeJuice.STAGE_FEEL)", fn)
        self.assertIn("return PickaxeJuice.STAGE_FEEL[n]", fn)
        self.assertIn("pickaxe feel pass 2", JUICE.read_text(encoding="utf-8").lower())
if __name__ == "__main__":
    unittest.main()
