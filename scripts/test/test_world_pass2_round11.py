"""World pass 2 round 11: VillageReveal.show must reject a non-string reveal text."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "VillageReveal.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "VillageReveal.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class VillageShowTextGuardTest(unittest.TestCase):
    def test_show_rejects_non_string_text_before_matching(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function show(text: string)")
            end = src.index("\nlocal function isDropToast", start)
            block = src[start:end]
            self.assertIn('if type(text) ~= "string" then return end', block, path)
            self.assertLess(
                block.index('if type(text) ~= "string" then return end'),
                block.index("string.match(text"),
                path,
            )

    def test_both_copies_match_for_the_guard(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
