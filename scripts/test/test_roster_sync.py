"""Pass 110: the Roster sync must verify what it wrote, and the verifier must cover all 43 girls."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
PUSH = BETA / "tools" / "push.py"
VERIFY = BETA / "tools" / "verify_roster.py"
PALETTES = ROOT / "research" / "cards" / "palettes.json"


class PushVerifies(unittest.TestCase):
    def test_push_reads_the_place_back(self) -> None:
        text = PUSH.read_text(encoding="utf-8")
        self.assertIn("def read_back(", text, "push.py must read the place back")
        self.assertIn("def fingerprint(", text, "push.py must fingerprint the source it wants")
        self.assertIn("bytes verified", text, "push.py must print a verified line")
        self.assertIn("MISMATCH", text, "push.py must fail loudly on a mismatch")
        self.assertNotIn("print(name, r[-30:]", text, "push.py must not trust the write without a check")

    def test_push_warns_about_a_live_session_cache(self) -> None:
        text = PUSH.read_text(encoding="utf-8")
        self.assertIn("restart Play", text, "push.py must say a live session keeps a cached require")


class VerifyCoversAll43(unittest.TestCase):
    def test_verify_compares_every_girl(self) -> None:
        text = VERIFY.read_text(encoding="utf-8")
        self.assertIn("for girl_id in want:", text, "verify_roster.py must loop every girl")
        self.assertIn("MATCH", text)
        self.assertIn("MISMATCH", text)
        self.assertIn("palettes.json", text, "verify_roster.py must compare against the truth table")

    def test_truth_table_has_43_rows(self) -> None:
        rows = json.loads(PALETTES.read_text(encoding="utf-8"))
        self.assertEqual(len(rows), 43)
        self.assertTrue(all(r.get("heritage") for r in rows))

    def test_source_parser_reads_heritage_and_five_colours(self) -> None:
        text = VERIFY.read_text(encoding="utf-8")
        for needle in ("heritage = \"([^\"]*)\"", "hair = Color3", "cloth = Color3", "skin = Color3",
                       "eye = Color3", "trim = Color3"):
            self.assertIn(needle, text, f"parser must read {needle}")


if __name__ == "__main__":
    unittest.main()
