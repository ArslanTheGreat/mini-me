"""Pass 18 round 7: MineLifeClient.reachNow falls back to 13 on an infinite Reach."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round07Test(unittest.TestCase):
    def test_reach_now_rejects_infinite_reach(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function reachNow(): number"):code.index("local function seamAhead")]
        guard = 'if type(r) == "number" and r > 0 and r == r and math.abs(r) ~= math.huge then'
        self.assertIn('local r = tool and tool:GetAttribute("Reach")', fn)
        self.assertIn(guard, fn)
        self.assertIn("return r", fn)
        self.assertIn("return 13", fn)
        self.assertLess(fn.index(guard), fn.index("return r"))
        self.assertLess(fn.index("return r"), fn.index("return 13"))


if __name__ == "__main__":
    unittest.main()
