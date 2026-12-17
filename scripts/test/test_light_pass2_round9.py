"""Pass 2 round 9: the claim plot pads were near-white planks in the town.

Fresh fault (topic 4): Claim.luau built the Claim pad at 226,196,140 (luma 0.78) and the Collect
pad at 255,214,120 (luma 0.85) out of WoodPlanks, so two flat pads in the town read as pale
glare near the plaza. They now use muted wood tones under the world-part cap.
"""
from __future__ import annotations

import re
import unittest

from scripts.test import light2_helpers as h

CLAIM = h.BETA / "server" / "Claim.luau"
CLAIM_MAP = h.MAP / "Server" / "Claim.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class ClaimPadTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = h.text(CLAIM)

    def test_pads_are_muted_wood(self) -> None:
        for name in ("Claim pad", "Collect pad"):
            m = re.search(r'part\(model, "%s".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\), Enum\.Material\.([A-Za-z]+)' % re.escape(name), self.src, re.S)
            self.assertIsNotNone(m, f"{name} is missing")
            assert m is not None
            colour = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
            self.assertLessEqual(h.luma(colour), 0.50, f"{name} {colour} luma {h.luma(colour):.2f} is still pale")
            self.assertGreaterEqual(h.luma(colour), 0.25, f"{name} {colour} is too dark to read as a pad")
            r, g, b = colour
            self.assertGreaterEqual(r, g, f"{name} lost its warm wood order")
            self.assertGreaterEqual(g, b, f"{name} lost its warm wood order")
            self.assertEqual(m.group(4), "WoodPlanks", f"{name} material changed")

    def test_old_pale_pad_colours_are_gone(self) -> None:
        code = h.code_only(self.src)
        self.assertNotIn("Color3.fromRGB(226, 196, 140)", code, "the old Claim pad colour is still there")
        self.assertNotIn("Color3.fromRGB(255, 214, 120), Enum.Material.WoodPlanks", code, "the old Collect pad colour is still there")

    def test_prompts_stay(self) -> None:
        self.assertIn("claimPrompt", self.src)
        self.assertIn("collectPrompt", self.src)

    def test_both_copies_match(self) -> None:
        self.assertEqual(h.text(CLAIM_MAP), self.src, "Claim map copy must match BETA")


if __name__ == "__main__":
    unittest.main()
