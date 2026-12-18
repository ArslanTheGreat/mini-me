"""Pass 47 round 19: Pickaxe.triangles refuses a missing tier record before reading its triangles."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PICKAXE = ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round19Test(unittest.TestCase):
    def test_round_19_guard(self) -> None:
        code = code_only(PICKAXE.read_text(encoding="utf-8"))
        fn = code[code.index("function Pickaxe.triangles(tier)"):code.index("function Pickaxe.describe(tier)")]
        tiers_guard = 'if type(PickaxeTiers.tiers) ~= "table" then'
        record_guard = 'if type(record) ~= "table" then'
        read = "return record.tris"
        self.assertIn(tiers_guard, fn)
        self.assertIn(record_guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(tiers_guard), fn.index(record_guard))
        self.assertLess(fn.index(record_guard), fn.index(read))
        self.assertIn("return 0", fn[fn.index(record_guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
