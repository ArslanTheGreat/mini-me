"""Pass 52 round 11: PickaxeJuiceClient.poolIntact refuses malformed slash slot parts."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function poolIntact()"):code.index("local function ensurePool()")]
        slash = fn[fn.index("for _, slot in ipairs(hitPool.slash) do"):]
        guard = 'if type(slot) ~= "table" or type(slot.parts) ~= "table" then'
        loop = "for _, part in ipairs(slot.parts) do"
        check = "if not part.Parent then"
        for s in (guard, loop, check):
            self.assertIn(s, slash)
        self.assertLess(slash.index(guard), slash.index(loop))
        self.assertLess(slash.index(loop), slash.index(check))


if __name__ == "__main__":
    unittest.main()
