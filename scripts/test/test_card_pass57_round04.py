"""Pass 57 round 04: chip visibility is one helper and endReveal restores the next queued chip."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import CLIENT, MAP_CLIENT, read, mirror, between

class T(unittest.TestCase):
    def test_sync_reveal_chip_helper(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("local function syncRevealChip()", src)
        helper = between(src, "local function syncRevealChip()", "local function announceCard(girlId)")
        self.assertIn("pendingGirl ~= nil and not cinema.Visible and not (page and page.Visible)", helper)
        end = between(src, "local function endReveal()", "playReveal = function(girlId)")
        self.assertIn("syncRevealChip()", end)
        announce = between(src, "local function announceCard(girlId)", "local cinemaToken = 0")
        self.assertIn("syncRevealChip()", announce)

if __name__ == "__main__":
    unittest.main(verbosity=2)
