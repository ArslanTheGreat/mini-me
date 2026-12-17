"""Pass 16 round 2: Pickaxe.cooldown rejects a non-finite or non-positive tier gap."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round02Test(unittest.TestCase):
    def test_cooldown_rejects_bad_gap(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Pickaxe.cooldown(tier)"):code.index("function Pickaxe.triangles(tier)")]
        guard = "if type(gap) ~= \"number\" or gap ~= gap or gap <= 0 or math.abs(gap) == math.huge then"
        self.assertIn("record = record or PickaxeTiers.tiers[1]", fn)
        self.assertIn("local gap = record and record.gap", fn)
        self.assertIn(guard, fn)
        self.assertIn("return fallback", fn[fn.index(guard):])
        self.assertIn("return 0.66", fn)


if __name__ == "__main__":
    unittest.main()
