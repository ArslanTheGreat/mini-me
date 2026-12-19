"""Pass 48 round 07: Mining.oddsOneIn refuses malformed tierWeights."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.oddsOneIn(tier: number): number"):code.index("function Mining.nodeKind(kind: string)")]
        guard = 'if type(Config.tierWeights) ~= "table" or #Config.tierWeights < 1 then'
        read = "for _, w in ipairs(Config.tierWeights) do"
        self.assertIn(guard, fn)
        self.assertIn("return math.huge", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
