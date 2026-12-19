"""Pass 48 round 15: description layout counts UTF-8 characters and keeps punctuation and double spaces."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, read, mirror, roster_rows, face_safe


class T(unittest.TestCase):
    def test_description_metrics_chars_and_safety(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        metrics = src[src.index("local function descriptionMetrics(text, pageW, pageH)"):src.index("CardArt.descriptionMetrics = descriptionMetrics")]
        self.assertIn("local charCount = utf8.len(clean) or #clean", metrics)
        self.assertIn("charCount / perLine", metrics)
        self.assertNotIn("#clean / perLine", metrics)
        for row in roster_rows():
            self.assertEqual(face_safe(row["ability"], "No ability recorded."), row["ability"])
        sample = "L'Éclat -  Dawn: mends a seam, then rests."
        self.assertEqual(face_safe(sample, "No ability recorded."), sample)


if __name__ == "__main__":
    unittest.main(verbosity=2)
