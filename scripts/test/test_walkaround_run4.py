"""Walk-around run 4 non-mine Play fixes.

1) The Mica Vale companion card (GirlCompanions) covered the FOLLOW THE BEAMS board at spawn
   and the Lost Meridian portal near the portal. The lead card keeps the full card redesign
   size and clears both by its lower right offset; the map copy stays byte-identical.
2) The deep hall bright yellow cube was the RusticLook brazier placed on the Landing2 stand spot
   (4095, -81, 600); that target moves to the landing corner (4103, -81, 604).
3) The floating outlines were always-on-top Highlight rims from other districts: ToyPalette
   ToyRim and the DeepWell portal Rim now use Occluded depth mode so walls hide them.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"
RUN4 = ROOT / "captures" / "studio-play-walkaround" / "run4"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class CompanionCardClearsBoardAndPortal(unittest.TestCase):
    def test_lead_card_is_big_and_clears_by_offset(self) -> None:
        for path in (BETA / "client" / "GirlCompanions.luau", MAP / "Client" / "GirlCompanions.luau"):
            src = read(path)
            with self.subTest(path=path.name):
                self.assertIn("local CARD_W_SCALE = 4.0", src, "the big redesign card keeps its width")
                self.assertIn("[1] = CFrame.new(4.8, -1.7, 5.8)", src, "lead card clears board and portal by offset")
                self.assertRegex(src, r"\[1\] = CFrame\.new\(-?[0-9.]+(?:, -?[0-9.]+){2}\)", "lead card offset present")
                self.assertNotIn("CFrame.new(3.2, 3.4, 4.4)", src, "old lead card position covered the board and portal")
                self.assertNotIn("LEAD_SCALE", src, "the lead card is not drawn smaller")
                self.assertNotIn("0.65", src, "no 0.65 shrink on the lead card")

    def test_companion_copy_unchanged_in_map(self) -> None:
        self.assertEqual(read(BETA / "client" / "GirlCompanions.luau"), read(MAP / "Client" / "GirlCompanions.luau"))
        self.assertRegex(read(BETA / "client" / "GirlCompanions.luau"), r"local CARD_W_SCALE = [0-9.]+")


class DeepHallBrazierOffLanding(unittest.TestCase):
    def test_brazier_target_moved_to_landing_corner(self) -> None:
        for path in (BETA / "server" / "RusticLook.luau", MAP / "Server" / "RusticLook.luau"):
            src = read(path)
            with self.subTest(path=path.name):
                self.assertNotIn("{ Vector3.new(4095, -81, 600) }", src, "brazier must not sit on the deep hall landing spot")
                self.assertIn("{ Vector3.new(4103, -81, 604) }", src)

    def test_rustic_look_copy_unchanged_in_map(self) -> None:
        self.assertEqual(read(BETA / "server" / "RusticLook.luau"), read(MAP / "Server" / "RusticLook.luau"))


class FloatingOutlinesOccluded(unittest.TestCase):
    def test_toy_rim_is_occluded(self) -> None:
        for path in (BETA / "server" / "ToyPalette.luau", MAP / "Server" / "ToyPalette.luau"):
            src = read(path)
            with self.subTest(path=path.name):
                self.assertIn("h.Name = \"ToyRim\"", src)
                self.assertIn("h.DepthMode = Enum.HighlightDepthMode.Occluded", src)
        self.assertEqual(read(BETA / "server" / "ToyPalette.luau"), read(MAP / "Server" / "ToyPalette.luau"))

    def test_deep_well_portal_rim_is_occluded(self) -> None:
        for path in (BETA / "server" / "DeepWell.luau", MAP / "Server" / "DeepWell.luau"):
            src = read(path)
            with self.subTest(path=path.name):
                self.assertIn("rim.OutlineColor = Color3.fromRGB(180, 150, 255)", src)
                self.assertIn("rim.DepthMode = Enum.HighlightDepthMode.Occluded", src)
                self.assertLess(src.index("rim.OutlineTransparency = 0.05"), src.index("rim.Parent = model"))
                self.assertIn("local okRim = pcall(function()", src)
        self.assertEqual(read(BETA / "server" / "DeepWell.luau"), read(MAP / "Server" / "DeepWell.luau"))


class Run4ProofFrames(unittest.TestCase):
    def test_proof_frames_exist(self) -> None:
        for name in ("w-spawn.jpg", "w-portal.jpg", "w-deep-hall.jpg"):
            path = RUN4 / name
            with self.subTest(frame=name):
                self.assertTrue(path.is_file() and path.stat().st_size > 10000, "%s missing in run4" % name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
