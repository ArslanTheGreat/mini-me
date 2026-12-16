"""Movement audit pass 1 round 9: proof camera prefers an exact part name before a substring.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PHOTO = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoHelper.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round09Test(unittest.TestCase):
    def test_exact_part_name_is_found_before_substring(self) -> None:
        code = strip_comments(PHOTO.read_text(encoding="utf-8"))
        find = code[code.index("local function findPart(name)"):code.index("local function floorUnder")]
        self.assertIn("if string.lower(d.Name) == wanted then", find)
        self.assertIn("partCache[wanted] = p", find)
        self.assertIn("string.find(string.lower(d.Name), wanted, 1, true)", find)
        self.assertLess(find.index("if string.lower(d.Name) == wanted then"),
                        find.index("string.find(string.lower(d.Name), wanted, 1, true)"))


if __name__ == "__main__":
    unittest.main()
