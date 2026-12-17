"""Studio Play pass 18 FallSave fix: a crawl off the plaza rim must not forget the ground.

Play pass 18 found that crawling off the plaza rim moved the character more than 60 studs
sideways while still above the remembered ground minus DROP; the old `moved > 60` rule read
that as a teleport, forgot the ground mid-fall, skipped the rescue and the character landed on
the under-map floor at y -354. The move rule now needs a flat warp (little drop) and real
ground under the feet. FLOOR_MIN is -320 so the under-map floor at -354 can never be
remembered as ground either.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau",
]


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class FallSavePass18Play(unittest.TestCase):
    def setUp(self) -> None:
        self.texts = [text(p) for p in FILES]

    def test_floor_min_rejects_the_under_map_floor(self) -> None:
        for source in self.texts:
            self.assertIn("local FLOOR_MIN = -320", source)
            self.assertNotIn("local FLOOR_MIN = -430", source)

    def test_move_warp_requires_a_flat_grounded_move(self) -> None:
        for source in self.texts:
            self.assertIn("local flat = Vector2.new(root.Position.X - rec.cf.Position.X, root.Position.Z - rec.cf.Position.Z).Magnitude", source)
            self.assertIn("local byMove = flat > 60 and drop < 12 and hum.FloorMaterial ~= Enum.Material.Air", source)
            self.assertIn("if byGate or byJump or byMove then", source)
            self.assertNotIn("if byGate or byJump or (moved > 60 and root.Position.Y > rec.cf.Position.Y - DROP) then", source)

    def test_fall_rescue_still_fires_below_the_drop_line(self) -> None:
        for source in self.texts:
            self.assertIn("root.Position.Y < rec.cf.Position.Y - DROP", source)
            self.assertIn("rescue(player, root, rec, ch)", source)

    def test_beta_and_map_copies_share_the_move_rule(self) -> None:
        count = "local byMove = flat > 60 and drop < 12 and hum.FloorMaterial ~= Enum.Material.Air"
        for source in self.texts:
            self.assertEqual(source.count(count), 1)


if __name__ == "__main__":
    unittest.main()
