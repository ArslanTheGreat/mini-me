"""Pass 52 round 13: first-run mica is unlocked while every other girl stays veiled and redacted."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, read, mirror, draw_src, page_src, detail_sentence_ok


class T(unittest.TestCase):
    def test_first_run_unlocked_mica_others_locked(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        draw = draw_src(art)
        page = page_src(art)
        self.assertIn("local met = opts.met ~= false", draw)
        self.assertIn("if not met then\n\t\tlocal veil = frame(root, \"Not met\"", draw)
        self.assertIn("if not met then\n\t\tlocal coverVeil = frame(cover, \"Redesign veil\"", draw)
        self.assertIn("if not met then\n\t\theading.Text = \"NOT MET\"", page)
        self.assertTrue(detail_sentence_ok(art), "locked detail must use the same zone hint")


if __name__ == "__main__":
    unittest.main(verbosity=2)
