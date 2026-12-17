"""Pass 18 round 9: DeepWell opens the summon banner by itself when a player joins."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "DeepWell.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_join_does_not_fire_open_but_portal_does(self) -> None:
        for source in (self.beta, self.map):
            joined = source[source.index("Players.PlayerAdded:Connect(function(player)"):source.index("Players.PlayerRemoving:Connect")]
            self.assertIn("load(player)", joined)
            self.assertNotIn("open:FireClient", joined)
            portal = source[source.index("(prompt :: ProximityPrompt).Triggered:Connect"):source.index("getState.OnServerInvoke")]
            self.assertIn("open:FireClient(player, DeepWell.state(player))", portal)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
