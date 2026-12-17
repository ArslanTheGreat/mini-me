"""Pass 11 round 13: WorldMotionClient adds each moving part once (seen map)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
WORLD = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "WorldMotionClient.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = WORLD.read_text(encoding="utf-8")
        self.add_part = self.raw[self.raw.index("local function addPart(d)"):self.raw.index("local function collect()")]
        self.add = self.raw[self.raw.index("local function add(part, kind, amp)"):self.raw.index("local function areaOf(pos)")]

    def test_add_part_declares_a_weak_seen_map_and_skips_an_already_added_part(self) -> None:
        self.assertIn('local seen = setmetatable({}, { __mode = "k" })', self.raw)
        self.assertIn("if seen[d] then", self.add_part)
        guard = self.add_part.index("if seen[d] then")
        skip = self.add_part.index("return", guard)
        fx = self.add_part.index("if inOwnFX(d) then")
        self.assertLess(self.add_part.index("if not d:IsA(\"BasePart\") then"), guard)
        self.assertLess(guard, skip)
        self.assertLess(skip, fx, "the seen guard must run before own FX and cap checks")

    def test_add_records_the_part_once_before_it_enters_the_moving_table(self) -> None:
        self.assertIn("if seen[part] then", self.add)
        self.assertIn("seen[part] = true", self.add)
        self.assertLess(self.add.index("if seen[part] then"), self.add.index("table.insert(moving, {"))
        self.assertLess(self.add.index("seen[part] = true"), self.add.index("table.insert(moving, {"))

    def test_descendant_added_and_collect_both_go_through_the_same_seen_guard(self) -> None:
        self.assertIn('workspace.DescendantAdded:Connect(function(d)\n\tif d:IsA("BasePart") then\n\t\taddPart(d)', self.raw)
        self.assertIn("for _, d in ipairs(workspace:GetDescendants()) do\n\t\tif d:IsA(\"BasePart\") then\n\t\t\taddPart(d)", self.raw)
        self.assertIn("seen[part] = true", self.add)
        # One part reached by DescendantAdded and later by collect is one entry, not two.
        moving = []
        seen = set()

        def add_part(part: str) -> None:
            if part in seen:
                return
            seen.add(part)
            moving.append(part)

        add_part("Crown Plate")
        add_part("Crown Plate")
        self.assertEqual(["Crown Plate"], moving)


if __name__ == "__main__":
    unittest.main()
