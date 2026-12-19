"""Reconcile the card redesign with walk-around run 4: keep the big card, clear by offset.

TEST ONLY: source checks, 0 Studio Play frames. Master's redesign order keeps the floating
lead card at 132 x 152 with CARD_W_SCALE = 4.0 and no lead shrink. Run 4 moved the card off
the FOLLOW THE BEAMS board and Lost Meridian portal with LEAD_SCALE = 0.65; that shrink is
removed and the lead offset moves further right and lower, closer to the camera, so the big
card clears both places by position.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
MAP = ROOT / "projects" / "hidden-gems"
CARDART = BETA / "src" / "shared" / "CardArt.luau"
MAP_ART = MAP / "Shared" / "CardArt.luau"
COMPANIONS = BETA / "src" / "client" / "GirlCompanions.luau"
MAP_COMPANIONS = MAP / "Client" / "GirlCompanions.luau"
RUN4_TEST = ROOT / "scripts" / "test" / "test_walkaround_run4.py"
REPORT = ROOT / "docs" / "CARD-REDESIGN.md"
PROOF = ROOT / "captures" / "card-redesign"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def lead_offset(src: str) -> tuple[float, float, float]:
    block = re.search(r"local OFFSETS = \{\n(.*?)\n\}", src, re.S)
    if not block:
        raise AssertionError("OFFSETS is missing")
    lead = re.search(r"\[1\] = CFrame\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", block.group(1))
    if not lead:
        raise AssertionError("lead OFFSETS[1] is missing")
    return tuple(float(v) for v in lead.groups())


class BigLeadCardClearsByPosition(unittest.TestCase):
    def test_no_shrink_on_the_floating_lead_card(self) -> None:
        for path in (COMPANIONS, MAP_COMPANIONS):
            src = read(path)
            with self.subTest(path=path.parent.parent.name):
                self.assertIn("local CARD_W_SCALE = 4.0", src, "the big card width stays 4.0")
                self.assertIn("local CARD_H_SCALE = CARD_W_SCALE * CardArt.H / CardArt.W", src)
                self.assertIn("gui.Size = UDim2.fromScale(CARD_W_SCALE, CARD_H_SCALE)", src)
                self.assertIn("c.gui.Size = UDim2.fromScale(CARD_W_SCALE * breathe, CARD_H_SCALE * breathe)", src)
                self.assertIn("c.gui.Size = UDim2.fromScale(CARD_W_SCALE, CARD_H_SCALE)", src)
                self.assertNotIn("LEAD_SCALE", src, "no lead card shrink constant or use")
                self.assertNotIn("0.65", src, "no 0.65 shrink on the lead card")
                self.assertNotIn("local sc = c.gui.Size", src, "no second size pass on the lead card")
                self.assertNotRegex(src, r"c\.gui\.Size\s*=\s*UDim2\.fromScale\([^)]*\*\s*0\.[0-9]+", "no fractional size write")
        self.assertIn("CardArt.W = 132", read(CARDART))
        self.assertIn("CardArt.H = 152", read(CARDART))

    def test_lead_offset_clears_board_and_portal_by_position(self) -> None:
        for path in (COMPANIONS, MAP_COMPANIONS):
            src = read(path)
            with self.subTest(path=path.parent.parent.name):
                x, y, z = lead_offset(src)
                # Run 4 Play cleared the board and portal with a 0.65-shrunk card at (8.4, 0.6, 4.4).
                # The full 4.0 card stays no further left, sits no higher under the board, and stays
                # close to the camera instead of shrinking.
                self.assertGreaterEqual(x, 8.4, "lead card stays at or right of the run 4 cleared x")
                self.assertLessEqual(y, 0.6, "lead card sits at or below the run 4 cleared y under the board")
                self.assertGreaterEqual(z, 4.4, "lead card stays close to the camera")
                self.assertGreaterEqual(z, 5.0, "lead card stays at the pass 39 close z")
                self.assertLessEqual(z, 5.6, "lead card is not pushed far from the camera")
                self.assertGreater(x, 0.0, "lead card stays right of the shoulder")
                self.assertLess(x, 11.0, "lead card does not run off the right edge")
                self.assertGreaterEqual(z, 4.4, "lead card clears the HUD and top bar by staying in frame")
                self.assertEqual((x, y, z), (8.8, 0.4, 5.4), "the reconciled lead offset is 8.8, 0.4, 5.4")
                self.assertNotRegex(src, r"\[1\] = CFrame\.new\(3\.2, 3\.4, 4\.4\)", "old covering lead offset stays gone")

    def test_other_two_cards_and_rules_stay(self) -> None:
        src = read(COMPANIONS)
        self.assertIn("local cardsOn = true", src)
        self.assertIn("if input.KeyCode == Enum.KeyCode.B then", src)
        self.assertIn("cardsOn = not cardsOn", src)
        self.assertIn("local show = cardsOn and not overlayOpen()", src)
        self.assertIn('if pg:GetAttribute("HG_RevealCardOpen") == true then', src)
        self.assertIn('if shown("GirlCards", "Reveal") then', src)
        self.assertIn('if shown("DeepWellGui", "Reveal") then', src)
        self.assertIn('local edge = pg:GetAttribute("EdgeMenu")', src)
        self.assertIn("[2] = CFrame.new(5.0, 0.9, 7.4)", src)
        self.assertIn("[3] = CFrame.new(6.2, 0.7, 8.6)", src)
        self.assertEqual(read(COMPANIONS), read(MAP_COMPANIONS))
        self.assertEqual(read(CARDART), read(MAP_ART))

    def test_run4_other_fixes_stay_and_only_card_pins_change(self) -> None:
        run4 = read(RUN4_TEST)
        # Card pins now describe the big card clearing by offset, not the 0.65 shrink.
        self.assertNotIn("local LEAD_SCALE = 0.65", run4)
        self.assertNotIn("sc.X.Scale * LEAD_SCALE", run4)
        self.assertIn("local CARD_W_SCALE = 4.0", run4)
        self.assertIn("CFrame.new(8.8, 0.4, 5.4)", run4)
        # The other run 4 fixes and their tests stay exactly as they were.
        for path in (BETA / "src" / "server" / "RusticLook.luau", MAP / "Server" / "RusticLook.luau"):
            body = read(path)
            self.assertIn("{ Vector3.new(4103, -81, 604) }", body)
            self.assertNotIn("{ Vector3.new(4095, -81, 600) }", body)
        for path in (BETA / "src" / "server" / "ToyPalette.luau", MAP / "Server" / "ToyPalette.luau"):
            self.assertIn('h.Name = "ToyRim"', read(path))
            self.assertIn("h.DepthMode = Enum.HighlightDepthMode.Occluded", read(path))
        for path in (BETA / "src" / "server" / "DeepWell.luau", MAP / "Server" / "DeepWell.luau"):
            body = read(path)
            self.assertIn("rim.OutlineColor = Color3.fromRGB(180, 150, 255)", body)
            self.assertIn("rim.DepthMode = Enum.HighlightDepthMode.Occluded", body)
        for name in ("DeepHallBrazierOffLanding", "FloatingOutlinesOccluded", "Run4ProofFrames"):
            self.assertIn("class " + name, run4)

    def test_frames_and_report_show_the_big_card_clearance(self) -> None:
        svg = read(PROOF / "floating-card.svg")
        self.assertIn("CARD_W_SCALE = 4.0", svg)
        self.assertIn("8.8, 0.4, 5.4", svg)
        self.assertIn("FOLLOW THE BEAMS", svg)
        self.assertIn("LOST MERIDIAN", svg)
        self.assertIn("no lead shrink", svg.lower())
        self.assertNotIn("LEAD_SCALE", svg)
        note = read(PROOF / "proof.md")
        self.assertIn("8.8, 0.4, 5.4", note)
        self.assertIn("no lead shrink", note.lower())
        self.assertIn("TEST ONLY", note)
        self.assertTrue((PROOF / "reconcile-fail-first.txt").is_file())
        report = read(REPORT)
        self.assertIn("Run 4 reconciliation", report)
        self.assertIn("8.8, 0.4, 5.4", report)
        self.assertIn("no lead shrink", report.lower())
        self.assertIn("CARD_W_SCALE = 4.0", report)


if __name__ == "__main__":
    unittest.main(verbosity=2)
