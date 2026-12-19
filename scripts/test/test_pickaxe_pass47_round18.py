"""Pass 47 round 18: Pickaxe.cooldown refuses a missing tier record before reading its gap."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PICKAXE = ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only(PICKAXE.read_text(encoding="utf-8"))
        fn = code[code.index("function Pickaxe.cooldown(tier)"):code.index("function Pickaxe.triangles(tier)")]
        tiers_guard = 'if type(PickaxeTiers.tiers) ~= "table" then'
        record_guard = 'if type(record) ~= "table" then'
        read = "return record.gap or PickaxeTiers.HIT_INTERVAL"
        self.assertIn(tiers_guard, fn)
        self.assertIn(record_guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(tiers_guard), fn.index(record_guard))
        self.assertLess(fn.index(record_guard), fn.index(read))
        self.assertIn("return PickaxeTiers.HIT_INTERVAL", fn[fn.index(record_guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
