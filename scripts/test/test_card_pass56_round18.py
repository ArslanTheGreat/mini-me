"""Pass 56 round 18: findground scan excludes ground and step parts."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_findground_scan_excludes_ground_and_step_parts(self) -> None:
        g = read(GROUND)
        block = between(g, "for _, d in ipairs(workspace:GetChildren()) do", "local made = 0")
        self.assertIn('not string.find(d.Name, "^Find ground ")', block)
        self.assertIn('not string.find(d.Name, "^Find step")', block)
        self.assertIn('not string.find(d.Name, "^Find lip")', block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
