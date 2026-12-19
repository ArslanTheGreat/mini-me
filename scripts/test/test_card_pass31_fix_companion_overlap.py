"""Pass 31 priority fix: companion card clear of the beam board at spawn."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import COMP, MAP_COMP

NEW = """-- pass 39: bring the wider floating cards closer to the camera, still right of the shoulder
-- pass 40: keep the full 4.0 card size; the lead card clears the FOLLOW THE BEAMS board and the
-- Lost Meridian portal by moving further right and lower while staying close on z
-- pass 41: taller portrait card pulled back to the shoulder; lead offset 4.8, -1.7, 5.8, cards stay spaced
local OFFSETS = {
	[1] = CFrame.new(4.8, -1.7, 5.8),
	[2] = CFrame.new(10.2, -1.0, 6.2),
	[3] = CFrame.new(15.2, -1.7, 5.6),
}"""


class T(unittest.TestCase):
    def test_companion_overlap_fix(self) -> None:
        body = COMP.read_text(encoding="utf-8")
        self.assertIn(NEW, body)
        self.assertNotIn("CFrame.new(3.2, 3.4, 4.4)", body)
        self.assertNotIn("CFrame.new(4.4, 2.9, 6.6)", body)
        self.assertNotIn("CFrame.new(5.6, 2.5, 8.2)", body)
        self.assertEqual(body.count("local cardsOn = true"), 1)
        self.assertGreaterEqual(body.count("cardsOn = not cardsOn"), 1)
        self.assertEqual(body, MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
