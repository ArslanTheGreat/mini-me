"""Pass 25 round 5: Tools.triangles sanitizes a non-string tier."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round05Test(unittest.TestCase):
    def test_round_05_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Tools.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function Tools.triangles(id, tier)'):code.index('function Tools.cooldown(id, tier)')]
        lines = [
        'if id == "pickaxe" then',
        'local tierKey = if type(tier) == "string" then tier else "timber"',
        'local parts = shape.tiers[tierKey] or shape.tiers.timber',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))

        self.assertNotIn('shape.tiers[tier]', fn)


if __name__ == "__main__":
    unittest.main()
