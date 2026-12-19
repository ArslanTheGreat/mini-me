"""Pass 21 round 15: MineLifeClient.pickTier rejects a non-finite BETA_Pick."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round15Test(unittest.TestCase):
    def test_pick_tier_non_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function pickTier(): number"):code.index("local function swingArm(onImpact)")]
        read = 'local p = player:GetAttribute("BETA_Pick")'
        kind = 'if type(p) ~= "number" then'
        guard = "if p ~= p or math.abs(p) == math.huge then"
        ret = "return math.clamp(math.floor(p), 1, PickaxeTiers.MAX_TIER)"
        for line in (read, kind, guard, ret):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(kind))
        self.assertLess(fn.index(kind), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(ret))
        self.assertIn("return 1", fn[fn.index(kind):fn.index(guard)])
        self.assertIn("return 1", fn[fn.index(guard):fn.index(ret)])

if __name__ == "__main__":
    unittest.main()
