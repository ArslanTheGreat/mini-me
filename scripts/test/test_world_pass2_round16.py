"""World pass 2 round 16: SeamFloor trim must not collide and the floor must be queryable."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamFloor.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "SeamFloor.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class SeamFloorColliderTest(unittest.TestCase):
    def test_only_the_floor_is_solid_and_queryable(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function part(")
            end = src.index("\nend", start) + 4
            block = src[start:end]
            self.assertIn("local function part(name, cf, size, colour, mat, parent, collide)", block, path)
            self.assertIn("p.CanCollide = collide ~= false", block, path)
            self.assertIn("p.CanQuery = collide ~= false", block, path)
            self.assertNotIn("p.CanQuery = false", block, path)
            for needle in ('part("Seam floor"', 'part("Seam landing"', 'part("Seam step "', 'part("Seam lip"'):
                line = next(l for l in src.splitlines() if needle in l)
                if needle == 'part("Seam floor"':
                    self.assertIn(", folder, true)", line, path)
                else:
                    self.assertIn(", folder, false)", line, path)

    def test_both_copies_keep_the_collider_contract(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertNotIn("p.CanCollide = true", src, path)


if __name__ == "__main__":
    unittest.main()
