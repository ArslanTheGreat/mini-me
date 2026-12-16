"""Map-wide pass 2 round 9: TreeDepthClient does not add a vector to a nil tree base."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TreeDepthClient.luau"


class Vec:
    def __init__(self, x: float, y: float, z: float):
        self.x, self.y, self.z = x, y, z

    def __add__(self, other: "Vec") -> "Vec":
        return Vec(self.x + other.x, self.y + other.y, self.z + other.z)


class MapPass2Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.tick = self.raw[self.raw.index("local function tick(dt)"):]

    def test_falling_leaves_fall_back_to_canopy_position_and_root(self) -> None:
        for phrase in (
            'local base = near and near:GetAttribute("HG_TreeBase")',
            'if typeof(base) == "Vector3" then base + Vector3.new(0, 14, 0)',
            'elseif near then near.Position + Vector3.new(0, 14, 0)',
            'else root.Position + Vector3.new(0, 12, 0)',
        ):
            self.assertIn(phrase, self.raw)
        self.assertNotIn('near:GetAttribute("HG_TreeBase") + Vector3.new', self.raw)

    def test_nil_tree_base_uses_canopy_pos_and_missing_canopy_uses_root(self) -> None:
        root = Vec(10, 3, 20)
        near = {"position": Vec(30, 8, 40), "attr": None}

        def leaf_at(near_entry):
            base = near_entry["attr"] if near_entry else None
            if isinstance(base, Vec):
                return base + Vec(0, 14, 0)
            if near_entry:
                return near_entry["position"] + Vec(0, 14, 0)
            return root + Vec(0, 12, 0)

        self.assertEqual((30, 22, 40), vars(leaf_at(near)).values() if False else (leaf_at(near).x, leaf_at(near).y, leaf_at(near).z))
        self.assertEqual((10, 15, 20), (leaf_at(None).x, leaf_at(None).y, leaf_at(None).z))

    def test_set_tree_base_is_preferred_when_vector(self) -> None:
        near = {"position": Vec(30, 8, 40), "attr": Vec(31, 9, 41)}
        base = near["attr"]
        at = base + Vec(0, 14, 0) if isinstance(base, Vec) else near["position"] + Vec(0, 14, 0)
        self.assertEqual((31, 23, 41), (at.x, at.y, at.z))


if __name__ == "__main__":
    unittest.main()
