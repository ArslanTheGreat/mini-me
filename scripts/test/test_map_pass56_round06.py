"""Map audit pass 56 round 06: CreatureLife callSound parented to a Model when anchor missing (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/CreatureLife.luau", ROOT / "projects/hidden-gems/Server/CreatureLife.luau"]

class MapPass56Round06(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(anchor) == "Instance" and anchor:IsA("BasePart") then', s, str(p))
            self.assertIn('elseif model.PrimaryPart and model.PrimaryPart:IsA("BasePart") then', s, str(p))
            self.assertIn('for _, d in ipairs(model:GetDescendants()) do', s, str(p))
            self.assertIn('if not parent then\n\t\treturn nil\n\tend', s, str(p))
            self.assertIn('holder.Parent = parent', s, str(p))
            self.assertIn('sound.Parent = parent', s, str(p))
            self.assertNotIn('sound.Parent = anchor or model.PrimaryPart or model', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
