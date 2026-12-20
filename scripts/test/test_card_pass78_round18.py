"""Pass 78 round 18: handoff, current and contract name the upload sheet and ids commands."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_docs_upload_and_ids_commands(self) -> None:
        for path in (HANDOFF, CURRENT):
            text = read(path)
            for token in ("docs/CARD-ART-UPLOAD.md", "python3 scripts/test/card_art_ids_check.py",
                          "python3 scripts/test/card_art_ids_apply.py <sheet>",
                          "python3 scripts/test/card_art_ids_apply.py <sheet> --apply"):
                self.assertIn(token, text, f"{path.name} missing {token}")
            self.assertLess(text.index("python3 scripts/test/card_art_ids_check.py"),
                            text.index("python3 scripts/test/card_art_ids_apply.py <sheet>"),
                            f"{path.name} order check -> apply")
        contract = read(CONTRACT)
        self.assertIn("docs/CARD-ART-UPLOAD.md", contract)
        self.assertIn("scripts/test/card_art_ids_apply.py", contract)

if __name__ == "__main__":
    unittest.main(verbosity=2)
