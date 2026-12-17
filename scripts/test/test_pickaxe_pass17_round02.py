"""Pass 17 round 2: PickaxeTiers.forPick rejects an infinite pick level."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round02Test(unittest.TestCase):
    def test_for_pick_rejects_infinite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeTiers.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeTiers.forPick(pick): any"):code.index("function PickaxeTiers.byKey(key): any")]
        guard = "if n == math.huge or n == -math.huge then"
        self.assertIn(guard, fn)
        self.assertIn("n = 1", fn[fn.index(guard):])
        self.assertLess(fn.index("local n = tonumber(pick) or 1"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("for _, tier in ipairs(PickaxeTiers.tiers) do"))


if __name__ == "__main__":
    unittest.main()
