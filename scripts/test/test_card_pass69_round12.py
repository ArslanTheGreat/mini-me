"""Target 3 Guidance aliases read legacy booleans and normalize to exp, never display Glimmer."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_guidance_alias_not_visible(self) -> None:
        doc = report_text(self)
        lines = legacy_lines(GUIDANCE)
        self.assertEqual(len(lines), 4)
        for line, text in lines:
            self.assertIn("part.glimmer == true", text)
            self.assertFalse(any("glimmer" in s.lower() for s in re.findall(r'"([^"]*)"', text)))
        src = read(GUIDANCE)
        self.assertIn("exp = (part.exp == true or part.glimmer == true)", src)
        self.assertIn("Guidance.luau", doc)
        self.assertIn("legacy boolean", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
