"""Pass 18 round 10: the Quest post uses the mine x instead of the spawn x."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_quest_post_uses_spawn_x(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn('part(beacon, "Quest post", Vector3.new(0.7, 8, 0.7), CFrame.new(spawnX, sy + 4, sz - 4)', source)
            self.assertNotIn('part(beacon, "Quest post", Vector3.new(0.7, 8, 0.7), CFrame.new(sx, sy + 4, sz - 4)', source)

    def test_map_place_branch_is_preserved(self) -> None:
        self.assertIn('if mapKey and mapKey:IsA("StringValue") and mapKey.Value ~= "BETA" then', self.map)


if __name__ == "__main__":
    unittest.main()
