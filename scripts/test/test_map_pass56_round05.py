"""Map audit pass 56 round 05: CreatureLife callSound one-shot settings and wrong-class HGCall (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/CreatureLife.luau", ROOT / "projects/hidden-gems/Server/CreatureLife.luau"]

class MapPass56Round05(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('if holder and holder:IsA("Sound") then', s, str(p))
            self.assertIn('holder.Looped = false', s, str(p))
            self.assertIn('holder.RollOffMinDistance = 10', s, str(p))
            self.assertIn('sound.Looped = false', s, str(p))
            self.assertIn('sound.RollOffMinDistance = 10', s, str(p))
            self.assertIn('holder.Name = "HGCall_legacy"', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
