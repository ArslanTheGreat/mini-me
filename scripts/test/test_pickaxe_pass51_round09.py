"""Pass 51 round 09: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round09Test(unittest.TestCase):
    def test_round_09(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        start = code.index("function Mining.oddsOneIn(tier: number): number")
        end = code.index("function Mining.nodeKind(kind: string)")
        fn = code[start:end]
        sum_guard = 'if type(w) == "number" and w == w and math.abs(w) ~= math.huge then'
        total = "total += w"
        weight_line = "local w = Config.tierWeights[math.clamp(math.floor(n), 1, #Config.tierWeights)]"
        pick_guard = 'if type(w) ~= "number" or w ~= w or math.abs(w) == math.huge then'
        zero = "if w <= 0 then return math.huge end"
        for s in (sum_guard, total, weight_line, pick_guard, zero):
            self.assertIn(s, fn)
        self.assertLess(fn.index(sum_guard), fn.index(total))
        self.assertLess(fn.index(weight_line), fn.index(pick_guard))
        self.assertLess(fn.index(pick_guard), fn.index(zero))
        self.assertIn("return math.huge", fn[fn.index(pick_guard):fn.index(zero)])


if __name__ == "__main__":
    unittest.main()
