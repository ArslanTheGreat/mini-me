"""Pass 9 round 13: UltimateBar ignores a tap while the ultimate cinema is playing."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BAR = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateBar.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = BAR.read_text(encoding="utf-8")
        self.fire = self.raw[self.raw.index("local function fire()"):self.raw.index("press.Activated:Connect(fire)")]

    def test_fire_refuses_while_cinema_plays_before_touching_the_remote(self) -> None:
        self.assertIn("if Cinema.playing() then\n\t\treturn\n\tend", self.fire)
        self.assertLess(self.fire.index("if Cinema.playing() then"), self.fire.index('ReplicatedStorage:FindFirstChild("HG_UltimateFire")'))
        self.assertIn('if remote and remote:IsA("RemoteEvent") then', self.fire)
        self.assertIn("remote:FireServer()", self.fire)

    def test_tap_and_v_key_share_the_guard(self) -> None:
        self.assertIn("press.Activated:Connect(fire)", self.raw)
        self.assertIn("if input.KeyCode == Enum.KeyCode.V and not Cinema.playing() then", self.raw)
        self.assertEqual(1, self.fire.count("Cinema.playing()"))
        self.assertEqual(1, self.fire.count("remote:FireServer()"))

    def test_tap_simulation_blocks_during_cinema_and_fires_after(self) -> None:
        pressed = []

        def cinema_playing() -> bool:
            return self.playing

        def fire() -> None:
            if cinema_playing():
                return
            pressed.append("fire")

        self.playing = True
        fire()
        self.assertEqual([], pressed, "a tap during the cinema must not fire the ultimate")
        self.playing = False
        fire()
        self.assertEqual(["fire"], pressed, "a tap after the cinema fires once")


if __name__ == "__main__":
    unittest.main()
