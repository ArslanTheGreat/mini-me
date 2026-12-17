"""Pass 17 round 6: ToolOwn.wantedIds does not grant a pickaxe for an infinite BETA_Pick."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round06Test(unittest.TestCase):
    def test_wanted_ids_rejects_infinite_pick(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function wantedIds(player)"):code.index("local gripped = setmetatable")]
        guard = "if pick and pick >= 1 and pick ~= math.huge and pick ~= -math.huge then"
        self.assertIn(guard, fn)
        self.assertLess(fn.index('local pick = tonumber(player:GetAttribute("BETA_Pick"))'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("want.pickaxe = true"))
        self.assertNotIn("if pick and pick >= 1 then", fn)


if __name__ == "__main__":
    unittest.main()
