"""Pass 45 round 12: companion cards follow the spawned or respawned root position and facing."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_companion_anchor_follows_root(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local function companionSlotCFrame(rootPart, index)", src)
        helper = src[src.index("local function companionSlotCFrame(rootPart, index)"):src.index("local function cardViewportLimit")]
        for token in ('typeof(rootPart) ~= "Instance"', "cf * offsetFor(index)", "finiteCFrame", "cf * offsetFor(1)"):
            self.assertIn(token, helper)
        self.assertIn("target = companionSlotCFrame(r, i) or target", src)
        self.assertIn("target = companionSlotCFrame(r, 1) or target", src)
        self.assertIn("player.CharacterAdded:Connect(function()", src)
        self.assertIn("task.wait(0.6)", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
