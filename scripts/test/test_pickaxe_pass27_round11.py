"""Pass 27 round 11: MineLifeClient.pickTier rejects a non-finite equipped record pick."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass27Round11Test(unittest.TestCase):
    def test_equipped_record_pick_must_be_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function pickTier(): number"):code.index("local function swingArm(onImpact)")]
        guard = 'if record and type(record.pick) == "number" and record.pick == record.pick and math.abs(record.pick) ~= math.huge then'
        ret = "return math.clamp(math.floor(record.pick), 1, PickaxeTiers.MAX_TIER)"
        self.assertIn(guard, fn)
        self.assertIn(ret, fn)
        self.assertLess(fn.index(guard), fn.index(ret))
        self.assertNotIn('if record and type(record.pick) == "number" then', fn)


if __name__ == "__main__":
    unittest.main()
