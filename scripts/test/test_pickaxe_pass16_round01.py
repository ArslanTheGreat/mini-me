"""Pass 16 round 1: Pickaxe.tierFor rejects an infinite pick level instead of clamping it to a tier."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round01Test(unittest.TestCase):
    def test_tier_for_rejects_infinite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Pickaxe.tierFor(pick)"):code.index("function Pickaxe.cooldown(tier)")]
        guard = "if n == math.huge or n == -math.huge then"
        self.assertIn("if not n or not (n >= 1) then", fn)
        self.assertIn(guard, fn)
        self.assertIn("return nil", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index("return PickaxeTiers.forPick(n).key"))


if __name__ == "__main__":
    unittest.main()
