"""Pass 19 round 3: DeepWell load copies arbitrary collection keys and bad counts into live profiles."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "DeepWell.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_collection_keeps_only_known_girls_with_whole_nonnegative_counts(self) -> None:
        for source in (self.beta, self.map):
            load = source[source.index("local function load(player: Player)"):source.index("for _, player in ipairs(Players:GetPlayers())")]
            self.assertIn("local cleanCollection = {}", load)
            self.assertIn("if type(data.collection) == \"table\" then", load)
            self.assertIn("for _, girl in ipairs(DeepWell.GIRLS) do", load)
            self.assertIn("local count = safeWhole(data.collection[girl.id], 1000000)", load)
            self.assertIn("if count > 0 then", load)
            self.assertIn("cleanCollection[girl.id] = count", load)
            self.assertIn("p.collection = cleanCollection", load)
            self.assertLess(load.index("local cleanCollection = {}"), load.index("p.collection = cleanCollection"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
